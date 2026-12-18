#!/usr/bin/env python3
"""Generate the MkDocs source tree for the course site.

Reads course.yml, glossary.yml and every module that is not "planned", then
writes Markdown into site/docs/ (generated, git-ignored):

    site/docs/index.md                  course home and module list
    site/docs/modules/<id>/index.md     lesson (front matter turned into a header)
    site/docs/modules/<id>/exercises.md
    site/docs/modules/<id>/quiz.md      interactive quiz built from quiz.yml
    site/docs/modules/<id>/images/      screenshots that exist
    site/docs/modules/<id>/figures/     diagrams from scripts/make_figures.py
    site/docs/assets/icons/             Bitwig UI icons (icons/), used by :bw-KEY:
    site/docs/glossary.md
    site/docs/flashcards.md             glossary terms + quiz questions as cards
    site/docs/assets/                   copied from site/assets/

It also writes site/mkdocs.gen.yml, which inherits site/mkdocs.yml and adds the
navigation. Build the site with:

    python scripts/build_quizzes.py
    mkdocs build --strict -f site/mkdocs.gen.yml      # or: mkdocs serve -f ...

Run scripts/validate.py first; this script assumes valid input.
"""

from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DOCS = SITE / "docs"

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.S)
IMAGE_LINE = re.compile(r"^(\s*)!\[([^\]]*)\]\(([^)\s]+)\)\s*$", re.M)
BOLD = re.compile(r"\*\*([^*\n]+?)\*\*")
VERIFY = re.compile(r"<!--\s*VERIFY:.*?-->", re.S)
ICON = re.compile(r":bw-([a-z0-9-]+):")


def load(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def split(path: Path):
    m = FRONT_MATTER.match(path.read_text(encoding="utf-8"))
    return yaml.safe_load(m.group(1)), m.group(2)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def json_for_html(data) -> str:
    """JSON that is safe to place inside a <script> element."""
    return json.dumps(data, ensure_ascii=False).replace("</", "<\\/")


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


# --------------------------------------------------------------------------

def link_terms(body: str, glossary: dict[str, str], definitions: dict[str, str]) -> str:
    """Turn bold glossary terms inside the Concepts section into popup buttons.

    Clicking one shows its definition in place (site/assets/course.js), so the
    reader does not leave the lesson. The popup links on to the full glossary.
    """
    m = re.search(r"^## Concepts\s*$(.*?)(?=^## )", body, re.S | re.M)
    if not m:
        return body

    def repl(b: re.Match) -> str:
        term = glossary.get(b.group(1).lower())
        if not term:
            return b.group(0)
        attrs = {
            "data-term": term,
            "data-def": definitions[term],
            "data-href": f"../../glossary/#{slug(term)}",
        }
        attr_text = " ".join(f'{k}="{html.escape(v, quote=True)}"' for k, v in attrs.items())
        return (f'<button type="button" class="term" aria-expanded="false" {attr_text}>'
                f"<strong>{html.escape(b.group(1))}</strong></button>")

    concepts = BOLD.sub(repl, m.group(1))
    return body[: m.start(1)] + concepts + body[m.end(1):]


def render_icons(body: str, icons: dict[str, str]) -> str:
    """Turn :bw-KEY: shortcodes into the Bitwig icon followed by its bold label."""

    def repl(m: re.Match) -> str:
        key = m.group(1)
        return f"![](../../assets/icons/{key}.png){{.bw-icon}}**{icons[key]}**"

    return ICON.sub(repl, body)


def placeholder_images(body: str, mdir: Path) -> str:
    """Swap links to screenshots that do not exist yet for a visible placeholder."""

    def repl(m: re.Match) -> str:
        indent, alt, target = m.groups()
        if (mdir / target).exists():
            return m.group(0)
        return (f'{indent}<div class="shot-placeholder" markdown="0">'
                f"Screenshot coming: {html.escape(alt)}</div>")

    return IMAGE_LINE.sub(repl, body)


def build_lesson(mod: dict, course_ids: dict[str, str], glossary: dict[str, str],
                 definitions: dict[str, str], icons: dict[str, str], out: Path) -> None:
    mdir = ROOT / "modules" / mod["id"]
    front, body = split(mdir / "lesson.md")
    verify_count = len(VERIFY.findall(body))
    body = render_icons(placeholder_images(link_terms(body, glossary, definitions), mdir), icons)

    head = [f"# {front['title']}", ""]
    meta = [f"About {front['duration_minutes']} minutes", f"Bitwig Studio {front['bitwig_version']} ({front['edition']})"]
    head.append(" · ".join(meta))
    head.append("")
    if mod["status"] != "done" and verify_count:
        head += [
            '!!! warning "Draft lesson"',
            f"    {verify_count} menu names, shortcuts or facts in this lesson are still being",
            "    checked against Bitwig 5.2.7. If something on your screen looks different,",
            "    trust your screen.",
            "",
        ]
    if front["prerequisites"]:
        links = ", ".join(f"[{course_ids[p]}](../{p}/index.md)" for p in front["prerequisites"])
        head += [f"**Before this:** {links}", ""]
    head += ['!!! abstract "You will be able to"']
    head += [f"    - {o}" for o in front["objectives"]]
    head.append("")

    tail = ["", "---", "", "**Next:** [Exercises](exercises.md) · [Quiz](quiz.md)", ""]
    write(out / "index.md", "\n".join(head) + body.rstrip() + "\n" + "\n".join(tail))


def build_exercises(mod: dict, icons: dict[str, str], out: Path) -> None:
    mdir = ROOT / "modules" / mod["id"]
    front, body = split(mdir / "exercises.md")
    body = render_icons(placeholder_images(body, mdir), icons)
    tail = "\n---\n\n**Next:** [Quiz](quiz.md) · [Back to the lesson](index.md)\n"
    write(out / "exercises.md", f"# {front['title']}\n\n{body.strip()}\n{tail}")


def build_quiz(mod: dict, out: Path) -> list[dict]:
    quiz = load(ROOT / "modules" / mod["id"] / "quiz.yml")
    questions = []
    for q in quiz["questions"]:
        questions.append({
            "id": q["id"],
            "type": q["type"],
            "question": q["question"],
            "options": q.get("options", []),
            "answer": q["answer"],
            "explanation": " ".join(q["explanation"].split()),
            "difficulty": q["difficulty"],
        })
    page = [
        f"# Quiz: {mod['title']}",
        "",
        f"{len(questions)} questions. Check each answer as you go, then read the explanation:",
        "it is where most of the learning happens.",
        "",
        f'<div class="quiz" data-module="{mod["id"]}"></div>',
        f'<script type="application/json" class="quiz-data">{json_for_html(questions)}</script>',
        "",
        "---",
        "",
        "**Back to:** [Lesson](index.md) · [Exercises](exercises.md) · [Flashcards](../../flashcards.md)",
        "",
    ]
    write(out / "quiz.md", "\n".join(page))
    return questions


def answer_text(q: dict) -> str:
    if q["type"] == "true_false":
        return "True" if q["answer"] else "False"
    if q["type"] == "ordering":
        return " → ".join(q["options"][i] for i in q["answer"])
    return q["options"][q["answer"]]


def build_glossary(terms: list[dict], titles: dict[str, str], active: set[str]) -> None:
    lines = ["# Glossary", "", "Every term defined in the course, in alphabetical order.", ""]
    for t in sorted(terms, key=lambda t: t["term"].lower()):
        lines.append(f"### {t['term']} {{#{slug(t['term'])}}}")
        lines.append("")
        if t.get("aliases"):
            lines.append(f"*Also called: {', '.join(t['aliases'])}*")
            lines.append("")
        lines.append(" ".join(t["definition"].split()))
        lines.append("")
        mod = t["module"]
        if mod in active:
            lines.append(f"Introduced in [{titles[mod]}](modules/{mod}/index.md).")
            lines.append("")
    write(DOCS / "glossary.md", "\n".join(lines))


def build_flashcards(terms: list[dict], quizzes: dict[str, list[dict]], titles: dict[str, str]) -> None:
    cards = []
    for t in terms:
        cards.append({
            "deck": "glossary",
            "module": t["module"],
            "front": t["term"],
            "back": " ".join(t["definition"].split()),
        })
    for mod_id, qs in quizzes.items():
        for q in qs:
            cards.append({
                "deck": "quiz",
                "module": mod_id,
                "front": q["question"] + (" (true or false?)" if q["type"] == "true_false" else ""),
                "back": answer_text(q),
                "note": q["explanation"],
            })
    decks = {m: titles[m] for m in quizzes}
    page = [
        "# Flashcards",
        "",
        "Glossary terms and quiz questions as cards. Click a card (or press Space) to flip it.",
        "Mark it **Got it** to drop it from this round, or **Again** to see it later.",
        "",
        '<div class="flashcards"></div>',
        f'<script type="application/json" class="flashcard-data">{json_for_html({"decks": decks, "cards": cards})}</script>',
        "",
    ]
    write(DOCS / "flashcards.md", "\n".join(page))


def build_index(course: dict, active: list[dict]) -> None:
    lines = [
        f"# {course['title']}",
        "",
        "A beginner-to-intermediate course for people with no production experience.",
        f"Everything here works in **Bitwig Studio {course['bitwig_version']}, {course['edition']} edition**.",
        "",
        "Each module has a lesson, hands-on exercises in Bitwig and a quiz.",
        "Click a new word in a lesson to see what it means. Every term is in the",
        "[glossary](glossary.md), and you can drill everything with",
        "[flashcards](flashcards.md).",
        "",
        "## Modules",
        "",
        "| # | Module | You will be able to | Status |",
        "|---|--------|---------------------|--------|",
    ]
    active_ids = {m["id"] for m in active}
    for m in course["modules"]:
        num = m["id"][:2]
        title = f"[{m['title']}](modules/{m['id']}/index.md)" if m["id"] in active_ids else m["title"]
        status = "coming soon" if m["status"] == "planned" else m["status"]
        lines.append(f"| {num} | {title} | {m['outcome']} | {status} |")
    lines += ["", "## Capstone", "", " ".join(course.get("capstone", "").split()), ""]
    write(DOCS / "index.md", "\n".join(lines))


def write_nav(active: list[dict]) -> None:
    nav = [{"Home": "index.md"}]
    for m in active:
        base = f"modules/{m['id']}"
        nav.append({f"{m['id'][:2]} {m['title']}": [
            {"Lesson": f"{base}/index.md"},
            {"Exercises": f"{base}/exercises.md"},
            {"Quiz": f"{base}/quiz.md"},
        ]})
    nav += [{"Flashcards": "flashcards.md"}, {"Glossary": "glossary.md"}]
    header = "# Generated by scripts/build_quizzes.py. Do not edit.\n"
    write(SITE / "mkdocs.gen.yml", header + yaml.safe_dump(
        {"INHERIT": "mkdocs.yml", "nav": nav}, sort_keys=False, allow_unicode=True))


def main() -> None:
    course = load(ROOT / "course.yml")
    glossary_terms = load(ROOT / "glossary.yml")["terms"]
    lookup = {}
    for t in glossary_terms:
        for name in [t["term"], *t.get("aliases", [])]:
            lookup[name.lower()] = t["term"]
    definitions = {t["term"]: " ".join(t["definition"].split()) for t in glossary_terms}
    titles = {m["id"]: m["title"] for m in course["modules"]}
    active = [m for m in course["modules"] if m["status"] != "planned"]

    if DOCS.exists():
        shutil.rmtree(DOCS)
    shutil.copytree(SITE / "assets", DOCS / "assets")
    shutil.copytree(ROOT / "icons", DOCS / "assets" / "icons", ignore=shutil.ignore_patterns("*.yml"))
    icons = {i["key"]: i["label"] for i in load(ROOT / "icons" / "icons.yml")["icons"]}

    quizzes: dict[str, list[dict]] = {}
    for mod in active:
        out = DOCS / "modules" / mod["id"]
        build_lesson(mod, titles, lookup, definitions, icons, out)
        build_exercises(mod, icons, out)
        quizzes[mod["id"]] = build_quiz(mod, out)
        for folder, pattern in (("images", "*.png"), ("figures", "*.svg")):
            src = ROOT / "modules" / mod["id"] / folder
            for img in src.glob(pattern) if src.exists() else []:
                (out / folder).mkdir(parents=True, exist_ok=True)
                shutil.copy2(img, out / folder / img.name)

    build_glossary(glossary_terms, titles, {m["id"] for m in active})
    build_flashcards(glossary_terms, quizzes, titles)
    build_index(course, active)
    write_nav(active)
    n = sum(len(q) for q in quizzes.values())
    print(f"Built {len(active)} module(s), {n} quiz question(s), "
          f"{len(glossary_terms) + n} flashcard(s) into {DOCS.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
