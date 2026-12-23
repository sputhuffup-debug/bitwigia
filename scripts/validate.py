#!/usr/bin/env python3
"""Validate the course content.

Checks course.yml, glossary.yml, site/demos.yml, the extra pages in pages/ and, for
every module whose status is not "planned", its lesson.md, exercises.md, quiz.yml and
shots.yml.

Errors make the script exit with status 1 (the build fails).
Warnings and the report (todo shots, missing images, VERIFY markers) are
printed but do not fail the build.

Usage:
    python scripts/validate.py            # validate everything
    python scripts/validate.py --quiet    # errors and summary only
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
MODULES_DIR = ROOT / "modules"

MODULE_ID = r"^\d{2}-[a-z0-9]+(-[a-z0-9]+)*$"
STATUSES = ["planned", "draft", "review", "done"]
LESSON_SECTIONS = ["Why this matters", "Concepts", "Walkthrough", "Common mistakes", "Recap"]
# Optional sections: name -> the required section it must follow directly.
OPTIONAL_SECTIONS = {"Course track": "Walkthrough"}
DEFAULT_VERSION = "5.2.7"
DEFAULT_EDITION = "8-Track"

# --------------------------------------------------------------------------
# Schemas (structure only; cross-file rules are checked in code below)
# --------------------------------------------------------------------------

NONEMPTY = {"type": "string", "minLength": 1}

COURSE_SCHEMA = {
    "type": "object",
    "required": ["title", "bitwig_version", "edition", "modules"],
    "properties": {
        "title": NONEMPTY,
        "bitwig_version": NONEMPTY,
        "edition": NONEMPTY,
        "capstone": NONEMPTY,
        "modules": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "object",
                "required": ["id", "title", "outcome", "status"],
                "additionalProperties": False,
                "properties": {
                    "id": {"type": "string", "pattern": MODULE_ID},
                    "title": NONEMPTY,
                    "outcome": NONEMPTY,
                    "status": {"enum": STATUSES},
                    "optional": {"type": "boolean"},
                    "bitwig_version": NONEMPTY,
                    "edition": NONEMPTY,
                },
            },
        },
    },
    "additionalProperties": False,
}

GLOSSARY_SCHEMA = {
    "type": "object",
    "required": ["terms"],
    "additionalProperties": False,
    "properties": {
        "terms": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["term", "definition", "module"],
                "additionalProperties": False,
                "properties": {
                    "term": NONEMPTY,
                    "definition": NONEMPTY,
                    "module": {"type": "string", "pattern": MODULE_ID},
                    "aliases": {"type": "array", "items": NONEMPTY},
                },
            },
        }
    },
}

LESSON_FRONT_SCHEMA = {
    "type": "object",
    "required": [
        "id", "title", "duration_minutes", "prerequisites",
        "objectives", "bitwig_version", "edition",
    ],
    "additionalProperties": False,
    "properties": {
        "id": {"type": "string", "pattern": MODULE_ID},
        "title": NONEMPTY,
        "duration_minutes": {"type": "integer", "minimum": 5, "maximum": 240},
        "prerequisites": {"type": "array", "items": {"type": "string", "pattern": MODULE_ID}},
        "objectives": {"type": "array", "minItems": 1, "items": NONEMPTY},
        "bitwig_version": {"type": "string"},
        "edition": {"type": "string"},
    },
}

QUIZ_SCHEMA = {
    "type": "object",
    "required": ["module", "questions"],
    "additionalProperties": False,
    "properties": {
        "module": {"type": "string", "pattern": MODULE_ID},
        "questions": {
            "type": "array",
            "minItems": 5,
            "maxItems": 8,
            "items": {
                "type": "object",
                "required": ["id", "type", "objective", "question", "answer",
                             "explanation", "difficulty"],
                "additionalProperties": False,
                "properties": {
                    "id": {"type": "string", "pattern": r"^q\d+$"},
                    "type": {"enum": ["multiple_choice", "true_false", "ordering"]},
                    "objective": {"type": "integer", "minimum": 1},
                    "question": NONEMPTY,
                    "options": {"type": "array", "items": NONEMPTY},
                    "answer": {},
                    "explanation": NONEMPTY,
                    "difficulty": {"enum": ["easy", "medium", "hard"]},
                },
            },
        },
    },
}

SHOTS_SCHEMA = {
    "type": "object",
    "required": ["module", "shots"],
    "additionalProperties": False,
    "properties": {
        "module": {"type": "string", "pattern": MODULE_ID},
        "shots": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["file", "status", "setup", "frame"],
                "additionalProperties": False,
                "properties": {
                    "file": {"type": "string", "pattern": r"^\d{2}-[a-z0-9]+(-[a-z0-9]+)*\.png$"},
                    "status": {"enum": ["todo", "captured", "approved"]},
                    "setup": NONEMPTY,
                    "frame": NONEMPTY,
                    "annotate": NONEMPTY,
                },
            },
        },
    },
}

ICONS_SCHEMA = {
    "type": "object",
    "required": ["icons"],
    "additionalProperties": False,
    "properties": {
        "icons": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["key", "label", "where"],
                "additionalProperties": False,
                "properties": {
                    "key": {"type": "string", "pattern": r"^[a-z0-9]+(-[a-z0-9]+)*$"},
                    "label": NONEMPTY,
                    "where": NONEMPTY,
                },
            },
        }
    },
}

DEMOS_SCHEMA = {
    "type": "object",
    "required": ["demos"],
    "additionalProperties": False,
    "properties": {
        "demos": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["key", "title", "listen"],
                "additionalProperties": False,
                "properties": {
                    "key": {"type": "string", "pattern": r"^[a-z0-9]+(-[a-z0-9]+)*$"},
                    "title": NONEMPTY,
                    "listen": NONEMPTY,
                },
            },
        }
    },
}

# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n(.*)\Z", re.S)
IMAGE_LINK = re.compile(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
BOLD = re.compile(r"\*\*([^*\n]+?)\*\*")
VERIFY = re.compile(r"<!--\s*VERIFY:(.*?)-->", re.S)
H2 = re.compile(r"^## +(.+?)\s*$", re.M)
ICON = re.compile(r":bw-([a-z0-9-]+):")
DEMO = re.compile(r":demo-([a-z0-9-]+):")
MODULE_IMAGE = re.compile(r"^\.\./(\d{2}-[a-z0-9-]+)/images/([^/]+)$")
EXERCISE = re.compile(r"^## +((?:Exercise \d+|Challenge)\b.*)$", re.M)
EXERCISE_TYPES = ["Follow along", "Experiment", "Independent challenge"]
EXERCISE_TYPE = re.compile(r"^\*Type: ([^*]+)\*$", re.M)
CALLOUTS = {"play": "'!!! play' box with things to try", "flavor": "'!!! flavor' box on how a move changes the sound"}
FILLER = {"correct", "correct.", "wrong", "wrong.", "yes", "no", "true", "false"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.todo_shots: list[str] = []
        self.missing_images: list[str] = []
        self.verify: list[str] = []

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"{where}: {msg}")


def rel(path: Path) -> str:
    return str(path.relative_to(ROOT))


def load_yaml(path: Path, report: Report):
    if not path.exists():
        report.error(rel(path), "file is missing")
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        report.error(rel(path), f"invalid YAML: {exc}")
        return None


def check_schema(data, schema: dict, where: str, report: Report) -> bool:
    errors = sorted(Draft202012Validator(schema).iter_errors(data), key=lambda e: list(e.path))
    for err in errors:
        loc = "/".join(str(p) for p in err.path) or "(root)"
        report.error(where, f"{loc}: {err.message}")
    return not errors


def split_front_matter(path: Path, report: Report):
    text = path.read_text(encoding="utf-8")
    m = FRONT_MATTER.match(text)
    if not m:
        report.error(rel(path), "must start with YAML front matter between --- lines")
        return None, text
    try:
        return yaml.safe_load(m.group(1)) or {}, m.group(2)
    except yaml.YAMLError as exc:
        report.error(rel(path), f"invalid front matter: {exc}")
        return None, m.group(2)


def sections(body: str) -> dict[str, str]:
    """Map each H2 heading to its text (up to the next H2)."""
    out: dict[str, str] = {}
    matches = list(H2.finditer(body))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        out[m.group(1)] = body[m.end():end]
    return out


def strip_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.S)


def collect_verify(path: Path, report: Report) -> None:
    for m in VERIFY.finditer(path.read_text(encoding="utf-8")):
        report.verify.append(f"{rel(path)}: {' '.join(m.group(1).split())}")


# --------------------------------------------------------------------------
# Checks
# --------------------------------------------------------------------------

def check_course(report: Report):
    path = ROOT / "course.yml"
    data = load_yaml(path, report)
    if data is None or not check_schema(data, COURSE_SCHEMA, "course.yml", report):
        return None
    ids = [m["id"] for m in data["modules"]]
    for dup in {i for i in ids if ids.count(i) > 1}:
        report.error("course.yml", f"duplicate module id {dup}")
    numbers = [i[:2] for i in ids]
    if numbers != sorted(numbers) or len(set(numbers)) != len(numbers):
        report.error("course.yml", "module numbers must be unique and in ascending order")
    for d in sorted(p for p in MODULES_DIR.iterdir() if p.is_dir()) if MODULES_DIR.exists() else []:
        if d.name not in ids:
            report.error(rel(d), "module folder is not listed in course.yml")
    return data


def check_glossary(course, report: Report) -> dict[str, str]:
    """Return a map of lowercased term/alias -> canonical term."""
    data = load_yaml(ROOT / "glossary.yml", report)
    lookup: dict[str, str] = {}
    if data is None or not check_schema(data, GLOSSARY_SCHEMA, "glossary.yml", report):
        return lookup
    module_ids = {m["id"] for m in course["modules"]} if course else set()
    for entry in data["terms"]:
        names = [entry["term"], *entry.get("aliases", [])]
        for name in names:
            key = name.lower()
            if key in lookup:
                report.error("glossary.yml", f"'{name}' is defined more than once")
            lookup[key] = entry["term"]
        if module_ids and entry["module"] not in module_ids:
            report.error("glossary.yml", f"term '{entry['term']}' names unknown module {entry['module']}")
    return lookup


def check_icons(report: Report) -> set[str]:
    """Return the known icon keys; every icon needs icons/KEY.png."""
    data = load_yaml(ROOT / "icons" / "icons.yml", report)
    if data is None or not check_schema(data, ICONS_SCHEMA, "icons/icons.yml", report):
        return set()
    keys = [i["key"] for i in data["icons"]]
    for dup in {k for k in keys if keys.count(k) > 1}:
        report.error("icons/icons.yml", f"duplicate icon key {dup}")
    for key in keys:
        if not (ROOT / "icons" / f"{key}.png").exists():
            report.error("icons/icons.yml", f"icon '{key}' has no file icons/{key}.png")
    return set(keys)


def check_demos(report: Report) -> set[str]:
    """Return the known demo keys; each needs an entry in site/assets/demos.js."""
    data = load_yaml(ROOT / "site" / "demos.yml", report)
    if data is None or not check_schema(data, DEMOS_SCHEMA, "site/demos.yml", report):
        return set()
    keys = [d["key"] for d in data["demos"]]
    code = (ROOT / "site" / "assets" / "demos.js").read_text(encoding="utf-8")
    for dup in {k for k in keys if keys.count(k) > 1}:
        report.error("site/demos.yml", f"duplicate demo key {dup}")
    for key in keys:
        if f'DEMOS["{key}"]' not in code:
            report.error("site/demos.yml", f"demo '{key}' is not implemented in site/assets/demos.js")
    return set(keys)


def shot_files_of(mod_id: str) -> set[str]:
    """File names listed in a module's shots.yml (empty if it cannot be read)."""
    try:
        data = yaml.safe_load((MODULES_DIR / mod_id / "shots.yml").read_text(encoding="utf-8"))
        return {s["file"] for s in data["shots"]}
    except (OSError, yaml.YAMLError, KeyError, TypeError):
        return set()


def check_demo_keys(path: Path, text: str, demos: set[str], report: Report) -> None:
    for key in sorted(set(DEMO.findall(text)) - demos):
        report.error(rel(path), f"unknown demo ':demo-{key}:' (add it to site/demos.yml)")
    for line in text.splitlines():
        if DEMO.search(line) and not re.fullmatch(r"\s*:demo-[a-z0-9-]+:\s*", line):
            report.error(rel(path), f"put the demo on a line of its own: {line.strip()}")


def check_pages(demos: set[str], icons: set[str], report: Report) -> None:
    """Extra site pages in pages/: a '# ' title, known icons and images that exist."""
    for path in sorted((ROOT / "pages").glob("*.md")):
        text = strip_comments(path.read_text(encoding="utf-8"))
        collect_verify(path, report)
        if not text.lstrip().startswith("# "):
            report.error(rel(path), "must start with a '# ' title")
        for key in sorted(set(ICON.findall(text)) - icons):
            report.error(rel(path), f"unknown icon ':bw-{key}:' (add it to icons/icons.yml)")
        check_demo_keys(path, text, demos, report)
        for target in IMAGE_LINK.findall(text):
            if not target.startswith("../modules/") or not (path.parent / target).exists():
                report.error(rel(path), f"image '{target}' must be an existing ../modules/NN-name/images/ file")


def check_lesson(mod: dict, course, glossary: dict[str, str], report: Report):
    mdir = MODULES_DIR / mod["id"]
    path = mdir / "lesson.md"
    if not path.exists():
        report.error(rel(path), "file is missing")
        return None
    front, body = split_front_matter(path, report)
    collect_verify(path, report)
    where = rel(path)
    if front is None or not check_schema(front, LESSON_FRONT_SCHEMA, where, report):
        return front

    if front["id"] != mod["id"]:
        report.error(where, f"front matter id '{front['id']}' does not match folder '{mod['id']}'")
    if front["title"] != mod["title"]:
        report.warn(where, f"title differs from course.yml ('{mod['title']}')")

    want_version = str(mod.get("bitwig_version", course.get("bitwig_version", DEFAULT_VERSION)))
    want_edition = mod.get("edition", course.get("edition", DEFAULT_EDITION))
    if str(front["bitwig_version"]) != want_version:
        report.error(where, f"bitwig_version must be '{want_version}'")
    if front["edition"] != want_edition:
        report.error(where, f"edition must be '{want_edition}'")

    known = [m["id"] for m in course["modules"]]
    for pre in front["prerequisites"]:
        if pre not in known:
            report.error(where, f"unknown prerequisite {pre}")
        elif known.index(pre) >= known.index(mod["id"]):
            report.error(where, f"prerequisite {pre} must come before this module")

    # Section order
    secs = sections(body)
    expected = list(LESSON_SECTIONS)
    for opt, after in OPTIONAL_SECTIONS.items():
        if opt in secs:
            expected.insert(expected.index(after) + 1, opt)
    found = [h for h in secs if h in expected]
    missing = [s for s in LESSON_SECTIONS if s not in secs]
    if missing:
        report.error(where, f"missing sections: {', '.join(missing)}")
    elif found != expected:
        report.error(where, f"sections must be in this order: {', '.join(expected)}")
    extra = [h for h in secs if h not in expected]
    if extra:
        report.error(where, f"unexpected H2 sections (use ### inside a section): {', '.join(extra)}")

    if "Why this matters" in secs:
        text = strip_comments(secs["Why this matters"]).strip()
        n = len(re.findall(r"[.!?](?:\s|$)", text))
        if not 2 <= n <= 4:
            report.error(where, f"'Why this matters' should be 2 to 4 sentences (found {n})")

    if "Concepts" in secs:
        for term in BOLD.findall(strip_comments(secs["Concepts"])):
            if term.lower() not in glossary:
                report.error(where, f"term '{term}' is bold in Concepts but not in glossary.yml")

    if "Course track" in secs:
        track = strip_comments(secs["Course track"])
        if not re.search(r"^\s*[?!]{3}\+? \w+ \"Catch-up", track, re.M):
            report.error(where, "Course track needs a '??? note \"Catch-up ...\"' box")
        if "save as" not in track.lower():
            report.error(where, "Course track should end by saving a new version with Save As")

    if "Recap" in secs:
        bullets = re.findall(r"^\s*[-*] +", strip_comments(secs["Recap"]), re.M)
        if not 3 <= len(bullets) <= 5:
            report.error(where, f"Recap must have 3 to 5 bullets (found {len(bullets)})")

    for kind, what in CALLOUTS.items():
        if not re.search(rf"^\s*!!! {kind}\b", body, re.M):
            report.error(where, f"needs at least one {what}")

    return front


def check_images(mod_id: str, shots, icons: set[str], demos: set[str], report: Report) -> None:
    mdir = MODULES_DIR / mod_id
    shot_files = {s["file"]: s for s in (shots or {}).get("shots", [])} if shots else {}
    linked: set[str] = set()
    for name in ("lesson.md", "exercises.md"):
        path = mdir / name
        if not path.exists():
            continue
        text = strip_comments(path.read_text(encoding="utf-8"))
        for key in sorted(set(ICON.findall(text)) - icons):
            report.error(rel(path), f"unknown icon ':bw-{key}:' (add it to icons/icons.yml)")
        check_demo_keys(path, text, demos, report)
        for target in IMAGE_LINK.findall(text):
            if re.match(r"^[a-z]+://", target):
                continue
            if target.startswith("figures/"):
                if not (mdir / target).exists():
                    report.error(rel(path), f"figure '{target}' is missing; run scripts/make_figures.py")
                continue
            shared = MODULE_IMAGE.match(target)
            if shared:  # a screenshot reused from another module
                if shared.group(2) not in shot_files_of(shared.group(1)):
                    report.error(rel(path), f"image '{target}' has no entry in {shared.group(1)}/shots.yml")
                elif not (mdir / target).exists():
                    report.missing_images.append(f"{rel(path)} -> {target}")
                continue
            if not target.startswith("images/"):
                report.error(rel(path), f"image '{target}' must live in images/ (screenshots) or figures/ (diagrams)")
                continue
            fname = target[len("images/"):]
            linked.add(fname)
            if not (mdir / target).exists():
                report.missing_images.append(f"{rel(path)} -> {target}")
            if shots is not None and fname not in shot_files:
                report.error(rel(path), f"image '{target}' has no entry in shots.yml")
    for fname, shot in shot_files.items():
        if fname not in linked:
            report.warn(rel(mdir / "shots.yml"), f"shot '{fname}' is not used by the lesson or exercises")


def check_exercises(mod_id: str, report: Report) -> None:
    path = MODULES_DIR / mod_id / "exercises.md"
    if not path.exists():
        report.error(rel(path), "file is missing (every lesson ends with hands-on exercises)")
        return
    collect_verify(path, report)
    front, body = split_front_matter(path, report)
    if front is not None and front.get("module") != mod_id:
        report.error(rel(path), f"front matter 'module' must be '{mod_id}'")
    if not re.search(r"^## +Exercise \d+", body, re.M):
        report.error(rel(path), "needs at least one '## Exercise N: ...' section")
    found = list(EXERCISE.finditer(body))
    seen: set[str] = set()
    for i, m in enumerate(found):
        text = body[m.end(): found[i + 1].start() if i + 1 < len(found) else len(body)]
        kind = EXERCISE_TYPE.search(text)
        if not kind or kind.group(1) not in EXERCISE_TYPES:
            report.error(rel(path), f"'{m.group(1)}' needs a '*Type: ...*' line ({', '.join(EXERCISE_TYPES)})")
        else:
            seen.add(kind.group(1))
        if "- [ ]" not in text:
            report.error(rel(path), f"'{m.group(1)}' needs a 'Done when' checklist")
    for missing in [t for t in EXERCISE_TYPES if t not in seen]:
        report.error(rel(path), f"needs at least one '{missing}' exercise")


def check_quiz(mod_id: str, objectives: list[str] | None, report: Report) -> None:
    path = MODULES_DIR / mod_id / "quiz.yml"
    where = rel(path)
    data = load_yaml(path, report)
    if data is None or not check_schema(data, QUIZ_SCHEMA, where, report):
        return
    if data["module"] != mod_id:
        report.error(where, f"module must be '{mod_id}'")

    seen_ids: set[str] = set()
    covered: set[int] = set()
    for q in data["questions"]:
        qid = q["id"]
        loc = f"{where} [{qid}]"
        if qid in seen_ids:
            report.error(loc, "duplicate question id")
        seen_ids.add(qid)

        if objectives is not None:
            if q["objective"] > len(objectives):
                report.error(loc, f"objective {q['objective']} does not exist (lesson has {len(objectives)})")
            else:
                covered.add(q["objective"])

        expl = " ".join(q["explanation"].split())
        if expl.lower() in FILLER or len(expl.split()) < 12:
            report.error(loc, "explanation must teach (at least 12 words), not just confirm")

        opts = q.get("options")
        ans = q["answer"]
        qtype = q["type"]
        if qtype == "multiple_choice":
            if not opts or len(opts) < 3:
                report.error(loc, "multiple_choice needs at least 3 options")
                continue
            if len({o.strip().lower() for o in opts}) != len(opts):
                report.error(loc, "options must be distinct")
            if any(re.search(r"\b(all|none) of the above\b", o, re.I) for o in opts):
                report.error(loc, "avoid 'all/none of the above'; write a plausible distractor")
            if not isinstance(ans, int) or isinstance(ans, bool) or not 0 <= ans < len(opts):
                report.error(loc, f"answer must be a 0-based index into options (0 to {len(opts) - 1})")
        elif qtype == "true_false":
            if opts:
                report.error(loc, "true_false questions must not have options")
            if not isinstance(ans, bool):
                report.error(loc, "true_false answer must be true or false")
        elif qtype == "ordering":
            if not opts or len(opts) < 3:
                report.error(loc, "ordering needs at least 3 options")
                continue
            if (not isinstance(ans, list) or sorted(ans) != list(range(len(opts)))
                    or any(isinstance(a, bool) for a in ans)):
                report.error(loc, "ordering answer must list every option index once, in the correct order")
            elif ans == list(range(len(opts))):
                report.error(loc, "ordering options are already in the correct order; scramble them")

    if objectives is not None:
        uncovered = [i for i in range(1, len(objectives) + 1) if i not in covered]
        if uncovered:
            report.error(where, f"objectives not covered by any question: {uncovered}")


def check_shots(mod_id: str, report: Report):
    mdir = MODULES_DIR / mod_id
    path = mdir / "shots.yml"
    where = rel(path)
    data = load_yaml(path, report)
    if data is None or not check_schema(data, SHOTS_SCHEMA, where, report):
        return None
    if data["module"] != mod_id:
        report.error(where, f"module must be '{mod_id}'")
    files = [s["file"] for s in data["shots"]]
    for dup in {f for f in files if files.count(f) > 1}:
        report.error(where, f"duplicate shot file {dup}")
    for shot in data["shots"]:
        exists = (mdir / "images" / shot["file"]).exists()
        if shot["status"] == "todo":
            report.todo_shots.append(f"{mod_id}/images/{shot['file']}")
        elif not exists:
            report.error(where, f"{shot['file']} is '{shot['status']}' but the image file is missing")
    return data


# --------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--quiet", action="store_true", help="only print errors and the summary")
    args = parser.parse_args()

    report = Report()
    course = check_course(report)
    if course is None:
        print("\n".join(f"ERROR   {e}" for e in report.errors))
        return 1
    glossary = check_glossary(course, report)
    icons = check_icons(report)
    demos = check_demos(report)
    check_pages(demos, icons, report)

    active = [m for m in course["modules"] if m["status"] != "planned"]
    for mod in active:
        mdir = MODULES_DIR / mod["id"]
        if not mdir.is_dir():
            report.error("course.yml", f"module {mod['id']} is '{mod['status']}' but modules/{mod['id']}/ is missing")
            continue
        front = check_lesson(mod, course, glossary, report)
        objectives = front.get("objectives") if isinstance(front, dict) else None
        if objectives is not None and not isinstance(objectives, list):
            objectives = None
        check_exercises(mod["id"], report)
        check_quiz(mod["id"], objectives, report)
        shots = check_shots(mod["id"], report)
        check_images(mod["id"], shots, icons, demos, report)
        if mod["status"] == "done":
            if any(v.startswith(f"modules/{mod['id']}/") for v in report.verify):
                report.error(mod["id"], "status is 'done' but VERIFY markers remain")
            if any(t.startswith(f"{mod['id']}/") for t in report.todo_shots):
                report.error(mod["id"], "status is 'done' but shots are still 'todo'")

    if not args.quiet:
        for title, items in (
            ("Shots still todo", report.todo_shots),
            ("Image links with no file yet", report.missing_images),
            ("VERIFY markers", report.verify),
        ):
            print(f"\n{title} ({len(items)}):")
            for item in items:
                print(f"  - {item}")
        print()
    for w in report.warnings:
        print(f"WARNING {w}")
    for e in report.errors:
        print(f"ERROR   {e}")

    print(
        f"\n{len(active)} module(s) checked: {len(report.errors)} error(s), "
        f"{len(report.warnings)} warning(s), {len(report.todo_shots)} todo shot(s), "
        f"{len(report.verify)} VERIFY marker(s)."
    )
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main())
