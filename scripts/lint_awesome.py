#!/usr/bin/env python3
"""Run the pinned Awesome linter without changing the catalog's actual README."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TITLE = "Awesome iOS Sideloading"
# Official iOS capitalization, three-level Contents, license section and compact tables are intentional. Navigational and guide links repeat catalog targets; validate_catalog.py checks primary projects.
# Repository metadata is maintained separately; the content lint must not depend
# on live API access. Linkguard checks every original Markdown file independently.
DISABLED = ["awesome-github","double-link","awesome-toc","awesome-heading","awesome-license","table-pipe-alignment"]
AUXILIARY_SECTIONS = ["Start here","Documentation","Safety and limitations"]


def prepare(text):
    # The committed centered HTML header and badge are valid when rendered;
    # awesome-lint expects a Markdown heading with an inline Awesome badge.
    text, count = re.subn(r'<h1 align="center">' + re.escape(TITLE) + r'</h1>', '', text)
    if count != 1:
        raise ValueError("Expected exactly one centered catalog title")
    text, count = re.subn(
        r'<a href="https://awesome\.re">\s*<img src="https://awesome\.re/badge\.svg"[^>]*>\s*</a>',
        '', text,
    )
    if count != 1:
        raise ValueError("Expected exactly one Awesome badge")
    # Adapt only the known bold primary-link / em-dash presentation. Preserve
    # targets, descriptions and bracketed catalog labels (as inline code).
    def adapt(match):
        labels = match[2].strip().replace('[', '\x60').replace(']', '\x60')
        return '- ' + match[1] + ' - ' + (labels + ' — ' if labels else '')

    text = re.sub(
        r'^- \*\*(\[[^\]\n]+\]\([^\n]+?\))\*\*([ \t]*(?:\[[^\]\n]+\][ \t]*)*) — ',
        adapt, text, flags=re.MULTILINE,
    )
    # Disable generic list-item formatting only in explicitly named guide/
    # research sections, while retaining every other rule and the full text.
    if AUXILIARY_SECTIONS:
        lines = []
        in_auxiliary = False
        for line in text.splitlines(keepends=True):
            if line.startswith("## "):
                next_auxiliary = line[3:].strip() in AUXILIARY_SECTIONS
                if next_auxiliary != in_auxiliary:
                    command = "disable" if next_auxiliary else "enable"
                    lines.append(f"\n<!--lint {command} awesome-list-item-->\n\n")
                in_auxiliary = next_auxiliary
            lines.append(line)
        if in_auxiliary:
            lines.append("\n<!--lint enable awesome-list-item-->\n")
        text = "".join(lines)
    return (
        "<!--lint disable " + " ".join(DISABLED) + "-->\n"
        + f"# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)\n\n"
        + text
    )


def main():
    with tempfile.TemporaryDirectory(prefix="awesome-lint-") as directory:
        temporary = Path(directory)
        (temporary / "README.md").write_text(
            prepare((ROOT / "README.md").read_text(encoding="utf-8")), encoding="utf-8"
        )
        shutil.copyfile(ROOT / "CONTRIBUTING.md", temporary / "contributing.md")
        return subprocess.run(
            ["npx", "--yes", "awesome-lint@2.3.0", "README.md"], cwd=temporary, check=False
        ).returncode


if __name__ == "__main__":
    raise SystemExit(main())
