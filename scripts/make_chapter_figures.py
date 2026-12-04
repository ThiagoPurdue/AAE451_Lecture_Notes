#!/usr/bin/env python3
"""Make the figures and the printed values of a chapter.

Runs every page module scripts/chapter_N/pN*_*.py (in name order): its make_all() draws the
figures into notes/chapter-N/figures/, then its values() records the numbers printed on the
page. Last, write_values() writes scripts/chapter_N/values.json, which
scripts/check_values.py compares with the pages. Run from the book folder:

    python3 -B scripts/make_chapter_figures.py 1            every page of Chapter 1
    python3 -B scripts/make_chapter_figures.py 1 p12 p13    only these pages (values.json
                                                            keeps the other pages' entries)
    python3 -B scripts/make_chapter_figures.py              every chapter that has code

Set FIG_PREVIEW=<folder> to also write a PNG of each figure, and look at every one.
FIG_LAYOUT=warn lists the layout problems and saves anyway (draft mode only).
Shared code: scripts/figkit.py and scripts/diagrams.py.
"""
import importlib
import sys
from pathlib import Path

sys.dont_write_bytecode = True
SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS))


def run(n, tags):
    package = f"chapter_{n}"
    O = importlib.import_module(f"{package}.style")
    modules = sorted(p.stem for p in (SCRIPTS / package).glob(f"p{n}*_*.py"))
    if tags:
        unknown = [t for t in tags if not any(m.split("_")[0] == t for m in modules)]
        if unknown:
            raise SystemExit(f"no module for {', '.join(unknown)} in scripts/{package} "
                             f"(found: {', '.join(modules) or 'none'})")
        modules = [m for m in modules if m.split("_")[0] in tags]
    for name in modules:
        print(f"== {name}")
        mod = importlib.import_module(f"{package}.{name}")
        ran = False
        for fn in ("make_all", "values"):
            if hasattr(mod, fn):
                getattr(mod, fn)()
                ran = True
        if not ran:
            print(f"   note: {name} has neither make_all() nor values()")
    O.write_values(only=[m.split("_")[0] for m in modules] if tags else None)

    # figures of the pages that ran which were not written in this run: renamed or dropped
    ran_tags = {m.split("_")[0] for m in modules}
    figdir = O.NOTES / f"chapter-{n}" / "figures"
    stale = sorted(p.name for p in figdir.glob(f"p{n}*-*.svg")
                   if p.stem.split("-")[0] in ran_tags and p.stem not in O.WRITTEN)
    for s in stale:
        print(f"   stale figure, not written in this run: notes/chapter-{n}/figures/{s}")
    print(f"done: chapter {n}, {len(modules)} page modules, {len(O.WRITTEN)} figures")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0].isdigit():
        run(int(args[0]), args[1:])
    else:
        for folder in sorted((SCRIPTS).glob("chapter_*"), key=lambda p: int(p.name.split("_")[1])):
            run(int(folder.name.split("_")[1]), [])
