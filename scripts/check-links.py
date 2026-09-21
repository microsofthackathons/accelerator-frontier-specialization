#!/usr/bin/env python3
"""
Fail the build if an internal link does not resolve to a built page.

The theme's `card` and `button` shortcodes pass their `href` through Hugo's
`relURL`, which drops the project sub-path when the value starts with `/`.
Always write shortcode hrefs without a leading slash (e.g. `docs/module-b/`,
not `/docs/module-b/`). This script detects that mistake: on a site published
under a sub-path, a link that is missing the sub-path is reported as broken,
because it 404s in the browser even though the target page exists.

Two things make this check easy to get wrong, and both used to mask each other
here - the result was a check that inspected zero links and could only pass:

1. The site is built with `hugo --minify`, which strips quotes from HTML
   attributes (`href=/docs/overview/`). The link pattern must therefore match
   unquoted attribute values as well as quoted ones.
2. Built hrefs are absolute from the server root and include the project
   sub-path, while the `public/` tree on disk does not. The sub-path is
   detected from the rendered canonical URL and stripped before comparison.

The `no internal links were inspected` guard exists so this can never silently
regress to a vacuous pass again.
"""
import pathlib
import re
import sys
from urllib.parse import urlparse

PUBLIC_DIR = pathlib.Path("public")

# Matches href="..." , href='...' and bare href=... (minified output).
LINK_RE = re.compile(r"""href\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'<>`]+))""")

CANONICAL_RE = re.compile(
    r"""<link[^>]*\brel\s*=\s*["']?canonical["']?[^>]*>""", re.IGNORECASE
)

SKIP_PREFIXES = ("/templates/", "/images/", "/index.xml", "/sitemap.xml")


def detect_site_prefix() -> str:
    """Return the URL path the site is published under, e.g. '/my-repo/'."""
    index = PUBLIC_DIR / "index.html"
    if not index.exists():
        return "/"
    html = index.read_text(encoding="utf-8")
    match = CANONICAL_RE.search(html)
    if not match:
        return "/"
    href_match = LINK_RE.search(match.group(0))
    if not href_match:
        return "/"
    raw = href_match.group(1) or href_match.group(2) or href_match.group(3) or ""
    path = urlparse(raw).path or "/"
    if not path.endswith("/"):
        path += "/"
    return path


def iter_hrefs(html: str):
    """Yield hrefs with any fragment or query stripped."""
    for match in LINK_RE.finditer(html):
        raw = match.group(1) or match.group(2) or match.group(3) or ""
        raw = raw.split("#", 1)[0].split("?", 1)[0].strip()
        if raw:
            yield raw


def main() -> int:
    if not PUBLIC_DIR.exists():
        print(f"ERROR: {PUBLIC_DIR} does not exist - run `hugo` first.")
        return 1

    prefix = detect_site_prefix()

    known_paths = {"/"}
    known_files = set()
    for path in PUBLIC_DIR.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(PUBLIC_DIR)
        known_files.add("/" + rel.as_posix())
        if path.name == "index.html":
            parent = rel.parent.as_posix()
            known_paths.add("/" if parent == "." else "/" + parent + "/")

    checked = 0
    failures = []
    for html_path in PUBLIC_DIR.rglob("*.html"):
        html = html_path.read_text(encoding="utf-8")
        for href in iter_hrefs(html):
            if not href.startswith("/"):
                continue
            if href.startswith(SKIP_PREFIXES):
                continue

            checked += 1

            if prefix != "/":
                if href == prefix.rstrip("/"):
                    continue
                if not href.startswith(prefix):
                    failures.append(
                        f"{html_path}: link is missing the site sub-path "
                        f"'{prefix.rstrip('/')}' and will 404 when published: {href} "
                        f"(a shortcode href must not start with '/')"
                    )
                    continue
                target = "/" + href[len(prefix):]
            else:
                target = href

            if target in known_files:
                continue
            normalized = target if target.endswith("/") else target + "/"
            if normalized not in known_paths:
                failures.append(f"{html_path}: broken internal link {href}")

    if failures:
        print("Internal link check FAILED:")
        for failure in sorted(set(failures)):
            print(f"  - {failure}")
        return 1

    if checked == 0:
        print("Internal link check FAILED: no internal links were inspected.")
        print("  The link pattern matched nothing, so this check could only")
        print("  ever report success. Verify the pattern against public/.")
        return 1

    print(f"Internal link check passed ({checked} internal links verified).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
