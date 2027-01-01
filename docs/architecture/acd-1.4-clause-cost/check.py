"""Check clause evidence and print an index. Run with Python 3.9+.

An omission is a reading experiment. This tool never writes a licence,
decides a legal question or counts repository notes as external reviews.
"""
import argparse
import hashlib
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
TEXT = HERE.parents[2] / "LICENSES" / "ACD-1.4.txt"
PIN = "6792e804486e59082b84fce663d2bc24c22d72720c6d1bab8af43a90c9e3b615"
LINK = "../../../LICENSES/ACD-1.4.txt"
ROW = re.compile(
    r"\| (Omit|Keep|Check) \| \[§(\d+\.\d+)\]\("
    + re.escape(LINK) + r"#L(\d+)-L(\d+)\) \| “([^”]+)” \|"
)


def clauses(raw):
    if hashlib.sha256(raw).hexdigest() != PIN:
        raise ValueError("expected the frozen ACD-1.4 text (see LICENSES/FROZEN.md)")
    lines = raw.decode("utf-8").splitlines()
    result = {}
    for i, line in enumerate(lines):
        match = re.match(r"^  (\d+\.\d+)\s+", line)
        if not match:
            continue
        end = i + 1
        while end < len(lines) and (not lines[end] or lines[end].startswith("       ")):
            end += 1
        while not lines[end - 1]:
            end -= 1
        key = match[1]
        if key in result:
            raise ValueError(f"duplicate clause {key}")
        result[key] = (i + 1, end, " ".join(lines[i:end]).split())
    if len(result) != 80:
        raise ValueError(f"expected 80 clauses, found {len(result)}")
    return result


def inspect(note, source):
    lines = note.splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError("missing question")
    rows = [ROW.fullmatch(s) for s in lines if s.startswith("| ")][2:]
    if len(rows) != 3 or not all(rows) or [m[1] for m in rows] != ["Omit", "Keep", "Check"]:
        raise ValueError("expected Omit, Keep and Check evidence in order")
    if len({m[2] for m in rows}) != 3:
        raise ValueError("use three distinct clauses")
    remaining = dict(source)
    for match in rows:
        role, clause, first, last, fragment = match.groups()
        if clause not in remaining:
            raise ValueError(f"{role} cites unavailable §{clause}")
        start, end, words = remaining[clause]
        if (int(first), int(last)) != (start, end):
            raise ValueError(f"§{clause} should link to L{start}-L{end}")
        if fragment not in " ".join(words[1:]):
            raise ValueError(f"§{clause} does not contain {fragment!r}")
        if role == "Omit":
            del remaining[clause]
    return rows[0][2], len(source[rows[0][2]][2]) - 1, lines[0][2:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="default: all case Markdown files")
    args = parser.parse_args()
    source = clauses(TEXT.read_bytes())
    files = args.files or sorted(HERE.glob("[0-9]*.md"))
    if not files:
        raise ValueError("no cases selected")
    seen = set()
    for path in files:
        try:
            key, size, title = inspect(path.read_text(encoding="utf-8"), source)
            if key in seen:
                raise ValueError(f"already tested §{key}")
            seen.add(key)
        except ValueError as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
        print(f"§{key}\t{size} words\t{title}\t{path.name}")
    print(f"Checked {len(seen)} case(s) against {len(source)} clauses.", file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(str(error))
