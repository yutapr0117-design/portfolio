"""Recalculate the four lengths on the 5,198-word trial (motion 9).

OpenAI Codex, agenda 137 comparison only. Reads data, never executes Markdown.
python3 -I -B measure_mx17_revision.py [--trial FILE] [case.md ...]
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CURRENT = "55b9b6011aa5ce38a9f90008d201d3f60a48339943cfbc960a810225bc79c96b"
ARCHIVE = "de9c4d9afb9cdcc79a3ca31e315931dffdc51e5437888471f9d0106fb30aeab0"
OLD = "The Dedicator adopts such a notice as their signature to the fullest extent the law permits."
NEW = "The Dedicator adopts such a notice as the Dedicator's signature, to the fullest extent the law permits."


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def measure(text, edits):
    counts = []
    for mask in (0, 1, 2, 3):
        t = text
        for i, (_, old, new) in enumerate(edits):
            if mask & (1 << i):
                if not old or t.count(old) != 1:
                    raise ValueError("ambiguous or missing source: " + old)
                t = " ".join(t.replace(old, new).split())
        counts.append(len(t.split()))
    return counts


def calculate(trial, files):
    raw = trial.read_text(encoding="utf-8").split("```text\n", 1)[1].split("```", 1)[0]
    current = " ".join(raw.split())
    if digest(current) != CURRENT or current.count(NEW) != 1:
        raise ValueError("expected the 5,198-word trial at bd26ebe1ec85")
    archived = current.replace(NEW, OLD)
    if digest(archived) != ARCHIVE:
        raise ValueError("the difference is not the expected signature edit")
    seen = set()
    records = []
    for f in files:
        if f.stem in seen:
            raise ValueError("duplicate case " + f.stem)
        seen.add(f.stem)
        case = f.read_text(encoding="utf-8")
        rows = re.findall(r"^edits = (.+)$", case, re.M)
        sizes = re.findall(r"^assert sizes == (.+)$", case, re.M)
        if len(rows) != 1 or len(sizes) != 1 or not case.startswith("# " + f.stem + "　"):
            raise ValueError("unexpected case format " + str(f))
        pair = json.loads(rows[0])
        if len(pair) != 2 or pair[0][0] == pair[1][0] or measure(archived, pair) != json.loads(sizes[0]):
            raise ValueError("archived pair mismatch " + f.stem)
        direct = "unchanged"
        if f.stem == "MX17-060":
            if pair[1] != ["10.2", OLD, ""]:
                raise ValueError("unexpected 060B operation")
            pair[1][1] = NEW
            direct = "new-signature-deletion"
        counts = measure(current, pair)
        records.append((f.stem, direct, *counts))
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", type=Path, default=ROOT / "TRIAL-1.7-FULL-TEXT.md")
    parser.add_argument("files", type=Path, nargs="*")
    args = parser.parse_args()
    files = args.files or sorted((ROOT / "paired-cuts").glob("MX17-*.md"))
    if not files:
        parser.error("no cases found")
    try:
        records = calculate(args.trial, files)
    except (IndexError, KeyError, TypeError, ValueError, OSError) as exc:
        parser.error(str(exc))
    print("case\tedit_source\tbase\tA\tB\tAB")
    for record in records:
        print(*record, sep="\t")


if __name__ == "__main__":
    main()
