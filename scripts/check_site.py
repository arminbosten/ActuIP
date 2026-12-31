#!/usr/bin/env python3
"""Check every page: local files exist, no external requests, no dead fragments."""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "vendor"}
FETCHING_LINK_RELS = {
    "stylesheet", "icon", "shortcut icon", "apple-touch-icon",
    "preload", "modulepreload", "manifest",
}
FETCHING_TAGS = {"script", "img", "iframe", "source", "video", "audio", "embed", "track"}
TAG_RE = re.compile(r"<\s*([a-zA-Z][a-zA-Z0-9-]*)([^>]*)>")
ATTR_RE = re.compile(r'([a-zA-Z-]+)="([^"]*)"')
EXTERNAL_PREFIXES = ("http://", "https://", "//", "mailto:", "tel:", "data:", "javascript:")


def pages():
    for path in sorted(ROOT.rglob("*.html")):
        if SKIP_DIRS & set(path.relative_to(ROOT).parts):
            continue
        yield path


def ids_in(path):
    return set(re.findall(r'\bid="([^"]+)"', path.read_text(encoding="utf-8")))


def fetched_refs(html):
    """Resources the browser will request, so a missing one breaks the page."""
    refs = []
    for tag, attrs_blob in TAG_RE.findall(html):
        tag = tag.lower()
        attrs = {k.lower(): v for k, v in ATTR_RE.findall(attrs_blob)}
        if tag == "link":
            rel = attrs.get("rel", "").strip().lower()
            if rel in FETCHING_LINK_RELS and attrs.get("href"):
                refs.append(attrs["href"])
        elif tag in FETCHING_TAGS and attrs.get("src"):
            refs.append(attrs["src"])
    return refs


def anchor_refs(html):
    """Any href/src, so a dead in-page or cross-page fragment is caught."""
    refs = []
    for _tag, attrs_blob in TAG_RE.findall(html):
        attrs = {k.lower(): v for k, v in ATTR_RE.findall(attrs_blob)}
        for key in ("href", "src"):
            if attrs.get(key):
                refs.append(attrs[key])
    return refs


def main():
    problems = []
    page_list = list(pages())
    if not page_list:
        print("no HTML pages found")
        return 1

    ref_count = frag_count = 0

    for page in page_list:
        rel_page = page.relative_to(ROOT)
        html = page.read_text(encoding="utf-8")
        own_ids = ids_in(page)

        for ref in fetched_refs(html):
            ref_count += 1
            if ref.startswith(EXTERNAL_PREFIXES):
                problems.append(f"{rel_page}: page must not fetch external resources: {ref}")
            elif not (page.parent / ref.split("#")[0].split("?")[0]).exists():
                problems.append(f"{rel_page}: missing referenced file: {ref}")

        for ref in anchor_refs(html):
            if "#" not in ref:
                continue
            target, _, fragment = ref.partition("#")
            if not fragment:
                continue
            frag_count += 1
            if not target:
                if fragment not in own_ids:
                    problems.append(f"{rel_page}: dead fragment: {ref}")
                continue
            target_path = (page.parent / target.split("?")[0]).resolve()
            if not target_path.is_file():
                continue
            if fragment not in ids_in(target_path):
                problems.append(f"{rel_page}: dead fragment into {target}: {ref}")

    if problems:
        print("\n".join(f"  {p}" for p in problems))
        print(f"\n{len(problems)} problem(s)")
        return 1

    print(f"{len(page_list)} page(s), {ref_count} referenced file(s), {frag_count} fragment(s): all resolve")
    return 0


if __name__ == "__main__":
    sys.exit(main())
