#!/usr/bin/env python3
"""
Fail the build if a source Markdown table did not reach the rendered HTML.

Evidence checklists in this guide are Markdown tables. A prior Astro build
silently rendered any table indented 4+ spaces as a code block instead of a
table - this check exists so that regression can never ship again.
"""
import pathlib
import re
import sys

CONTENT_DIR = pathlib.Path("content")
PUBLIC_DIR = pathlib.Path("public")

TABLE_HEADER_RE = re.compile(r"^\s{0,3}\|.+\|\s*$")
TABLE_DIVIDER_RE = re.compile(r"^\s{0,3}\|?[\s:|-]+\|?\s*$")


def find_markdown_tables(md_path: pathlib.Path) -> int:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    count = 0
    for i in range(len(lines) - 1):
        if TABLE_HEADER_RE.match(lines[i]) and TABLE_DIVIDER_RE.match(lines[i + 1]) and "-" in lines[i + 1]:
            count += 1
    return count


def main() -> int:
    if not PUBLIC_DIR.exists():
        print(f"ERROR: {PUBLIC_DIR} does not exist - run `hugo` first.")
        return 1

    failures = []
    for md_path in CONTENT_DIR.rglob("*.md"):
        expected = find_markdown_tables(md_path)
        if expected == 0:
            continue
        rel = md_path.relative_to(CONTENT_DIR).with_suffix("")
        # Hugo renders a section's _index.md as the directory's own
        # index.html (e.g. docs/module-a/_index.md -> public/docs/module-a/
        # index.html), not a nested "_index" subdirectory. Map to the parent
        # directory - and to the site root for the top-level _index.md.
        rel_dir = rel.parent if rel.name == "_index" else rel
        html_path = PUBLIC_DIR / rel_dir / "index.html" if str(rel_dir) != "." else PUBLIC_DIR / "index.html"
        if not html_path.exists():
            failures.append(f"{md_path}: no built HTML found to verify against")
            continue
        html = html_path.read_text(encoding="utf-8")
        found = html.count("<table")
        if found < expected:
            failures.append(f"{md_path}: expected >= {expected} table(s), found {found} in {html_path}")

    if failures:
        print("Table rendering check FAILED:")
        for f in failures:
            print(f"  - {f}")
        return 1

    print("Table rendering check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
