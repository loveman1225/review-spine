---
name: review-spine
description: Orchestrates a textbook- and exam-material-driven review workflow. Use when Codex needs to identify a textbook from a cover image, title, ISBN, or author; locate legal digital access; index textbook chapters, examples, exercises, notes, past papers, or mock exams; map questions to knowledge points; generate grounded review plans, practice sets, and mock exams; or audit review materials for coverage, difficulty balance, and source grounding.
---

# ReviewSpine Orchestrator

Use this skill as the suite entrypoint. It routes review tasks to intake,
source discovery, material indexing, exam/question alignment, and audit branch
skills.

ReviewSpine is a material-grounded review workflow, not a generic summarizer.
Its job is to identify authoritative review sources, build a knowledge and
exercise map, align questions to knowledge points, generate exam-style practice,
and audit the result before declaring a review pack complete.

Never help locate pirated books, solution manuals, leaked exams, or paywalled
materials through unauthorized sources. Search only for legal access such as
publisher pages, official companion sites, open textbooks, public previews,
library or archive lending pages, institutional portals named by the user, and
materials the user provides or has permission to use.

## Required Configuration

Prefer reading `review_spine_output/review_config.json`. If it is missing or
incomplete, route to `review-spine-intake` or ask for the same fields directly.

Required fields:

| Field | Allowed Values |
|---|---|
| `workflow` | `textbook_only`, `past_papers`, `full_exam_review`, `wrong_question_review` |
| `course_name` | free text |
| `exam_scene` | `closed_book`, `open_book`, `course_final`, `entrance_exam`, `certification`, `interview`, `other` |
| `tier` | `flash`, `pro` |
| `output_language` | `en`, `zh`, `bilingual` |
| `book_title` | free text or empty |
| `book_author` | free text or empty |
| `book_edition` | free text or empty |
| `isbn` | free text or empty |
| `materials_dir` | path or empty |
| `exam_papers_dir` | path or empty |
| `wrong_questions_dir` | path or empty |
| `exam_date` | ISO date or empty |
| `review_days` | integer or empty |
| `target_score` | free text or empty |
| `source_policy` | `legal_only` |
| `special_requirements` | list |
| `export_formats` | list from `markdown`, `pdf`, `docx`, `anki_csv`, `xlsx` |

## Non-Negotiable Route

1. If configuration is missing, use `review-spine-intake` before substantive
   work. Do not infer a textbook edition, exam scope, or source legality when
   the evidence is ambiguous.
2. If the user provides only a textbook image, book title, author, edition, or
   ISBN, use `review-spine-source` first. Confirm metadata before indexing.
3. If source discovery is needed, search only legal access routes. If a legal
   digital copy is not available, ask the user to provide a PDF, scan, photos,
   notes, or other materials they are allowed to use.
4. Always create or verify `material_source_map.md` before generating summaries,
   question mappings, or mock exams.
5. Use `review-spine-index` to build the material inventory, textbook/chapter
   map, concept map, formula/definition bank, example/exercise index, and
   knowledge-point registry.
6. If the user provides past papers, mock exams, or wrong questions, use
   `review-spine-exam` to align each question to knowledge points before writing
   explanations or generating new practice.
7. Generate mock exams from an explicit `exam_blueprint.md` that defines topic
   weights, question types, difficulty distribution, time limit, and scoring.
8. Avoid reproducing long copyrighted textbook passages or whole copyrighted
   exercise sets. Prefer page references, exercise IDs, paraphrased summaries,
   solution strategies, and newly generated analogous questions.
9. Run `review-spine-audit` before declaring work complete. Do not complete the
   task if required artifacts are missing, source grounding is weak, question
   mappings are generic, or mock exams are not traceable to the blueprint.

## Standard Artifacts

Write workflow artifacts under `review_spine_output/` unless the user asks
otherwise.

Common required artifacts:

- `review_config.json`
- `review_config.md`
- `material_source_map.md`
- `source_inventory.md`
- `textbook_metadata.md`
- `chapter_map.md`
- `knowledge_dossier.md`
- `concept_map.md`
- `formula_definition_bank.md`
- `example_exercise_index.md`
- `knowledge_point_registry.md`
- `review_rationale_matrix.md`
- `coverage_audit.md`
- `final_review_manifest.md`

When past papers, mock exams, or wrong questions are provided:

- `question_inventory.md`
- `question_knowledge_alignment.md`
- `solution_explanation_bank.md`
- `weakness_gap_map.md`

When generating practice or mock exams:

- `exam_blueprint.md`
- `practice_sets/`
- `mock_exams/`
- `mock_exam_answer_keys/`
- `mock_exam_review_report.md`

## Review Rationale Matrix Requirement

`review_rationale_matrix.md` must be created before final practice generation.
It is the execution plan, not a post-hoc summary.

| Row ID | Review Unit | Source Anchor | Knowledge Function | Exam Relevance | Exercise/Past-Paper Anchor | Planned Review Action | Final Check |
|---|---|---|---|---|---|---|---|

The first row must justify the whole review strategy: why the selected
structure fits the exam scene, how the source materials constrain it, which
chapters or question types deserve weight, and how final outputs will be
checked. Subsequent rows should follow chapters, knowledge clusters, theorem or
formula groups, exercise types, past-paper patterns, and weak-point clusters.

If most rows say only "review this chapter" or "practice more", stop and redo
the index or exam-alignment stage.

## Branch Map

- Missing or incomplete config: use `review-spine-intake`.
- Book image, title, author, ISBN, edition, or legal access lookup: use
  `review-spine-source`.
- PDFs, scans, notes, textbooks, slides, or exercise extraction: use
  `review-spine-index`.
- Past papers, mock papers, wrong questions, alignment, explanations, practice
  sets, or mock exam generation: use `review-spine-exam`.
- Completion checks, coverage checks, source grounding, and quality review: use
  `review-spine-audit`.

If another branch skill is unavailable, follow the referenced workflow locally
and produce the same artifacts.
