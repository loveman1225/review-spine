---
name: review-spine-exam
description: Aligns past papers, mock exams, textbook exercises, and wrong questions to ReviewSpine knowledge points, writes explanations, creates practice sets, and generates blueprint-grounded mock exams. Use when Codex needs to parse questions, tag topics, estimate difficulty, explain solutions, identify weak points, or produce exam-style papers from indexed course materials.
---

# ReviewSpine Exam and Practice

Use this branch after materials have been indexed, or when the user's main input
is past papers, mock exams, textbook exercises, or wrong questions.

## Required Inputs

- `review_spine_output/review_config.json`
- `review_spine_output/knowledge_point_registry.md`
- `review_spine_output/example_exercise_index.md` when available
- past papers, mock exams, textbook exercises, or wrong questions when provided

## Question Alignment Workflow

1. Create `question_inventory.md` listing every provided question by source,
   page, question number, text availability, and extraction confidence.
2. Create `question_knowledge_alignment.md` mapping each question to one or
   more knowledge-point IDs.
3. For each question, record:
   - topic tags
   - required formulas, definitions, methods, or reasoning patterns
   - difficulty estimate
   - likely traps
   - textbook/example/exercise anchors
   - whether the alignment is certain or tentative
4. Create `solution_explanation_bank.md` with concise, stepwise explanations.
   If an official solution is provided, use it as authoritative. Otherwise,
   mark solutions as generated and verify the reasoning.
5. Create `weakness_gap_map.md` when user answers, wrong questions, or repeated
   error patterns are available.

## Mock Exam Workflow

Do not generate a mock exam before writing `exam_blueprint.md`.

`exam_blueprint.md` must specify:

- exam scene and time limit
- total score
- question types and counts
- topic weights by knowledge-point group
- difficulty distribution
- required coverage constraints
- allowed calculator/open-book conditions if relevant
- scoring rubric style

Then generate:

- `practice_sets/` for topic-targeted practice
- `mock_exams/mock_exam_001.md`
- `mock_exam_answer_keys/mock_exam_001_answers.md`
- `mock_exam_review_report.md`

## Quality Rules

- Prefer newly generated analogous questions over copying copyrighted exercise
  sets.
- Every generated question must include intended knowledge-point IDs.
- Every answer key must include a grading rubric or stepwise score allocation
  when the exam scene uses points.
- If a question depends on a theorem, formula, or definition not found in the
  indexed materials, mark it as external and route to audit.
- Use `scripts/exam_blueprint_check.py` when available to check that the mock
  exam references a blueprint and knowledge-point IDs.

## Required Artifacts

- `question_inventory.md`
- `question_knowledge_alignment.md`
- `solution_explanation_bank.md`
- `weakness_gap_map.md` when applicable
- `exam_blueprint.md` before mock generation
- `practice_sets/` when requested
- `mock_exams/` and `mock_exam_answer_keys/` when requested
- `mock_exam_review_report.md`
