# ReviewSpine Skills

ReviewSpine is a Codex skill suite for textbook- and exam-material-driven review.
It is modeled as a workflow suite: intake, legal source discovery, material
indexing, question alignment, mock exam generation, and audit.

## Skills

- `review-spine`: main orchestrator.
- `review-spine-intake`: writes `review_config.json` and `review_config.md`.
- `review-spine-source`: identifies textbook metadata and legal digital access.
- `review-spine-index`: indexes textbooks, notes, slides, examples, and exercises.
- `review-spine-exam`: aligns papers/questions to knowledge points and generates practice.
- `review-spine-audit`: checks coverage, source grounding, and output completeness.

## Install

Copy all `review-spine*` directories into your Codex skills directory:

```powershell
.\install.ps1
```

By default the script installs to `$env:CODEX_HOME\skills` when `CODEX_HOME` is
set, otherwise to `$env:USERPROFILE\.codex\skills`.

## Legal Source Policy

ReviewSpine only searches for legal access routes: publisher pages, official
companion sites, open textbooks, public previews, library/archive lending pages,
institutional portals named by the user, and user-provided materials. It should
not help locate pirated books, leaked exams, unauthorized solution manuals, or
paywall bypasses.

## Typical Use

```text
Use $review-spine. I have a textbook cover image, a PDF of my notes, and three
past papers. Build a knowledge map, align the paper questions to knowledge
points, and generate one mock exam with answers.
```
