#!/usr/bin/env python3
"""Write the chapter list of the About page from the table of contents.

myst.yml is the one list of chapters and pages. This script reads its toc and the title of
each page, and writes notes/_parts/chapters.md, which notes/index.md includes. Run from the
book folder after adding, renaming or moving a page:

  python3 scripts/make_chapters.py            write the file
  python3 scripts/make_chapters.py --check    write nothing; stop if the file is out of date,
                                              a listed page is missing, or a page of a chapter
                                              folder is not in the toc

MyST resolves a link in an included file from the page that includes it, so the links are
written relative to notes/index.md, not to notes/_parts/.
"""
import re
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
OUT = BOOK / "notes" / "_parts" / "chapters.md"


def page_title(page):
    """The `title` of a page's front matter, without quotes."""
    text = (BOOK / page).read_text(encoding="utf-8")
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    m = re.search(r"^title:\s*(.+?)\s*$", front.group(1), re.M) if front else None
    if not m:
        raise SystemExit(f"{page}: no title in the front matter")
    return m.group(1).strip().strip('"').strip("'")


def toc_chapters():
    """[(number, title, [page files])] for every 'Chapter N: ...' entry of the toc, in order."""
    chapters, current, indent = [], None, None
    for line in (BOOK / "myst.yml").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        depth = len(line) - len(line.lstrip())
        m = re.match(r'\s*- title:\s*"?(Chapter (\d+): [^"\n]+)"?\s*$', line)
        if m:
            current, indent = (int(m.group(2)), m.group(1).strip(), []), depth
            chapters.append(current)
            continue
        if current is not None and depth <= indent:
            current = None
        m = re.match(r"\s*- file:\s*(\S+)", line)
        if current is not None and m:
            current[2].append(m.group(1))
    return chapters


def problems(chapters):
    errors, listed = [], set()
    for n, title, pages in chapters:
        for page in pages:
            listed.add(page)
            if not (BOOK / page).exists():
                errors.append(f"myst.yml: {page} does not exist")
            elif not page.startswith(f"notes/chapter-{n}/"):
                errors.append(f"myst.yml: {page} is listed under {title} but is not in notes/chapter-{n}/")
    for page in sorted(BOOK.glob("notes/chapter-*/*.md")) + sorted(BOOK.glob("notes/chapter-*/*.ipynb")):
        rel = page.relative_to(BOOK).as_posix()
        if rel not in listed:
            errors.append(f"{rel} is not in the toc of myst.yml")
    return errors


def text(chapters):
    lines = []
    for n, title, pages in chapters:
        lines += [f"**{title}**", ""]
        lines += [f"- [{page_title(p)}]({p.removeprefix('notes/')})" for p in pages if (BOOK / p).exists()]
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


if __name__ == "__main__":
    chapters = toc_chapters()
    errors = problems(chapters)
    wanted = text(chapters)
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != wanted:
            errors.append("notes/_parts/chapters.md is out of date: run scripts/make_chapters.py")
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(wanted, encoding="utf-8")
    for e in errors:
        print("ERROR:", e)
    print(f"chapters: {len(chapters)} with {sum(len(c[2]) for c in chapters)} pages, "
          f"{'ok' if not errors else str(len(errors)) + ' problems'}")
    sys.exit(1 if errors else 0)
