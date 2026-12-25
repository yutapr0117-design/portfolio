"""Measure the 12 QX17 replacements and show which earlier evidence needs rereading.

Run on an assembled set with QX17-001..112. No file is written or imported from
a Markdown example. A changed phrase is not proof of changed legal effect.
"""
from itertools import product
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def inputs(folder, number):
    path = HERE / folder / f"QX17-{number:03}.md"
    if not path.is_file():
        raise SystemExit(f"Not assembled. Missing {path.name}")
    return path.read_text(encoding="utf-8")


def replacements():
    seen = set()
    for n in range(101, 113):
        page = inputs("paired-edits", n)
        key = re.search(r"作業草案の §(\d+\.\d+) で", page)[1]
        quotes = re.findall(r"^> (.+)$", page, re.M)
        if len(quotes) == 3:
            quotes.insert(1, quotes[0])
        draft, trial, first, second = quotes
        if key in seen:
            raise ValueError(f"edits no longer independent in section {key}")
        seen.add(key)
        yield key, {"draft": draft, "trial": trial}, (first, second)


def main():
    try:
        from check_qx17 import clauses
    except ModuleNotFoundError as exc:
        if exc.name != "check_qx17":
            raise
        sys.exit("Not assembled. Collect check_qx17.py from QX17-001 first.")
    cases = []
    for n in range(1, 101):
        page = inputs("paired-checks", n)
        (data,) = re.findall(r"^\x60{3}json\n(.*?)\n\x60{3}$", page, re.S | re.M)
        row = json.loads(data)
        if row["id"] != f"QX17-{n:03}":
            raise ValueError(f"case number mismatch at {n}")
        cases.append(row)
    edits = list(replacements())
    for name, path in [("draft", ROOT / "LICENSES/ACD-1.7-DRAFT.txt"),
                       ("trial", HERE / "TRIAL-1.7-FULL-TEXT.md")]:
        base = clauses(path)
        watch = {}
        for row in cases:
            for key, phrase in zip(row["sections"], row[name], strict=True):
                if base[key].count(phrase) != 1:
                    raise SystemExit(f"{name}: stale evidence {row['id']} §{key}")
                watch.setdefault(key, []).append((phrase, row["id"]))
        choices = []
        for key, before, options in edits:
            if base[key].count(before[name]) != 1:
                raise SystemExit(f"{name}: stale edit §{key}")
            pair = []
            for after in options:
                changed = base[key].replace(before[name], after, 1)
                delta = len(changed.split()) - len(base[key].split())
                lost = {i for text, i in watch.get(key, []) if changed.count(text) != 1}
                pair.append((delta, lost))
            choices.append(pair)
        # Each edit affects a separate section, so deltas add. Case IDs form a union.
        outcomes = {}
        for selection in product(*choices):
            delta = sum(d for d, _ in selection)
            reread = frozenset().union(*(lost for _, lost in selection))
            outcomes.setdefault(reread, []).append(delta)
        for key, values in sorted(outcomes.items(), key=lambda x: sorted(x[0])):
            print(name, len(values), min(values), max(values), " ".join(sorted(key)))


if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        sys.exit(0)
    main()
