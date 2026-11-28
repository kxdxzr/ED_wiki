"""Check wiki pages, wikilink anchors and table column consistency.

Run from anywhere: python audit/check_wiki.py
"""

import glob
import os
import re

WIKI = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "wiki"))

# Literal examples of LLM-WIKI link syntax in the format description, not real links.
ILLUSTRATIVE_LINKS = {
    ("log", "wikilink"),
    ("log", "双向链接"),
}


def norm(text):
    """Normalize a heading or a link anchor identically before comparison."""
    t = text.strip().lower()
    t = re.sub(r"[^\w\u4e00-\u9fff\- ]", "", t)
    return t.replace(" ", "-")


def main():
    os.chdir(WIKI)
    files = {os.path.basename(p)[:-3] for p in glob.glob("*.md")}

    anchors = {}
    for p in glob.glob("*.md"):
        name = os.path.basename(p)[:-3]
        anchors[name] = {
            norm(line.lstrip("#"))
            for line in open(p, encoding="utf-8")
            if line.startswith("#")
        }

    errs = []
    for p in sorted(glob.glob("*.md")):
        name = os.path.basename(p)[:-3]
        lines = open(p, encoding="utf-8").read().splitlines()

        for i, line in enumerate(lines, 1):
            for m in re.finditer(r"\[\[([^\]]+)\]\]", line):
                t = m.group(1).split("|")[0].strip()
                # [[#anchor]] refers to the current page.
                page = t.split("#")[0].strip() or name
                anchor = t.split("#", 1)[1].strip() if "#" in t else ""
                if (name, t) in ILLUSTRATIVE_LINKS:
                    continue
                if page not in files:
                    errs.append(f"{name}:{i}: page [[{m.group(1)}]]")
                elif anchor and norm(anchor) not in anchors.get(page, set()):
                    errs.append(f"{name}:{i}: anchor [[{m.group(1)}]]")

        i = 0
        while i < len(lines):
            if lines[i].lstrip().startswith("|"):
                block = []
                j = i
                while j < len(lines) and lines[j].lstrip().startswith("|"):
                    block.append((j + 1, lines[j]))
                    j += 1
                if len(block) >= 2 and re.fullmatch(r"[\s|:\-]+", block[1][1].strip()):
                    def cells(s):
                        s = s.strip().strip("|")
                        return len(re.split(r"(?<!\\)\|", s))

                    n = cells(block[0][1])
                    for ln, row in block:
                        c = cells(row)
                        if c != n:
                            errs.append(f"{name}:{ln}: {c} vs {n}: {row[:70]}")
                i = j
            else:
                i += 1

    print("\n".join(errs) if errs else "OK pages + anchors + tables")
    print(len(errs), "errors")
    return 1 if errs else 0


if __name__ == "__main__":
    raise SystemExit(main())
