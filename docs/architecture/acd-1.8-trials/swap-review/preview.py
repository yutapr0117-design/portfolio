"""Read-only review of proposed 1.8 replacements for specific 1.7 swap rows.

Run python3 docs/architecture/acd-1.8-trials/swap-review/preview.py [file.json ...]
or python3 -m doctest docs/architecture/acd-1.8-trials/swap-review/preview.py.
Without arguments all adjacent JSON records are checked together. With arguments
only those records are checked. An empty selection gives no evidence of coverage.

Each record carries the source fragment, previous replacement, trial replacement,
clause excerpts and a counterexample. Compare by content, never by a moving line
number. Output shows local context from the current dossier, leaving neighbouring
rows untouched. Do not paste a preview into a submission. This checks anchors,
not the surrounding version references, legal meaning or readiness to submit.
OpenAI Codex (ChatGPT), AI-generated.
"""
import json
import lzma
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
TABLE = HERE.parents[1] / "acd-1.7-trials/swap-to-1.7/swap.json.xz"
DRAFT = HERE.parent / "ACD-1.8-DRAFT.txt"


def clauses(text):
    r"""Include the last clause, excluding the file header.

    >>> clauses("  1.1  A\n       B\n\n  1.2  C\nEND OF TERMS")
    {'1.1': 'A B', '1.2': 'C'}
    """
    found = {}
    for match in re.finditer(
        r"(?ms)^  (\d+\.\d+)[ \t]+(.*?)(?=^  \d+\.\d+\s|^\d+\. [A-Z]|^END OF TERMS|\Z)",
        text,
    ):
        key, body = match.groups()
        if key in found:
            raise ValueError(f"duplicate clause {key}")
        found[key] = " ".join(body.split())
    return found


def locate(source, old):
    """Require one unambiguous occurrence, including overlapping matches.

    >>> locate('a cat', 'cat')
    (2, 5)
    >>> locate('aaa', 'aa')
    Traceback (most recent call last):
    ...
    ValueError: absent or ambiguous source
    """
    start = source.find(old)
    if not old.strip() or start < 0 or source.find(old, start + 1) >= 0:
        raise ValueError("absent or ambiguous source")
    return start, start + len(old)


def check(record, rows, draft, source, used):
    """Reject a stale table, evidence in a different clause or a second edit."""
    name, old = record["file"], record["source"]
    prior, trial = record["prior"], record["trial"]
    if not all(isinstance(record[key], str) and record[key].strip()
               for key in ("prior", "trial", "risk", "test")) or trial in (old, prior):
        raise ValueError("missing analysis or ineffective edit")
    hits = [r for r in rows if r["file"] == name and r["old_text"] == old]
    if len(hits) != 1 or hits[0]["new_text"] != prior:
        raise ValueError("1.7 table changed or ambiguous")
    if hits[0]["status"] in ("数を測り直す", "替えない"):
        raise ValueError("reserved for manual review")
    if not isinstance(record["evidence"], dict) or not record["evidence"]:
        raise ValueError("missing evidence")
    for number, excerpt in record["evidence"].items():
        if not excerpt.strip() or " ".join(excerpt.split()) not in draft.get(number, ""):
            raise ValueError(f"recheck clause {number}")
    a, b = locate(source, old)
    for left, right in used.setdefault(name, []):
        if a < right and b > left:
            raise ValueError("overlapping proposals")
    used[name].append((a, b))
    line = source.count("\n", 0, a) + 1
    return f"{name}:{line}\n{source[max(0, a-70):a]}⟦{trial}⟧{source[b:b+70]}"


def main(args):
    paths = [Path(p) for p in args] if args else sorted(HERE.glob("*.json"))
    if not paths:
        print("No records selected.", file=sys.stderr)
        return 2
    with lzma.open(TABLE, "rt", encoding="utf-8") as stream:
        table = json.load(stream)
    if (table["from"], table["to"]) != ("1.4", "1.7"):
        raise ValueError("unexpected table versions")
    draft = clauses(DRAFT.read_text(encoding="utf-8"))
    used, previews = {}, []
    for path in paths:
        row = json.loads(path.read_text(encoding="utf-8"))
        name = row["file"]
        if not re.fullmatch(r"[\w.-]+\.md", name):
            raise ValueError(f"{path}: invalid file name")
        source = (ROOT / "LICENSES" / name).read_text(encoding="utf-8")
        try:
            previews.append(check(row, table["entries"], draft, source, used))
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"{path}: {exc}") from exc
    print("\n\n".join(previews))
    print(f"\n{len(previews)} proposed replacement(s) checked. No files written.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, lzma.LZMAError) as exc:
        sys.exit(str(exc))
