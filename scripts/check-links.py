#!/usr/bin/env python3
"""
Fail the build if an internal link does not resolve to a built page.

The theme's `card` and `button` shortcodes pass their `href` through Hugo's
`relURL`, which drops the project sub-path when the value starts with `/`.
Always write shortcode hrefs without a leading slash (e.g. `docs/module-b/`,
not `/docs/module-b/`).
"""
import pathlib
import re
import sys

PUBLIC_DIR = pathlib.Path("public")

LINK_RE = re.compile(r'href="(/[^"#]*)"')


def main() -> int:
    if not PUBLIC_DIR.exists():
        print(f"ERROR: {PUBLIC_DIR} does not exist - run `hugo` first.")
        return 1

    known_paths = set()
    for html_path in PUBLIC_DIR.rglob("index.html"):
        rel = html_path.relative_to(PUBLIC_DIR).parent
        known_paths.add("/" + str(rel).replace("\\\\", "/").rstrip("/") + "/")
    known_paths.add("/")

    failures = []
    for html_path in PUBLIC_DIR.rglob("*.html"):
        html = html_path.read_text(encoding="utf-8")
        for href in LINK_RE.findall(html):
            if href.startswith(("/templates/", "/images/", "/index.xml", "/sitemap.xml")):
                continue
            normalized = href if href.endswith("/") else href + "/"
            if normalized not in known_paths:
                failures.append(f"{html_path}: broken internal link {href}")

    if failures:
        print("Internal link check FAILED:")
        for f in sorted(set(failures)):
            print(f"  - {f}")
        return 1

    print("Internal link check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
