#!/usr/bin/env python3
"""Audit ReviewSpine artifact completeness and basic source grounding."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


REQUIRED_FILES = [
    "review_config.json",
    "review_config.md",
    "material_source_map.md",
    "source_inventory.md",
    "textbook_metadata.md",
    "chapter_map.md",
    "knowledge_dossier.md",
    "concept_map.md",
    "formula_definition_bank.md",
    "example_exercise_index.md",
    "knowledge_point_registry.md",
    "review_rationale_matrix.md",
]


OPTIONAL_EXAM_FILES = [
    "question_inventory.md",
    "question_knowledge_alignment.md",
    "solution_explanation_bank.md",
    "exam_blueprint.md",
]


KP_RE = re.compile(r"\bKP-[A-Za-z0-9][A-Za-z0-9._-]*")


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except FileNotFoundError:
        return ""


def status_row(name: str, ok: bool, note: str = "") -> str:
    status = "PASS" if ok else "BLOCKED"
    return f"| {name} | {status} | {note} |"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", nargs="?", default="review_spine_output")
    parser.add_argument("--write", action="store_true", help="Write coverage_audit.md")
    args = parser.parse_args()

    root = Path(args.output_dir)
    lines = [
        "# ReviewSpine Coverage Audit",
        "",
        "| Check | Status | Notes |",
        "|---|---|---|",
    ]

    blocked = False
    for name in REQUIRED_FILES:
        exists = (root / name).exists()
        blocked = blocked or not exists
        lines.append(status_row(f"Required artifact `{name}`", exists))

    source_map = read_text(root / "material_source_map.md").lower()
    grounding_ok = any(term in source_map for term in ["legal", "user-provided", "provided", "official", "library"])
    blocked = blocked or not grounding_ok
    lines.append(status_row("Source legal/provided basis", grounding_ok, "Check `material_source_map.md`."))

    registry = read_text(root / "knowledge_point_registry.md")
    kp_count = len(set(KP_RE.findall(registry)))
    kp_ok = kp_count > 0
    blocked = blocked or not kp_ok
    lines.append(status_row("Knowledge point IDs", kp_ok, f"{kp_count} IDs found."))

    alignment_path = root / "question_knowledge_alignment.md"
    if alignment_path.exists():
        alignment = read_text(alignment_path)
        aligned_kps = len(set(KP_RE.findall(alignment)))
        ok = aligned_kps > 0
        blocked = blocked or not ok
        lines.append(status_row("Question alignment uses KP IDs", ok, f"{aligned_kps} IDs found."))

    mock_dir = root / "mock_exams"
    if mock_dir.exists():
        blueprint_ok = (root / "exam_blueprint.md").exists()
        blocked = blocked or not blueprint_ok
        lines.append(status_row("Mock exam blueprint exists", blueprint_ok))

    for name in OPTIONAL_EXAM_FILES:
        if (root / name).exists():
            lines.append(status_row(f"Optional exam artifact `{name}`", True))

    final_status = "PASS" if not blocked else "BLOCKED"
    lines.extend(["", f"Final status: **{final_status}**", ""])
    report = "\n".join(lines)

    if args.write:
        root.mkdir(parents=True, exist_ok=True)
        (root / "coverage_audit.md").write_text(report, encoding="utf-8")
    print(report)
    return 1 if blocked else 0


if __name__ == "__main__":
    raise SystemExit(main())
