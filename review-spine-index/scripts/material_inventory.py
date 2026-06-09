#!/usr/bin/env python3
"""Create a Markdown inventory for ReviewSpine source materials."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


IGNORED_DIRS = {".git", "__pycache__", "review_spine_output"}


def file_sha256(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()[:16]


def load_materials_dir(default: Path) -> Path:
    config_path = Path("review_spine_output") / "review_config.json"
    if not config_path.exists():
        return default
    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except Exception:
        return default
    value = data.get("materials_dir") or default
    return Path(value)


def iter_files(root: Path):
    for path in sorted(root.rglob("*")):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if path.is_file():
            yield path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("materials_dir", nargs="?", help="Materials directory")
    parser.add_argument(
        "--output",
        default="review_spine_output/source_inventory.md",
        help="Markdown output path",
    )
    args = parser.parse_args()

    root = Path(args.materials_dir) if args.materials_dir else load_materials_dir(Path("."))
    root = root.expanduser().resolve()
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# Source Inventory",
        "",
        f"Materials root: `{root}`",
        "",
        "| Source ID | Relative Path | Type | Size Bytes | SHA256 Prefix | Notes |",
        "|---|---|---|---:|---|---|",
    ]

    if not root.exists():
        lines.append(f"| SRC-000 | `{root}` | missing | 0 |  | Materials root not found |")
    else:
        for index, path in enumerate(iter_files(root), start=1):
            rel = path.relative_to(root)
            lines.append(
                f"| SRC-{index:03d} | `{rel}` | `{path.suffix.lower() or 'file'}` | "
                f"{path.stat().st_size} | `{file_sha256(path)}` |  |"
            )

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
