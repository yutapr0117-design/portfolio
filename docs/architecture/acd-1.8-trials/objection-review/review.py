"""Render a private working comparison of selected objections. Python 3.9+.

Run review.py for compact notes or review.py --before to include the old
assessments. --one O8 isolates a row. --expect 50 also guards completeness
once the entire series is present. Output goes only to stdout. A clean run
establishes source stability, not interpretive correctness or approval.
OpenAI Codex (ChatGPT) · AI-generated
"""
import argparse
import hashlib
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(s):
    return hashlib.sha256(" ".join(s.split()).encode("utf-8")).hexdigest()


def read_sources():
    source = ROOT / "LICENSES" / "ACD-1.0.objection-map.md"
    rows = {}
    for line in source.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| (O[1-9]\d*) \|", line)
        if m:
            check(m[1] not in rows, "duplicate objection " + m[1])
            rows[m[1]] = line
    drafts = [p / "ACD-1.8-DRAFT.txt" for p in (HERE.parent, ROOT / "LICENSES")]
    found = [p for p in drafts if p.is_file()]
    check(len(found) == 1, "expected exactly one 1.8 trial")
    parts = found[0].read_text(encoding="utf-8").split("\n" + "-" * 80 + "\n")
    check(len(parts) == 2, "trial separator changed")
    terms = parts[1]
    check(terms.strip().endswith("END OF TERMS"), "missing end marker")
    check("Short identifier: Autonomous-Commons-Dedication-1.8\n" in terms,
          "trial identity changed")
    clauses = {}
    for block in re.split(r"(?m)(?=^  \d+\.\d+ +|^\d+\. |^END OF TERMS)", terms):
        m = re.match(r"  (\d+\.\d+) +", block)
        if m:
            check(m[1] not in clauses, "duplicate clause " + m[1])
            clauses[m[1]] = block
    return rows, clauses, terms


def render(path, sources, before):
    rows, clauses, terms = sources
    key = path.stem
    body = path.read_text(encoding="utf-8")
    head, sep, refs = body.partition("\n<!-- Sources\n")
    check(sep and refs.endswith("\n-->\n"), f"{key}: missing source pins")
    check(head.startswith("### " + key + " ") and "**Recheck.**" in head,
          f"{key}: incomplete note")
    seen = set()
    for pin in refs.splitlines()[:-1]:
        ref, expected = pin.split()
        check(ref not in seen, f"{key}: repeated {ref}")
        seen.add(ref)
        if ref == key:
            current = rows[key]
        elif ref == "terms":
            current = terms
        else:
            current = clauses[ref]
        check(digest(current) == expected, f"{key}: {ref} changed, review again")
    check(key in seen and len(seen) > 1, f"{key}: need objection and text")
    for ref in re.findall(r"§(\d+\.\d+)", head):
        check(ref in seen, f"{key}: unpinned trial reference {ref}")
    if before:
        old = rows[key].strip("| ").split(" | ")
        check(len(old) in (4, 5), f"{key}: inspect table layout")
        title, more = head.split("\n", 1)
        # Show the old assessment as literal text, including local Markdown links.
        return title + "\n\nPrevious assessment in the map\n\n    " + old[3] + "\n" + more
    return head


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", action="store_true")
    parser.add_argument("--one")
    parser.add_argument("--expect", type=int)
    args = parser.parse_args()
    try:
        sources = read_sources()
        paths = list(HERE.glob("O*.md"))
        check(all(re.fullmatch(r"O[1-9]\d*", p.stem) for p in paths), "bad row name")
        if args.one is not None:
            paths = [p for p in paths if p.stem == args.one]
        check(paths, "no matching objections")
        if args.expect is not None:
            check(len(paths) == args.expect, f"expected {args.expect}, found {len(paths)}")
        notes = [render(p, sources, args.before)
                 for p in sorted(paths, key=lambda p: int(p.stem[1:]))]
    except (OSError, ValueError, KeyError) as err:
        parser.error(str(err))
    print("# ACD 1.8 trial | objection review\n")
    print("Internal, AI-generated working notes. Retain the map's original speakers,")
    print("dates, qualifications and contrary evidence. No decision or submission.\n")
    print("\n".join(notes))


if __name__ == "__main__":
    main()
