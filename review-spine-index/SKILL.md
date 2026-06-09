---
name: review-spine-index
description: Indexes textbooks, PDFs, scans, notes, slides, examples, and exercises into ReviewSpine artifacts. Use when Codex needs to split course materials by chapter or page, build concept maps, formula and definition banks, exercise indexes, knowledge-point registries, and source-grounded review dossiers before practice or exam generation.
---

# ReviewSpine Material Index

Use this branch after `review-spine-source` or whenever the user has provided
course materials that should be converted into a structured review base.

## Required Inputs

- `review_spine_output/review_config.json`
- `review_spine_output/material_source_map.md`
- One or more user-provided or legally accessible materials

## Workflow

1. Run `scripts/material_inventory.py` when available to create or refresh
   `review_spine_output/source_inventory.md`.
2. Extract or infer a table of contents. If OCR or PDF extraction is partial,
   mark confidence and gaps.
3. Build `chapter_map.md` with chapter, section, page range, source ID, and
   confidence.
4. Build `knowledge_dossier.md` with concise chapter-level summaries, key
   concepts, prerequisites, and exam relevance.
5. Build `concept_map.md` showing prerequisite and dependency relationships.
6. Build `formula_definition_bank.md` for definitions, formulas, theorems,
   conditions, common transformations, and usage notes.
7. Build `example_exercise_index.md` with example IDs, exercise IDs, page
   anchors, topic tags, and difficulty estimates. Do not reproduce long
   copyrighted exercise sets; use IDs, short paraphrases, and skill labels.
8. Build `knowledge_point_registry.md` with stable knowledge-point IDs used by
   past-paper alignment and mock exam generation.
9. Build `review_rationale_matrix.md` before generating final practice.

## Required Artifacts

- `review_spine_output/source_inventory.md`
- `review_spine_output/chapter_map.md`
- `review_spine_output/knowledge_dossier.md`
- `review_spine_output/concept_map.md`
- `review_spine_output/formula_definition_bank.md`
- `review_spine_output/example_exercise_index.md`
- `review_spine_output/knowledge_point_registry.md`
- `review_spine_output/review_rationale_matrix.md`

## Knowledge Point IDs

Use stable IDs so later artifacts can reference them:

```text
KP-<chapter>-<section>-<short-topic>
```

Example:

```text
KP-02-03-cauchy-integral-formula
```

Every knowledge point should include:

- source anchor
- definition or rule
- prerequisites
- typical exam operations
- related examples or exercises
- common errors
- confidence and unresolved gaps
