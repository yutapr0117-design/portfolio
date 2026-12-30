"""Read-only 1.8 review of the 1.4 -> 1.7 migration table. OpenAI Codex (ChatGPT).

Run with Python 3.10+ from any directory. No arguments checks sibling JSON
proposals. --diff previews just those substitutions against today's documents.
--audit lists possible lost quotes in the *earlier* table, even with no
proposals installed. A hit requires reading the context (e.g. historical
quotes can be deliberate). A clean run says nothing about legal equivalence.
Neither the table nor the public documents are rewritten.
"""
import argparse
import difflib
import json
import lzma
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TABLE = HERE.parents[1] / "acd-1.7-trials/swap-to-1.7/swap.json.xz"
LICENSES = ROOT / "LICENSES"


def flat(text):
    return " ".join(text.split())


def clauses(path):
    text = path.read_text(encoding="utf-8")
    _, sep, body = text.partition("-" * 80 + "\n")
    if not sep or "\nEND OF TERMS" not in body:
        raise ValueError(f"{path}: missing terms boundary")
    found = {}
    current = None
    for line in body.splitlines():
        if line == "END OF TERMS":
            break
        if re.match(r"^\d+\. ", line):
            current = None
        match = re.match(r"^  (\d+\.\d+) +(.+)", line)
        if match:
            current, line = match.groups()
            if current in found:
                raise ValueError(f"{path}: duplicate §{current}")
            found[current] = []
        if current:
            found[current].append(line)
    if not found:
        raise ValueError(f"{path}: no clauses")
    return {number: flat(" ".join(lines)) for number, lines in found.items()}


def audit(rows, prior, trial):
    for row in rows:
        text = flat(row["new_text"].replace("*", ""))
        for quote in re.findall(r'["“]([^"”]{10,500})["”]', text):
            for part in re.split(r"…|\.{3}", quote):
                part = part.strip(" ,;.()")
                if len(part) < 7 or any(part in s for s in trial.values()):
                    continue
                sources = [k for k, s in prior.items() if part in s]
                if sources:
                    yield row["file"], row["line"], ",".join(sources), part


def locate(edit, rows, source, trial):
    old = edit["old_text"]
    matches = [r for r in rows if r["file"] == edit["file"] and r["old_text"] == old]
    if len(matches) != 1 or matches[0]["new_text"] != edit["prior_17"]:
        raise ValueError("missing, ambiguous or changed 1.7 mapping")
    if matches[0]["status"] in {"数を測り直す", "替えない"}:
        raise ValueError("reserved for measurement or retention")
    start = source.find(old)
    if not old.strip() or start < 0 or source.find(old, start + 1) >= 0:
        raise ValueError("expected exactly one live source span")
    if not edit["evidence"]:
        raise ValueError("missing evidence")
    for number, quote in edit["evidence"].items():
        if not flat(quote) or flat(quote) not in trial.get(number, ""):
            raise ValueError(f"check §{number} against current draft")
    new = edit["proposal_18"]
    if not new.strip() or new in (old, edit["prior_17"]):
        raise ValueError("empty or unchanged proposal")
    return start, start + len(old), new


def preview(source, spans):
    end = len(source)
    for start, stop, new in sorted(spans, reverse=True):
        if stop > end:
            raise ValueError("overlapping proposals")
        source = source[:start] + new + source[stop:]
        end = start
    return source


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--diff", action="store_true")
    parser.add_argument("--audit", action="store_true")
    args = parser.parse_args()
    with lzma.open(TABLE, "rt", encoding="utf-8") as stream:
        table = json.load(stream)
    if (table["from"], table["to"]) != ("1.4", "1.7"):
        raise ValueError("unexpected migration table")
    rows = table["entries"]
    trial = clauses(HERE.parent / "ACD-1.8-DRAFT.txt")
    if args.audit:
        for hit in audit(rows, clauses(LICENSES / "ACD-1.7-DRAFT.txt"), trial):
            print(*hit, sep="\t")
        return
    sources, groups = {}, {}
    for path in sorted(HERE.glob("*.json")):
        edit = json.loads(path.read_text(encoding="utf-8"))
        name = edit["file"]
        if not re.fullmatch(r"[\w.-]+\.md", name) or name not in {r["file"] for r in rows}:
            raise ValueError(f"{path.name}: unknown document")
        if name not in sources:
            sources[name] = (LICENSES / name).read_text(encoding="utf-8")
        try:
            span = locate(edit, rows, sources[name], trial)
        except (KeyError, ValueError) as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
        groups.setdefault(name, []).append(span)
    for name, spans in groups.items():
        original = sources[name]
        updated = preview(original, spans)
        if args.diff:
            print("".join(difflib.unified_diff(
                original.splitlines(True), updated.splitlines(True),
                "a/LICENSES/" + name, "b/LICENSES/" + name)), end="")
    if not args.diff:
        print(f"{sum(map(len, groups.values()))} proposals in {len(groups)} documents checked")


if __name__ == "__main__":
    main()
