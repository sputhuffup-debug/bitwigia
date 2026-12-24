# bitwigia: Music Production with Bitwig Studio

A beginner-to-intermediate music production course for one learner with no prior music or
production knowledge. By the end you can write, arrange, mix and export a complete track.

- **Software:** Bitwig Studio **5.2.7**, **8-Track** edition. Every core lesson fits inside
  8-Track's limits. Bitwig 6 material lives only in the optional module 11.
- **Format:** plain Markdown and YAML in this repo, published as a static site
  (MkDocs Material) with interactive quizzes and flashcards generated from the YAML.

The master outline and each module's status are in [`course.yml`](course.yml).

## Run the site locally

You need Python 3.10 or newer.

```bash
python -m venv .venv && source .venv/bin/activate
```

```bash
pip install -r requirements.txt
```

```bash
python scripts/validate.py && python scripts/build_quizzes.py
```

```bash
mkdocs serve -f site/mkdocs.gen.yml
```

Then open <http://127.0.0.1:8000>. Re-run `build_quizzes.py` after editing course files;
`mkdocs serve` only watches the generated `site/docs/` folder.

## How the repo is laid out

```
course.yml                  master outline: module order, titles, status
glossary.yml                every defined term (lessons link to it)
modules/NN-name/
  lesson.md                 the lesson (front matter + 5 fixed sections, optional Course track)
  exercises.md              hands-on tasks in Bitwig
  quiz.yml                  5 to 8 quiz questions
  shots.yml                 screenshot shot list
  images/                   screenshots for this module
  figures/                  generated diagrams (scripts/make_figures.py)
  projects/                 optional checkpoint projects (.zip or .bwproject) to download
pages/                      extra site pages: troubleshooting and milestones
site/demos.yml              the "Hear it" audio demos used as :demo-KEY:
SCREENSHOT-TODO.md          what still has to be captured in Bitwig
icons/                      Bitwig UI icons used inline as :bw-KEY:
scripts/make_figures.py     draws the SVG diagrams
scripts/annotate_shots.py   outlines areas on captured screenshots
scripts/validate.py         checks everything below; fails the build on any error
scripts/build_quizzes.py    generates site/docs/ (lessons, quiz pages, flashcards, glossary)
site/mkdocs.yml             MkDocs Material config (site/docs and site/public are generated)
site/assets/                quiz/flashcard JavaScript and CSS
.github/workflows/publish.yml   validate, build and deploy to GitHub Pages on push to main
```

## Publishing

Pushing to `main` runs the workflow: validate, build, deploy. Pull requests run validate and
build only. One-time setup: in the GitHub repo, go to **Settings > Pages** and set
**Source** to **GitHub Actions**.

## Formats

All rules below are enforced by `scripts/validate.py`.

### Module status (`course.yml`)

`planned` (no files yet; skipped) → `draft` → `review` → `done`. A module cannot be `done`
while it still has `VERIFY` markers or `todo` shots.

### Lessons (`lesson.md`)

Front matter: `id` (matches the folder), `title`, `duration_minutes`, `prerequisites`
(earlier module ids), `objectives`, `bitwig_version: "5.2.7"`, `edition: 8-Track`.

Body: exactly these `##` sections, in order: **Why this matters** (2 to 4 sentences),
**Concepts**, **Walkthrough**, **Common mistakes**, **Recap** (3 to 5 bullets). Use `###`
for sub-sections.

Modules 01 to 09 can also have a **Course track** section, right after the Walkthrough. It
adds that module's skill to the one song the learner builds across the course (120 BPM,
A minor, a project called `My Track`). It must contain a `??? note "Catch-up: ..."` box
that rebuilds the song up to this point, and end by saving a numbered copy with Save as
(`My Track v03`). Every term written in **bold** inside Concepts must be in
`glossary.yml` (as a term or alias). On the site, clicking the term opens a small popup
with its definition, so the reader stays in the lesson.

Walkthroughs teach by building something, not by listing steps. Open with a
**What you will build** line. Give each `###` step a sentence or two on why it matters, then
the numbered actions, then what the learner should hear or see (*You should hear:*,
*Listen for:*) and what to check when it does not work (*If you hear nothing:*). End with a
**Checkpoint** that says what should be true and to save the project.

Facts that have not been checked against the 5.2 user guide get a comment:
`<!-- VERIFY: what to check -->`. The site shows a "draft" notice on lessons that still
have any.

Every lesson should also have at least one `!!! flavor "..."` box (what a move does to the
sound: more snap, more boom, more air) and one `!!! play "..."` box (things to tweak and
listen to). The validator fails a lesson that is missing either. Write by feel: describe what a
control does to the sound rather than the science behind it.

### Bitwig UI icons (`icons/`)

Write `:bw-KEY:` in a lesson or exercise, e.g. `Click :bw-metronome: to hear the click`. The
site shows the Bitwig icon followed by its name in bold. Each icon is listed in
`icons/icons.yml` (`key`, `label`, `where`) and cropped at native size to `icons/KEY.png`.
Labels are the names Bitwig shows in the footer when you hover the control.

### Audio demos (`:demo-KEY:`)

Write `:demo-KEY:` on a line of its own and the site shows a small player there. Titles and
listening prompts live in `site/demos.yml`; the sound is made live in the browser by
`site/assets/demos.js`, so there are no audio files. Add a new demo to both files. Never
introduce a musical idea without something to hear.

`node scripts/test_demos.js` opens every page of a built site in a browser, presses every demo
button and fails if one is silent. Run it after changing `demos.js` (it needs Playwright).

### Extra pages (`pages/`)

Each `pages/NAME.md` becomes a top-level site page. Start with a `# Title`. Link screenshots as
`../modules/NN-name/images/x.png` and lessons as `../modules/NN-name/lesson.md`; the build
adjusts the paths. Lessons link here with `../../pages/NAME.md`.

### Checkpoint projects (`projects/`)

Put `.zip` or `.bwproject` files in a module's `projects/` folder and the lesson page offers them
as downloads. Check that they hold no personal samples or file paths. Bitwig also writes the
account e-mail and the user folder into every `.bwproject`, so save course projects from a
login that is used only for the course.

### Reusing screenshots

Use an existing screenshot before asking for a new one. A lesson can link another module's image
with `../NN-name/images/x.png`; its shot entry stays in the module that owns the file.
`scripts/annotate_shots.py` can also cut a labelled close-up out of a bigger capture (`CROPS`).

### Outlined screenshots

`scripts/annotate_shots.py` takes a captured screenshot and writes copies with one area
outlined in orange (the rest dimmed), plus an overview with every area outlined and
labelled. Use it when a lesson introduces parts of the interface. Each output image still
needs a shot entry. Re-run the script after re-capturing the source image.

### Figures (`figures/`)

Diagrams (waveforms, keyboards, piano rolls, sound shapes) are drawn by
`scripts/make_figures.py` into `modules/NN-name/figures/*.svg`. Link them like images:
`![Alt text](figures/name.svg)`. They need no shot entry, but the file must exist. Re-run the
script after editing it.

### Exercises (`exercises.md`)

Front matter `module` and `title`, then one or more `## Exercise N: ...` sections, each with
a "Done when" checklist. Under each heading (and under
`## Challenge`) goes a type line: `*Type: Follow along*` (exact steps), `*Type: Experiment*`
(change something and listen) or `*Type: Independent challenge*` (a goal, no steps). Every module
needs at least one of each; the quiz is the fourth type, the knowledge check. The site remembers
ticked boxes in the reader's browser.

### Quizzes (`quiz.yml`)

```yaml
module: 01-daw-basics
questions:
  - id: q1
    type: multiple_choice      # multiple_choice | true_false | ordering
    objective: 1               # 1-based index into the lesson's objectives
    question: ...
    options: [..., ..., ...]   # not used by true_false
    answer: 0                  # see below
    explanation: >             # at least 12 words; teach, don't just confirm
      ...
    difficulty: easy           # easy | medium | hard
```

- `multiple_choice`: 3+ distinct options, `answer` is a 0-based index. No "all/none of the
  above".
- `true_false`: no options, `answer` is `true` or `false`.
- `ordering`: options listed scrambled; `answer` is the list of option indexes in the
  correct order, e.g. `[1, 3, 2, 0]`.
- 5 to 8 questions per module, every objective covered at least once.

### Screenshots (`shots.yml`)

```yaml
module: 01-daw-basics
shots:
  - file: 01-window-overview.png   # NN-short-description.png
    status: todo                   # todo | captured | approved
    setup: What to set up in Bitwig before capturing
    frame: What to capture (full window, or a crop)
    annotate: What to highlight (optional)
```

Lessons are written first with image links to files that do not exist yet; the site shows a
dashed "Screenshot coming" box instead. Every image linked from a lesson must have a shot
entry. The validator lists every `todo` shot and every missing image.

**Capture conventions:**

- Window size **1600 x 1000** pixels, saved as PNG to the module's `images/` folder.
- Default Bitwig theme, **Single Display (Large)** display profile, Arrange view unless the
  shot says otherwise.
- No personal plug-ins, user names or file paths visible.
- After capturing, set the shot's `status` to `captured`; after review, `approved`.

## Licence

BSD 3-Clause; see [LICENSE](LICENSE).
