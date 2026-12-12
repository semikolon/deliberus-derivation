#!/usr/bin/env python3
"""Copy Deliberus's public theory docs into deliberus/ and list its open rulings.

Run on the Deliberus side, from this repo's root:

    python3 scripts/sync_deliberus.py              # uses $DELIBERUS_REPO, else ~/Projects/deliberus

Every file copied here is already served publicly at https://deliberus.com/docs/. The site draws its
pages in the browser, so a plain web fetch (what most AI assistants use) sees an empty page; this
folder holds the same text as plain markdown. Links between copied docs stay relative; links to
docs not copied point at the site; links outside the docs folder keep their text only.
"""
from __future__ import annotations

import datetime as dt
import os
import posixpath
import re
import sys
from pathlib import Path

DOCS = [
    # The core theory, in the order a newcomer reads it.
    "vision.md",
    "the-missing-layer.md",
    "convergence.md",
    "depth.md",
    "analysis-and-attunement.md",
    "worldview-lenses.md",
    "bridging.md",
    "civilizational-vision.md",
    "frontier.md",
    "open-problems.md",
    "extraction-pipeline.md",
    "academic-foundations.md",
    # Why now, what it costs to understand another mind, and who could carry it.
    "research/fractal-priors-for-success.md",
    "research/carriers.md",
    "research/lowering-the-cost.md",
    # Where Deliberus meets logic and checking: the closest ground to Derivation.
    "research/writing-out-the-unwritten.md",
    "research/the-chain-inside-a-link.md",
    "research/one-inference-per-link.md",
    "research/tools-for-checking-inferences.md",
    "research/one-derivation-many-readings.md",
]
LEDGER = "research/session26-open-rulings.md"
SITE = "https://deliberus.com/docs/"
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")


def rewrite_links(text: str, rel: str, copied: set[str]) -> str:
    here = posixpath.dirname(rel)

    def fix(m: re.Match) -> str:
        label, target = m.group(1), m.group(2)
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            return m.group(0)
        path, _, anchor = target.partition("#")
        resolved = posixpath.normpath(posixpath.join(here, path)) if path else rel
        if resolved.startswith("..") or not path.endswith(".md"):
            return label  # outside the public docs: keep the words, drop the link
        if resolved in copied:
            new = posixpath.relpath(resolved, here or ".")
        else:
            new = SITE + resolved[:-3]
        return f"[{label}]({new}{'#' + anchor if anchor else ''})"

    return LINK.sub(fix, text)


def open_rulings(ledger: str) -> str:
    out, section, n = [], None, 0
    for line in ledger.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        m = re.match(r"^\| ([A-Z]{1,2}[0-9]+[a-z]?) \| (.*) \| (OPEN[^|]*)\|\s*$", line)
        if not m:
            continue
        rid, claim, _status = m.groups()
        about = re.search(r"\*About: (.*?)\*", claim)
        text = about.group(1) if about else re.sub(r"\s+", " ", claim)[:400]
        text = LINK.sub(lambda mm: mm.group(1), text).strip()
        if section is not None:
            out.append(f"\n## {section}\n")
            section = None
        out.append(f"- **{rid}** {text}")
        n += 1
    head = (
        "# Deliberus: positions waiting for a ruling\n\n"
        f"Generated from the ruling ledger ({SITE}{LEDGER[:-3]}) by `scripts/sync_deliberus.py`. "
        f"{n} rows are open: positions a working session asserted that Fredrik has not yet ruled on. "
        "Each line is the row's own plain summary; the full row, its reasons and its evidence are on the site. "
        "Read `open-problems.md` first: that is the curated list of what is unsolved.\n"
    )
    return head + "\n".join(out) + "\n"


def main() -> int:
    src = Path(os.environ.get("DELIBERUS_REPO", Path.home() / "Projects" / "deliberus")) / "docs"
    dest = Path(__file__).resolve().parent.parent / "deliberus"
    if not src.is_dir():
        print(f"no Deliberus docs at {src}; set DELIBERUS_REPO", file=sys.stderr)
        return 1
    today = dt.date.today().isoformat()
    copied = set(DOCS)
    for rel in DOCS:
        text = (src / rel).read_text(encoding="utf-8")
        body = rewrite_links(text, rel, copied)
        note = f"<!-- Copied {today} from {SITE}{rel[:-3]} by scripts/sync_deliberus.py. The site is the source. -->\n\n"
        out = dest / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(note + body, encoding="utf-8")
    (dest / "open-rulings.md").write_text(open_rulings((src / LEDGER).read_text(encoding="utf-8")), encoding="utf-8")
    print(f"copied {len(DOCS)} docs and the open rulings into {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
