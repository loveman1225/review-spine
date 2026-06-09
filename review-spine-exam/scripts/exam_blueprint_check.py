#!/usr/bin/env python3
"""Check whether ReviewSpine mock exams are tied to a blueprint and KP IDs."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


KP_RE = re.compile(r"\bKP-[A-Za-z0-9][A-Za-z0-9._-]*")


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore") if path.exists() else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", nargs="?", default="review_spine_output")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    root = Path(args.output_dir)
    blueprint = root / "exam_blueprint.md"
    mock_dir = root / "mock_exams"
    answer_dir = root / "mock_exam_answer_keys"

    lines = [
        "# Mock Exam Review Report",
        "",
        "| Check | Status | Notes |",
        "|---|---|---|",
    ]
    blocked = False

    blueprint_ok = blueprint.exists()
    blocked = blocked or not blueprint_ok
    lines.append(f"| `exam_blueprint.md` exists | {'PASS' if blueprint_ok else 'BLOCKED'} |  |")

    mocks = sorted(mock_dir.glob("*.md")) if mock_dir.exists() else []
    if not mocks:
        lines.append("| Mock exams present | WARN | No mock exams found. |")
    else:
        lines.append(f"| Mock exams present | PASS | {len(mocks)} file(s). |")

    for mock in mocks:
        text = read_text(mock)
        kp_count = len(set(KP_RE.findall(text)))
        ok = kp_count > 0
        blocked = blocked or not ok
        lines.append(f"| `{mock.name}` uses KP IDs | {'PASS' if ok else 'BLOCKED'} | {kp_count} IDs found. |")

        answer = answer_dir / mock.name.replace(".md", "_answers.md")
        if not answer.exists():
            alt = answer_dir / (mock.stem + "_answers.md")
            answer = alt
        ok = answer.exists()
        blocked = blocked or not ok
        lines.append(f"| `{mock.name}` answer key | {'PASS' if ok else 'BLOCKED'} | `{answer}` |")

    final_status = "PASS" if not blocked else "BLOCKED"
    lines.extend(["", f"Final status: **{final_status}**", ""])
    report = "\n".join(lines)

    if args.write:
        root.mkdir(parents=True, exist_ok=True)
        (root / "mock_exam_review_report.md").write_text(report, encoding="utf-8")
    print(report)
    return 1 if blocked else 0


if __name__ == "__main__":
    raise SystemExit(main())
