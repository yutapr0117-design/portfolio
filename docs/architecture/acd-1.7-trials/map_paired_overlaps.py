"""Report repeated edits and intersecting source spans in MX17 Markdown.

OpenAI Codex, unadopted experiment for agenda 137. Does not apply edits.
python3 -I -B map_paired_overlaps.py [file.md ...]
"""
import argparse
import hashlib
import itertools
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PIN = "de9c4d9afb9cdcc79a3ca31e315931dffdc51e5437888471f9d0106fb30aeab0"
NEXT_PIN = "55b9b6011aa5ce38a9f90008d201d3f60a48339943cfbc960a810225bc79c96b"
BEFORE = "adopts such a notice as their signature to the fullest extent"
AFTER = "adopts such a notice as the Dedicator's signature, to the fullest extent"


def archived_text(raw):
    """Restore only the single documented change. Verify both full bodies."""
    def digest(t):
        return hashlib.sha256(" ".join(t.split()).encode()).hexdigest()

    if digest(raw) == NEXT_PIN:
        # Preserve the line indentation used to find section boundaries.
        match = re.compile(r"\s+".join(map(re.escape, AFTER.split())))
        raw, count = match.subn(BEFORE, raw)
        if count != 1:
            raise ValueError("expected one motion 9 signature change")
    if digest(raw) != PIN:
        raise ValueError("unknown body: use the trial at 8dd07011f8c8")
    return raw


def spans(source, files):
    raw = source.split("```text\n", 1)[1].split("```", 1)[0]
    raw = archived_text(raw)
    sections = {key: " ".join(para.split()) for key, para in re.findall(
        r"^  (\d+\.\d+) +(.+?)(?=^  \d+\.\d+ +|^\d+\. [A-Z]|^END OF TERMS)", raw, re.M | re.S)}
    if len(sections) != 55:
        raise ValueError("unexpected section layout")
    grouped = defaultdict(list)
    seen = set()
    for f in files:
        if f.stem in seen:
            raise ValueError("duplicate input " + f.stem)
        seen.add(f.stem)
        rows = re.findall(r"^edits = (.+)$", f.read_text(encoding="utf-8"), re.M)
        if len(rows) != 1:
            raise ValueError(f"expected one edits row in {f}")
        pair = json.loads(rows[0])
        if len(pair) != 2 or pair[0][0] == pair[1][0]:
            raise ValueError(f"expected two sections in {f}")
        for side, (number, old, new) in zip("AB", pair):
            clause = sections[number]
            if not old or clause.count(old) != 1:
                raise ValueError(f"{f} {side}: expected one match in {number}")
            start = clause.index(old)
            grouped[(number, start, start + len(old), new)].append(f.stem + side)
    return grouped


def relations(groups):
    # Each key identifies one distinct operation on the unchanged source.
    for x, y in itertools.combinations(sorted(groups), 2):
        if x[0] == y[0] and max(x[1], y[1]) < min(x[2], y[2]):
            yield x, y


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="*")
    args = parser.parse_args()
    files = args.files or sorted((ROOT / "paired-cuts").glob("MX17-*.md"))
    if not files:
        parser.error("no MX17 cases")
    try:
        groups = spans((ROOT / "TRIAL-1.7-FULL-TEXT.md").read_text(encoding="utf-8"), files)
    except (ValueError, TypeError, KeyError, IndexError, OSError) as exc:
        parser.error(str(exc))
    duplicate = 0
    print("kind\tsection\tleft\tright")
    for op, labels in sorted(groups.items()):
        if len(labels) > 1:
            duplicate += 1
            print("same", op[0], ",".join(sorted(labels)), "-", sep="\t")
    conflicts = list(relations(groups))
    for a, b in conflicts:
        print("overlap", a[0], ",".join(sorted(groups[a])), ",".join(sorted(groups[b])), sep="\t")
    print(f"# trial=8dd07011f8c8 files={len(files)} edits={len(groups)} repeated={duplicate} overlaps={len(conflicts)}")


if __name__ == "__main__":
    main()
