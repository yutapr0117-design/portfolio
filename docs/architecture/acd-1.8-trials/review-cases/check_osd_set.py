#!/usr/bin/env python3
r"""Audit the ten ACD 1.4 OSD review cases after assembling the review set.

Run this file directly, then run check.py for clause wording. This optional
inventory is for a combined checkout, not for CI on individual case PRs.
It checks the declared scope and evidence version, not OSD compliance.

Run python3 -m doctest check_osd_set.py to exercise missing, duplicated,
misrouted and mixed-version cases without reading the repository.

>>> sample = "# OSD 3｜Example\n**反映先案**　ACD-1.4 の OSD 3 反論表\n- 1.4 §4.1 `words`"
>>> cards = {f"{n:02}-a.md": sample.replace("OSD 3", f"OSD {n}") for n in range(1, 11)}
>>> list(audit(cards))
[]
>>> list(audit({k: v for k, v in cards.items() if k != "10-a.md"}))
['OSD 10 missing']
>>> list(audit(dict(cards, extra=sample)))
['OSD 3 repeated in 03-a.md, extra']
>>> list(audit(dict(cards, **{"03-a.md": sample.replace("OSD 3 反論表", "OSD 2 反論表")})))
['03-a.md target does not match OSD 3 for ACD 1.4']
>>> list(audit(dict(cards, **{"03-a.md": sample.replace("- 1.4", "- 1.8")})))
['03-a.md requires ACD 1.4 evidence only']
"""
from collections import defaultdict
from pathlib import Path
import re
import sys


def audit(cards):
    seen = defaultdict(list)
    for name, text in sorted(cards.items()):
        if not (text.startswith("# OSD") or re.search(r"^\*\*反映先案\*\*.*OSD", text, re.M)):
            continue
        heading = re.match(r"# OSD ([1-9]|10)｜\S", text)
        if not heading:
            yield f"{name} missing or invalid OSD heading"
            continue
        number = int(heading[1])
        seen[number].append(name)
        targets = re.findall(r"^\*\*反映先案\*\*[ \t　]*(.*)$", text, re.M)
        if len(targets) != 1 or not targets[0].startswith(f"ACD-1.4 の OSD {number} 反論表"):
            yield f"{name} target does not match OSD {number} for ACD 1.4"
        rows = [line for line in text.splitlines() if line.startswith("- ")]
        if not rows or any(not line.startswith("- 1.4 §") for line in rows):
            yield f"{name} requires ACD 1.4 evidence only"
    for n in range(1, 11):
        if not seen[n]:
            yield f"OSD {n} missing"
        elif len(seen[n]) > 1:
            yield f"OSD {n} repeated in {', '.join(seen[n])}"


def main():
    try:
        directory = Path(__file__).resolve().parent
        errors = list(audit({p.name: p.read_text(encoding="utf-8")
                             for p in directory.glob("[0-9][0-9]-*.md")}))
    except (OSError, UnicodeError) as error:
        print(error, file=sys.stderr)
        return 2
    if errors:
        print(*errors, sep="\n", file=sys.stderr)
        return 1
    print("ACD 1.4 review inventory covers OSD 1 to 10 once each. Structure only.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
