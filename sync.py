#!/usr/bin/env python3
"""Copy the shared parts of index.html (head, intro + tabs, footer) into the other pages.

Each page's own content is written directly in that page and is never touched.
After changing anything between <!-- shared:... --> markers in index.html, run:

    python3 sync.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = ["research.html", "projects.html", "experience.html", "skills.html"]
BLOCK = re.compile(r"(<!-- shared:(\w+) -->)(.*?)(<!-- /shared:\2 -->)", re.S)


def mark_current_tab(header, page):
    header = header.replace(' aria-current="page"', "")
    tab = f'class="tab" href="{page}"'
    if tab not in header:
        sys.exit(f"index.html has no tab linking to {page}")
    return header.replace(tab, f'{tab} aria-current="page"')


def main():
    shared = {m.group(2): m.group(3) for m in BLOCK.finditer((ROOT / "index.html").read_text(encoding="utf-8"))}
    for page in PAGES:
        path = ROOT / page
        text = path.read_text(encoding="utf-8")
        found = set()

        def swap(m):
            name = m.group(2)
            found.add(name)
            body = shared.get(name, m.group(3))
            if name == "header":
                body = mark_current_tab(body, page)
            return m.group(1) + body + m.group(4)

        updated = BLOCK.sub(swap, text)
        missing = set(shared) - found
        if missing:
            print(f"warning: {page} has no marker for: {', '.join(sorted(missing))}", file=sys.stderr)
        if updated != text:
            path.write_text(updated, encoding="utf-8")
            print(f"updated {page}")
        else:
            print(f"{page} already up to date")


if __name__ == "__main__":
    main()
