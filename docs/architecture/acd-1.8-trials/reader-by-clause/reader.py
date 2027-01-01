"""Build a non-normative ACD trial reading table. Python 3.10+, no network.

Run python3 reader.py from this directory (or give its path from the root).
Use --complete for a coverage check or --diff for adjacent version word edits.
Use --root DIR to compare a separate checkout of the three reference texts.
The default accepts a subset of independently reviewed entries. No files written.
"""
import argparse
import difflib
import hashlib
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
FILES = ("LICENSES/ACD-1.6.txt", "LICENSES/ACD-1.7-DRAFT.txt",
         "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt")
VERSIONS = ("1.6", "1.7", "1.8")
HEADER = re.compile(r"<!-- tri-ref ([\d.,]+) / ([\d.,]+) / ([a-f0-9]{64}) -->")
CLAUSE = re.compile(r"^  (\d+\.\d+)\s+")
EXPECTED = {f"{s}.{i}" for s, n in enumerate((13, 7, 2, 4, 6, 5, 6, 2, 3, 7), 1)
            for i in range(1, n + 1)}


def read_text(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines.count("-" * 80) != 1 or lines.count("END OF TERMS") != 1:
        raise ValueError(f"{path} has unexpected boundaries")
    start, end = lines.index("-" * 80), lines.index("END OF TERMS")
    result = {}
    key = None
    for line in lines[start + 1:end]:
        if re.match(r"^\d+\. ", line):
            key = None
        match = CLAUSE.match(line)
        if match:
            key = match[1]
            if key in result:
                raise ValueError(f"{path} repeats {key}")
            result[key] = []
        if key and line.strip():
            result[key].extend(line.split())
    if set(result) != EXPECTED:
        raise ValueError(f"{path} clause inventory changed: {sorted(set(result) ^ EXPECTED)}")
    return {k: " ".join(v) for k, v in result.items()}


def fingerprint(books, keys):
    data = "\n".join(book[k] for book in books for k in keys)
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def changes(before, after):
    left, right = before.split(), after.split()
    matcher = difflib.SequenceMatcher(None, left, right, autojunk=False)
    for op, a, b, c, d in matcher.get_opcodes():
        if op != "equal":
            yield f"{' '.join(left[a:b]) or '∅'} → {' '.join(right[c:d]) or '∅'}"


def assemble(folder, books, complete, diff):
    entries, owners = [], {}
    for path in sorted(folder.glob("*.md")):
        if path.name == "README.md":
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        m = HEADER.fullmatch(lines[0]) if lines else None
        if not m:
            raise ValueError(f"{path.name} missing evidence header")
        primary, refs = (part.split(",") for part in m.groups()[:2])
        keys = primary + refs
        if len(set(keys)) != len(keys) or set(keys) - EXPECTED:
            raise ValueError(f"{path.name} unknown or repeated reference")
        for k in primary:
            if k in owners:
                raise ValueError(f"{k} assigned to both {owners[k]} and {path.name}")
            owners[k] = path.name
        if fingerprint(books, keys) != m.group(3):
            raise ValueError(f"{path.name} needs a fresh reading of {', '.join(keys)}")
        if len(lines) < 4 or not lines[1].startswith("# "):
            raise ValueError(f"{path.name} missing question")
        answers = [s[9:] for s in lines if s.startswith("**Read** ")]
        if len(answers) != 1 or not answers[0].strip():
            raise ValueError(f"{path.name} needs one reading")
        question = lines[1][2:].replace("|", "&#124;")
        answer = answers[0].replace("|", "&#124;")
        entries.append((path, primary, question, answer))
    missing = EXPECTED - set(owners)
    if not entries or (missing and complete):
        raise ValueError(f"missing primary readings: {sorted(missing)}")
    rows = ["# ACD 1.8 trial · reading guide", "",
            f"{len(owners)} of {len(EXPECTED)} clauses in {len(entries)} readings. "
            "Non-operative. AI-generated. No legal or OSI assessment.", "",
            "Δ marks different words or punctuation after whitespace folding. "
            "It says nothing about legal effect. Links are relative to this directory.", "",
            "| Clauses | 1.6 → 1.7 | 1.7 → 1.8 | Question | Reading |",
            "|---|---|---|---|---|"]
    edits = []
    for path, keys, question, answer in entries:
        marks = []
        for j in (0, 1):
            old, new = books[j:j+2]
            changed = [k for k in keys if old[k] != new[k]]
            marks.append("Δ " + ", ".join(changed) if changed else "=")
            if diff:
                for k in changed:
                    edits += ["", f"### §{k} · {VERSIONS[j]} → {VERSIONS[j+1]}", ""]
                    edits += ["    " + item for item in changes(old[k], new[k])]
        rows.append(f"| {', '.join(keys)} | {marks[0]} | {marks[1]} | "
                    f"[{question}]({path.name}) | {answer} |")
    return "\n".join(rows + edits)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parents[3])
    parser.add_argument("--complete", action="store_true")
    parser.add_argument("--diff", action="store_true")
    args = parser.parse_args()
    try:
        books = [read_text(args.root / f) for f in FILES]
        output = assemble(HERE, books, args.complete, args.diff)
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
