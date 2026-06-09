---
name: review-spine-intake
description: Collects ReviewSpine review configuration and writes review_config.json and review_config.md. Use before textbook indexing, legal source lookup, past-paper alignment, practice generation, or mock exam creation when the course, textbook, exam scene, materials, timeline, or output requirements are missing or ambiguous.
---

# ReviewSpine Intake

Use this skill before substantive ReviewSpine work when the workflow is not yet
configured.

## Required Output

Create:

- `review_spine_output/review_config.json`
- `review_spine_output/review_config.md`

The JSON must contain:

```json
{
  "workflow": "full_exam_review",
  "course_name": "",
  "exam_scene": "course_final",
  "tier": "flash",
  "output_language": "zh",
  "book_title": "",
  "book_author": "",
  "book_edition": "",
  "isbn": "",
  "materials_dir": "",
  "exam_papers_dir": "",
  "wrong_questions_dir": "",
  "exam_date": "",
  "review_days": null,
  "target_score": "",
  "source_policy": "legal_only",
  "special_requirements": [],
  "export_formats": ["markdown"]
}
```

Allowed values:

- `workflow`: `textbook_only`, `past_papers`, `full_exam_review`,
  `wrong_question_review`
- `exam_scene`: `closed_book`, `open_book`, `course_final`,
  `entrance_exam`, `certification`, `interview`, `other`
- `tier`: `flash`, `pro`
- `output_language`: `en`, `zh`, `bilingual`
- `source_policy`: must be `legal_only`
- `export_formats`: any of `markdown`, `pdf`, `docx`, `anki_csv`, `xlsx`

## Intake Questions

Ask only what is missing. Prefer a compact batch of questions over a long form.

Required minimum:

1. What course or subject is this for?
2. What is the exam or review scene?
3. What materials are available now: textbook image/title, PDF, notes, slides,
   exercises, past papers, mock exams, wrong questions?
4. What is the textbook title, author, edition, or ISBN if known?
5. When is the exam, or how many review days are available?
6. What outputs are needed: knowledge map, exercise alignment, explanations,
   practice sets, mock exams, final review pack?

## Defaults

- Default `workflow` to `full_exam_review` when textbook materials and papers
  are both present.
- Default `workflow` to `textbook_only` when only a textbook or notes are
  present.
- Default `workflow` to `past_papers` when past papers or mock exams are the
  main input.
- Default `workflow` to `wrong_question_review` when the user mainly provides
  wrong questions.
- Default `exam_scene` to `course_final` for university or school courses.
- Default `tier` to `flash`.
- Default `output_language` to the user's language unless a target language is
  explicit.
- Default `export_formats` to `["markdown"]`.
- Always set `source_policy` to `legal_only`.

If the user wants GitHub-shareable output, keep all workflow artifacts generic
and do not hardcode private local paths beyond the generated config.
