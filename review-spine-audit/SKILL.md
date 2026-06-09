---
name: review-spine-audit
description: Audits ReviewSpine outputs for missing artifacts, unsupported textbook or exam claims, weak source grounding, shallow knowledge maps, poor question-to-knowledge alignment, unbalanced mock exams, and incomplete final review packs. Use before declaring a ReviewSpine review workflow complete.
---

# ReviewSpine Audit

Use this skill before calling a ReviewSpine workflow complete.

## Required Checks

1. Artifact completeness.
2. `material_source_map.md` exists and records legal/user-provided source basis.
3. Textbook metadata is confirmed or ambiguity is explicitly recorded.
4. Source inventory covers the materials named in config.
5. Chapter map, concept map, formula/definition bank, exercise index, and
   knowledge-point registry exist before practice generation.
6. Question-to-knowledge alignment uses stable knowledge-point IDs.
7. Explanations are grounded in indexed materials or clearly marked as generated
   reasoning.
8. Mock exams are generated from `exam_blueprint.md`, not from an implicit topic
   mix.
9. Mock exam topic weights, question types, difficulty distribution, and time
   limit match the blueprint.
10. No long copyrighted textbook passages, full copyrighted exercise sets, or
    unauthorized source links are included in final artifacts.
11. Weakness maps are based on user answers, wrong questions, or repeated
    patterns, not invented.
12. Final review manifest lists every deliverable and unresolved risk.

## Scripts

Run when available:

```bash
python scripts/coverage_audit.py review_spine_output --write
python ../review-spine-exam/scripts/exam_blueprint_check.py review_spine_output --write
```

If relative script paths do not match the runtime location, resolve the scripts
from the installed `review-spine-audit` and `review-spine-exam` skill folders.

## Required Outputs

- `review_spine_output/coverage_audit.md`
- `review_spine_output/final_review_manifest.md`

Do not mark the task complete if required artifacts are missing, if source
grounding is unclear, if mock exams lack a blueprint, or if question alignments
are generic labels rather than knowledge-point IDs.

## Final Manifest

`final_review_manifest.md` must include:

- configuration summary
- source list and legal/user-provided basis
- required artifacts and paths
- practice sets and mock exams generated
- known gaps
- recommended next review actions
