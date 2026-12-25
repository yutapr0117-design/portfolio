"""Check the QX17 two-clause evidence against the draft and the independent trial.

Run from any directory. Optional arguments select individual Markdown files.
This checks textual evidence and counter-edits only. It cannot decide legal effect.
"""
from pathlib import Path
import json
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def clauses(path):
    result = {}
    current = None
    for line in path.read_text(encoding="utf-8").splitlines():
        header = re.match(r"^  (\d+\.\d+) +", line)
        if header:
            current = header[1]
            if current in result:
                raise ValueError(f"{path}: duplicate section {current}")
            result[current] = []
        elif re.match(r"^(?:\d+\. |END OF TERMS|\x60\x60\x60)", line):
            current = None
        if current:
            result[current].extend(line.split())
    return {key: " ".join(value) for key, value in result.items()}


def verify(case, sources):
    first, second = case["sections"]
    if first == second:
        raise ValueError("need two different sections")
    for name, source in sources.items():
        phrase, partner = case[name]
        before = source[first]
        other = source[second]
        if not phrase or not partner or before.count(phrase) != 1 or other.count(partner) != 1:
            raise ValueError(f"{name}: check §§{first}, {second} and re-read the example")
        # An edit to either limb must invalidate the pair even if the other survives.
        after = before.replace(phrase, case["counter"], 1)
        if phrase in after or partner in other.replace(partner, "", 1):
            raise ValueError(f"{name}: ineffective negative control")


def main(args):
    paths = [Path(arg) for arg in args] or sorted((HERE / "paired-checks").glob("QX17-*.md"))
    if not paths:
        raise SystemExit("no QX17 cases")
    sources = {"draft": clauses(ROOT / "LICENSES/ACD-1.7-DRAFT.txt"),
               "trial": clauses(HERE / "TRIAL-1.7-FULL-TEXT.md")}
    seen = set()
    for path in paths:
        try:
            blocks = re.findall(r"^\x60{3}json\n(.+?)\n\x60{3}$",
                                path.read_text(encoding="utf-8"), re.M | re.S)
            (block,) = blocks
            row = json.loads(block)
            if row["id"] != path.stem or row["id"] in seen:
                raise ValueError("duplicate or mismatched id")
            verify(row, sources)
            seen.add(row["id"])
        except (KeyError, TypeError, ValueError) as err:
            raise SystemExit(f"{path}: {err}") from err
    print(f"{len(seen)} cases checked against draft and trial (wording only)")


if __name__ == "__main__":
    if "-h" in sys.argv or "--help" in sys.argv:
        print(__doc__)
        sys.exit(0)
    main(sys.argv[1:])
