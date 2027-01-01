"""Read-only review of 1.7 swap rows against the 1.8 trial. Python 3.10+.

Run python3 docs/architecture/acd-1.8-trials/swap-review/audit.py
Add --scan to list former verbatim quotes absent from the trial, or
--preview to see each proposed replacement in its current source line(s).
No edits, no version switch and no verdict on legal equivalence. The scan
only recognises straight double quotes and ignores short fragments.
"""
import argparse
import hashlib
import json
import lzma
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BOOKS = ROOT / "LICENSES"
TABLE = HERE.parents[1] / "acd-1.7-trials" / "swap-to-1.7" / "swap.json.xz"


def flat(text):
    return " ".join(text.split())


def clauses(path):
    raw = path.read_text(encoding="utf-8")
    body = raw.split("\n" + "-" * 80 + "\n", 1)[1].split("\nEND OF TERMS")[0]
    parts = re.split(r"^  (\d+\.\d+) +", body, flags=re.M)
    out = {}
    for key, value in zip(parts[1::2], parts[2::2]):
        if key in out:
            raise ValueError(f"{path}: repeated section {key}")
        out[key] = flat(re.split(r"^\d+\. [A-Z]", value, flags=re.M)[0])
    if not {"1.1", "10.7"} <= out.keys():
        raise ValueError(f"{path}: unexpected clause layout")
    return out


def fingerprint(row):
    fields = [row[k] for k in ("file", "old_text", "new_text")]
    return hashlib.sha256("\0".join(fields).encode()).hexdigest()


def lost_quotes(rows, before, after):
    old, new = " ".join(before.values()), " ".join(after.values())
    for i, row in enumerate(rows):
        proposal = flat(re.sub(r"\n[ \t]*> ?", " ", row["new_text"]))
        for quote in re.findall(r'"([^"]{24,})"', proposal):
            if quote in old and quote not in new:
                yield i, row["file"], quote


def one(pattern, text):
    hits = re.findall(pattern, text, flags=re.M)
    if len(hits) != 1:
        raise ValueError(f"expected one {pattern}, found {len(hits)}")
    return hits[0]


def review(path, rows, trial, books, seen):
    note = path.read_text(encoding="utf-8")
    key = one(r"^Row SHA-256 +«([a-f0-9]{64})»$", note)
    if key in seen:
        raise ValueError("two decisions on the same row")
    seen.add(key)
    if key not in rows:
        raise ValueError("source or proposed 1.7 wording changed")
    row = rows[key]
    if one(r"^Dossier +«([^»]+)»$", note) != row["file"]:
        raise ValueError("wrong dossier")
    old = row["old_text"]
    doc = books[row["file"]]
    start = doc.find(old)
    if not old or start < 0 or doc.find(old, start + 1) >= 0:
        raise ValueError("original wording missing or ambiguous in current dossier")
    evidence = re.findall(r"^- §(\d+\.\d+) «([^»\n]+)»$", note, flags=re.M)
    if not evidence or len(evidence) != note.count("\n- §"):
        raise ValueError("missing or malformed trial evidence")
    for section, quote in evidence:
        if not quote.strip() or flat(quote) not in trial.get(section, ""):
            raise ValueError(f"recheck §{section} against the trial")
    wording = one(r"^~~~markdown\n([\s\S]*?)\n~~~$", note)
    if not wording.strip() or wording in (old, row["new_text"]):
        raise ValueError("no distinct proposal")
    line = doc.count("\n", 0, start) + 1
    end = start + len(old)
    left = doc.rfind("\n", 0, start) + 1
    right = (doc + "\n").index("\n", end)
    return f"{row['file']}:{line}", doc[left:start] + wording + doc[end:right]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", action="store_true")
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    with lzma.open(TABLE, "rt", encoding="utf-8") as stream:
        table = json.load(stream)
    if (table["from"], table["to"]) != ("1.4", "1.7"):
        raise ValueError("unexpected swap versions")
    entries = table["entries"]
    trial = clauses(HERE.parent / "ACD-1.8-DRAFT.txt")
    if args.scan:
        before = clauses(BOOKS / "ACD-1.7-DRAFT.txt")
        for i, name, quote in lost_quotes(entries, before, trial):
            print(f"Review entries[{i}] {name} | {quote}")
    rows = {}
    ambiguous = set()
    for row in entries:
        key = fingerprint(row)
        if key in rows:
            ambiguous.add(key)
        rows[key] = row
    for key in ambiguous:
        del rows[key]
    errors = checked = 0
    books, seen = {}, set()
    for path in sorted(HERE.glob("row-*.md")):
        try:
            name = one(r"^Dossier +«([^»]+)»$", path.read_text(encoding="utf-8"))
            if not re.fullmatch(r"[A-Za-z0-9._-]+\.md", name):
                raise ValueError("invalid dossier name")
            if name not in books:
                books[name] = (BOOKS / name).read_text(encoding="utf-8")
            location, preview = review(path, rows, trial, books, seen)
            checked += 1
            print(f"{path.name} -> {location}")
            if args.preview:
                print(preview)
        except (ValueError, KeyError, OSError) as exc:
            errors += 1
            print(f"{path.name}: {exc}", file=sys.stderr)
    print(f"{checked} proposals matched, {errors} require review. No files written.")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
