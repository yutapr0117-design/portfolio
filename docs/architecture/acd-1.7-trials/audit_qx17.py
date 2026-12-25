"""Optional audit after collecting the QX17 cases, including the five follow-ups.

Run next to check_qx17.py. Use the two original 1.7 snapshots. This tests the
evidence parser and case inventory. It never infers the effect of legal language.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def cases():
    inputs = HERE / "paired-checks"
    ids = [*range(1, 101), *range(113, 118)]
    missing = [n for n in ids if not (inputs / f"QX17-{n:03}.md").is_file()]
    if missing:
        raise SystemExit(f"Not assembled. Missing QX17 cases: {missing}")
    for number in ids:
        path = inputs / f"QX17-{number:03}.md"
        (block,) = re.findall(r"^\x60{3}json\n(.*?)\n\x60{3}$",
                              path.read_text(encoding="utf-8"), re.S | re.M)
        row = json.loads(block)
        if row["id"] != path.stem:
            raise ValueError(f"mismatched case ID in {path.name}")
        yield row


def challenge(row, source, label):
    """Change only one section of one source, keeping the other evidence intact."""
    from check_qx17 import verify
    rejected = 0
    verify(row, source)
    for name, sections in source.items():
        for index, key in enumerate(row["sections"]):
            needle = row[name][index]
            variants = (row["counter"] if index == 0 else "", f"{needle} {needle}")
            for replacement in variants:
                edited = dict(sections)
                edited[key] = sections[key].replace(needle, replacement, 1)
                try:
                    verify(row, {**source, name: edited})
                except ValueError as exc:
                    if not str(exc).startswith(f"{name}: check §§"):
                        raise
                    rejected += 1
                else:
                    raise ValueError(f"{label}: survived {name} §{key} {replacement!r}")
    return rejected


def main():
    try:
        from check_qx17 import clauses
    except ModuleNotFoundError as exc:
        if exc.name != "check_qx17":
            raise
        sys.exit("Not assembled. Collect check_qx17.py from QX17-001 first.")
    source = {"draft": clauses(ROOT / "LICENSES/ACD-1.7-DRAFT.txt"),
              "trial": clauses(HERE / "TRIAL-1.7-FULL-TEXT.md")}
    covered = set()
    primary = set()
    rejected = 0
    for row in cases():
        pair = (row["sections"][0], row["draft"][0])
        if pair in primary:
            raise SystemExit(f"repeated primary evidence at {row['id']}")
        primary.add(pair)
        covered.update(row["sections"])
        rejected += challenge(row, source, row["id"])
    for name, sections in source.items():
        if set(sections) != covered:
            raise SystemExit(f"{name}: inspect unmatched sections {sorted(set(sections) ^ covered)}")
    print(f"{len(primary)} cases, {len(covered)} sections, {rejected} mutations rejected")


if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        sys.exit(0)
    main()
