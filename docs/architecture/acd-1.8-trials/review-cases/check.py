#!/usr/bin/env python3
"""Check quoted clause evidence in the review cases, without deciding meaning.

From the repository root run python3 docs/architecture/acd-1.8-trials/review-cases/check.py
Pass --draft PATH for a candidate in a separate checkout. No network or writes.
An unmatched quotation means re-read the case, not that the new text is wrong.
"""
import argparse
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
HEADER = re.compile(r"^  (\d+\.\d+) +", re.M)
ANCHOR = re.compile(r"^- (1\.[048]) §(\d+\.\d+) +`([^`\n]+)`$")


def clauses(text):
    parts = HEADER.split(text)
    rows = {}
    for number, value in zip(parts[1::2], parts[2::2]):
        if number in rows:
            raise ValueError(f"duplicate clause {number}")
        rows[number] = " ".join(re.split(r"^\d+\. [A-Z]", value, flags=re.M)[0].split())
    if not rows:
        raise ValueError("no numbered clauses")
    return rows


def check(text, books):
    anchors = [line for line in text.splitlines() if line.startswith("- ")]
    if not anchors:
        yield "missing evidence"
    for line in anchors:
        match = ANCHOR.fullmatch(line)
        if not match:
            yield f"invalid evidence row {line}"
            continue
        version, number, words = match.groups()
        if words not in books[version].get(number, ""):
            yield f"recheck {version} §{number} {words!r}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--draft", type=Path, default=HERE.parent / "ACD-1.8-DRAFT.txt")
    paths = {"1.8": parser.parse_args().draft}
    for version in ("1.0", "1.4"):
        paths[version] = ROOT / "LICENSES" / f"ACD-{version}.txt"
    cases = sorted(HERE.glob("[0-9][0-9]-*.md"))
    if not cases:
        parser.error("no numbered cases")
    try:
        books = {}
        for version, path in paths.items():
            data = path.read_text(encoding="utf-8")
            if not re.search(rf"^ +Version {re.escape(version)} *$", data, re.M):
                raise ValueError(f"wrong version in {path}")
            books[version] = clauses(data)
        failures = 0
        for path in cases:
            data = path.read_text(encoding="utf-8")
            errors = list(check(data, books))
            print("RECHECK" if errors else "OK", path.name, data.split("\n", 1)[0])
            for error in errors:
                print(" ", error)
            failures += bool(errors)
        print(f"{len(cases)} cases, {failures} requiring review. Text matches only.")
        return int(bool(failures))
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
