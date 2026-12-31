#!/usr/bin/env python3
"""Validate catalog-specific invariants; Linkguard handles Markdown links."""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = ("README.md", "COMPATIBILITY.md", "RESEARCH_NOTES.md", "CONTRIBUTING.md")
PROJECT = re.compile(r"^\s*-\s+\*\*\[[^\]]+\]\((https?://[^)]+)\)\*\*", re.MULTILINE)

def check_catalog(root: Path) -> tuple[list[str], int]:
    failures = [
        f"Required file missing: {name}"
        for name in FILES
        if not (root / name).is_file()
    ]
    readme = root / "README.md"
    if not readme.is_file():
        return failures, 0

    data = readme.read_text(encoding="utf-8")
    start_marker = "\n## Projects\n"
    end_marker = "\n## Region-specific marketplaces\n"
    start = data.find(start_marker)
    end = data.find(end_marker)
    if start < 0 or end < start:
        failures.append("README.md catalog section markers missing or out of order")
        return failures, 0

    # Count primary catalog projects, not regional marketplace links or communities.
    project_targets = PROJECT.findall(data[start + len(start_marker):end])
    for url, count in Counter(project_targets).items():
        if count > 1:
            failures.append(f"Duplicate primary project entry: {url}")
    if len(project_targets) < 20:
        failures.append("README.md should have at least 20 primary project entries")
    return failures, len(project_targets)


def main() -> int:
    if len(sys.argv) > 1:
        print("Usage: python3 scripts/validate_catalog.py (use Linkguard for link checks)", file=sys.stderr)
        return 2
    failures, count = check_catalog(ROOT)
    for item in failures:
        print(f"FAIL: {item}", file=sys.stderr)
    print(f"Checked {len(FILES)} required documents and {count} primary project entries.")
    if failures:
        return 1
    print("Catalog validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
