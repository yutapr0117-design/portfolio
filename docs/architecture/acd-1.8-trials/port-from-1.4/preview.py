"""Preview selected dossier edits for the 1.8 trial, without changing any files.

Run python3 docs/architecture/acd-1.8-trials/port-from-1.4/preview.py
from the repository root. Add --inventory for exact-anchor counts on the
original 1.4 to 1.7 table or --diff for the combined proposed fragments.
Optional positional arguments select individual JSON files. These fragments
do not switch the target, rewrite neighbouring prose or certify legal effect.
A missing trial after promotion calls for a fresh review, not a path fallback.

Prepared by OpenAI Codex (ChatGPT). AI-generated.
"""
import argparse
import difflib
import hashlib
import json
import lzma
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLE = HERE.parents[1] / "acd-1.7-trials/swap-to-1.7/swap.json.xz"
TRIAL = HERE.parent / "ACD-1.8-DRAFT.txt"
DOCS = HERE.parents[3] / "LICENSES"


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def read_table():
    with lzma.open(TABLE, "rt", encoding="utf-8") as src:
        table = json.load(src)
    if (table["from"], table["to"]) != ("1.4", "1.7"):
        raise ValueError("unexpected predecessor versions")
    docs = {}
    for row in table["entries"]:
        name = row["file"]
        if not name.endswith(".md") or Path(name).name != name or not row["old_text"]:
            raise ValueError(f"invalid source for {name}")
        if name not in docs:
            docs[name] = (DOCS / name).read_text(encoding="utf-8")
    return table["entries"], docs


def inventory(rows, docs):
    totals = Counter()
    for row in rows:
        count = docs[row["file"]].count(row["old_text"])
        totals[min(2, count)] += 1
    print(f"1.4 to 1.7 anchors only | documents {len(docs)} | entries {len(rows)}"
          f" | unique {totals[1]} | missing {totals[0]} | multiple {totals[2]}")


def clause_hashes(text):
    _, sep, body = text.partition("-" * 80 + "\n")
    if not sep or "Version 1.8" not in body:
        raise ValueError("unexpected trial")
    matches = re.finditer(r"^  (\d+\.\d+) +(.+?)(?=^  \d+\.\d+ |^\d+\. [A-Z]|\Z)",
                          body, re.MULTILINE | re.DOTALL)
    found = {}
    for match in matches:
        key = match[1]
        if key in found:
            raise ValueError(f"duplicate clause {key}")
        found[key] = digest(" ".join(match[2].split()))
    return found


def proposals(paths, rows, docs, hashes):
    used = set()
    edits = defaultdict(list)
    for path in paths:
        item = json.loads(path.read_text(encoding="utf-8"))
        index = item["predecessor_index"]
        if type(index) is not int or not 0 <= index < len(rows) or index in used:
            raise ValueError(f"{path.name} bad or repeated row {index}")
        used.add(index)
        row = rows[index]
        name = row["file"]
        if name != item["file"] or digest(row["old_text"]) != item["predecessor_sha256"]:
            raise ValueError(f"{path.name} predecessor changed")
        if not item["clauses"]:
            raise ValueError(f"{path.name} missing evidence")
        for key, expected in item["clauses"].items():
            if key not in hashes or hashes[key] != expected:
                raise ValueError(f"{path.name} recheck trial clause {key}")
        old, new = item["before"], item["after"]
        if not old.strip() or not new.strip() or old == new:
            raise ValueError(f"{path.name} empty or unchanged fragment")
        start = docs[name].find(old)
        if start < 0 or docs[name].find(old, start + 1) != -1:
            raise ValueError(f"{path.name} missing or ambiguous current anchor")
        end = start + len(old)
        left = docs[name].rfind("\n", 0, start) + 1
        right = docs[name].find("\n", end)
        context = docs[name][left:right if right != -1 else None]
        if digest(context) != item["context_sha256"]:
            raise ValueError(f"{path.name} surrounding line changed")
        edits[name].append((start, end, new, path.name))
    result = {}
    for name, spans in edits.items():
        last = 0
        parts = []
        for start, end, new, label in sorted(spans):
            if start < last:
                raise ValueError(f"{label} overlaps another edit in {name}")
            parts.extend([docs[name][last:start], new])
            last = end
        result[name] = "".join(parts) + docs[name][last:]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inventory", action="store_true")
    parser.add_argument("--diff", action="store_true")
    parser.add_argument("files", type=Path, nargs="*")
    args = parser.parse_args()
    rows, docs = read_table()
    if args.inventory:
        inventory(rows, docs)
    files = args.files or sorted(HERE.glob("*.json"))
    if not files:
        if not args.inventory:
            inventory(rows, docs)
        print("No trial edits selected.")
        return
    hashes = clause_hashes(TRIAL.read_text(encoding="utf-8"))
    result = proposals(files, rows, docs, hashes)
    if args.diff:
        for name in sorted(result):
            sys.stdout.writelines(difflib.unified_diff(
                docs[name].splitlines(True), result[name].splitlines(True),
                f"LICENSES/{name}", f"trial-preview/{name}", n=1))
    print(f"Validated {len(files)} fragments in {len(result)} documents. No writes.",
          file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except (OSError, lzma.LZMAError, KeyError, TypeError, ValueError) as exc:
        sys.exit(f"Review required — {exc}")
