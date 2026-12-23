# Project rules

These rules come from the course seed (section 8) and apply to every session.

- Audience is a complete beginner: define terms, keep sentences short, one idea per paragraph.
- Target Bitwig Studio 5.2.7, 8-Track edition. Never require a device or feature 8-Track lacks.
- Never invent menu paths, shortcuts or device names. Mark unverified facts with
  `<!-- VERIFY: ... -->`.
- Every lesson ends with hands-on exercises; every module has a quiz and a shot list.
- Run `scripts/validate.py` before every commit; do not commit if it fails.
- Keep v6-only content in module 11 (on the back burner; the learner stays on 5.2.7).
- Teach by feel, not science: say what a move does to the sound (snap, boom, warmth, air).
  Each lesson gets `!!! flavor` and `!!! play` boxes, `:bw-KEY:` icons for UI controls and
  figures from `scripts/make_figures.py` where a picture helps.
- Never introduce a musical idea without something to hear: use a `:demo-KEY:` player.
- Do not assume the learner remembers a term from an earlier module: add a one-line reminder.
- Reuse existing screenshots first (cross-module links, close-ups). New ones go in the module's
  `shots.yml` as `todo` and in `SCREENSHOT-TODO.md`.
- Commit one module at a time with a clear message, e.g. `Add module 03: rhythm and drums`.

# Repo notes

- Formats and schemas: lesson front matter and section order, `quiz.yml`, `shots.yml`,
  `course.yml` and `glossary.yml` are described in `README.md` and enforced by
  `scripts/validate.py`. Change the validator and README together.
- New terms go in **bold** inside a lesson's `## Concepts` section and must have an entry in
  `glossary.yml` (the validator checks this). The site build links them to the glossary.
- Screenshot links can point at images that do not exist yet, but every linked image must
  have an entry in the module's `shots.yml`.
- Local check before committing:
  ```bash
  python scripts/validate.py && python scripts/build_quizzes.py && mkdocs build --strict -f site/mkdocs.gen.yml
  ```
- `site/docs/` and `site/public/` are generated. Never edit or commit them.
