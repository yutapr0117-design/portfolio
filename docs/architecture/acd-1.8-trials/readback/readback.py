#!/usr/bin/env python3
"""Check ACD 1.8 trial substitutions against one of two exact draft files.

Run python3 readback.py DRAFT --cards DIR [--only 1 7 31] [--diff].
Without --only, every numbered trial in DIR participates. Use --complete
to require all 49. With --diff, stdout is a review patch, never an adopted
licence. No network, Git commands, file writes or votes.

OpenAI Codex (ChatGPT) · AI-generated. No legal review.
"""
import argparse
import difflib
import hashlib
from pathlib import Path
import re
import sys
import textwrap

DRAFT = "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"
SOURCES = {
    "c29f6e9b8a4ead22737c2b1dff1ff846a334d8bc42e2f9b7018edde081fb63d2":
        ("A", "cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e"),
    "df7ddaf9fc628700805b4662cc3ac1c61556d5638a632dc8e421f66df62db689":
        ("B", "5684b8d57c6bdedc66a567781e1f32031ebafdf3"),
}
LIMIT = 5644
CLAUSE = re.compile(r"^  (\d+\.\d+) +", re.M)
CHANGE = re.compile(
    r"^### (A and B|A|B) · §(\d+\.\d+) · Δ ([+-]?\d+) words\n\n"
    r"```diff\n-([^\n]+)\n\+([^\n]+)\n```$", re.M
)


def require(ok, message):
    if not ok:
        raise ValueError(message)


def select(folder, only, complete):
    found = {}
    for path in sorted(folder.glob("[0-9][0-9]-*.md")):
        n = int(path.name[:2])
        require(1 <= n <= 49 and n not in found, f"invalid or duplicate ID {n}")
        found[n] = path
    keys = sorted(found) if only is None else sorted(only)
    require(keys and len(keys) == len(set(keys)), "empty or duplicate selection")
    missing = set(range(1, 50) if complete else keys).difference(found)
    require(not missing, f"missing IDs {sorted(missing)}")
    return [found[n] for n in keys]


def locate(card, source, version, ref):
    page = card.read_text(encoding="utf-8")
    require(f"trial {card.name[:2]} ·" in page, "wrong trial number")
    entries = CHANGE.findall(page)
    tags = [e[0] for e in entries]
    require(tags in (["A and B"], ["A", "B"]) and
            len(tags) == page.count("```diff"), "unexpected patch blocks")
    require(len({e[1] for e in entries}) == 1, "different target clauses")
    _, key, delta, old, new = next(e for e in entries if version in e[0])
    require(old != new and len(new.split()) - len(old.split()) == int(delta),
            "empty change or wrong delta")
    require(new.isascii() and all(c.isprintable() for c in new),
            "candidate must use printable ASCII")
    mark = re.search(r"^  " + re.escape(key) + r" +", source, re.M)
    require(mark, f"missing clause {key}")
    stop = re.search(r"^(?:  \d+\.\d+ |\d+\. |END OF TERMS)", source[mark.end():], re.M)
    require(stop, "missing clause boundary")
    body = source[mark.end():mark.end() + stop.start()].rstrip()
    line = source[:mark.start()].count("\n") + 1
    anchor = f"/blob/{ref}/{DRAFT}#L{line}-L{line + body.count(chr(10))})"
    require(anchor in page, "wrong clause citation")
    pattern = r"\s+".join(re.escape(word) for word in old.split())
    hits = list(re.finditer(r"(?<!\S)" + pattern + r"(?!\w)", body))
    require(len(hits) == 1, f"{len(hits)} matches in §{key}")
    hit = hits[0]
    require("\n\n" not in hit.group(), "change crosses paragraphs")
    return (mark.end() + hit.start(), mark.end() + hit.end(), new, int(delta))


def reflow(fragment):
    """Rewrap just the affected paragraphs, preserving clause and list indentation."""
    prefix = re.match(r" *(?:(?:\d+\.\d+|\([a-z]\)) +)?", fragment).group()
    words = " ".join(fragment[len(prefix):].split())
    return textwrap.fill(words, width=80, initial_indent=prefix,
                         subsequent_indent=" " * len(prefix),
                         break_long_words=False, break_on_hyphens=False)


def combine(source, edits):
    # Resolve positions in the original once. Adjacent edits can share a line.
    groups = []
    ends = -1
    for start, end, new, _ in sorted(edits):
        require(start >= ends, "overlapping substitutions")
        ends = end
        left = source.rfind("\n", 0, start) + 1
        right = source.index("\n", end)
        # Keep one paragraph per clause, lettered subparagraph or notice.
        # Lines preserving the two sample notice fields stay separate.
        while left and re.match(r"^ {7,}(?! *\([a-z]\)  )\S", source[left:]):
            prev = source.rfind("\n", 0, left - 1) + 1
            if prev == left - 1:
                break
            left = prev
        while re.match(r"^ {7,}(?! *\([a-z]\)  | *Full text:| *SPDX-License-Identifier:)\S",
                       source[right + 1:]):
            right = source.index("\n", right + 1)
        if groups and left < groups[-1][1]:
            left, _, changes = groups.pop()
        else:
            changes = []
        changes.append((start - left, end - left, new))
        groups.append((left, right, changes))
    output = source
    for left, right, changes in reversed(groups):
        fragment = source[left:right]
        for i, j, new in reversed(changes):
            fragment = fragment[:i] + new + fragment[j:]
        replaced = reflow(fragment)
        require(replaced.split() == fragment.split(), "unexpected reflow")
        output = output[:left] + replaced + output[right:]
    require(CLAUSE.findall(output) == CLAUSE.findall(source), "clause order changed")
    return output


def count(source):
    return len(source.split("-" * 80 + "\n", 1)[1].split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--cards", type=Path, default=Path(__file__).parent)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--only", type=int, nargs="+")
    group.add_argument("--complete", action="store_true")
    parser.add_argument("--diff", action="store_true")
    args = parser.parse_args()
    blob = args.draft.read_bytes()
    digest = hashlib.sha256(blob).hexdigest()
    require(digest in SOURCES, "unknown draft bytes, check commit and line endings")
    version, ref = SOURCES[digest]
    source = blob.decode("utf-8")
    cards = select(args.cards, args.only, args.complete)
    edits = []
    for card in cards:
        try:
            edits.append(locate(card, source, version, ref))
        except ValueError as exc:
            raise ValueError(f"{card.name}: {exc}") from exc
    output = combine(source, edits)
    before, after = count(source), count(output)
    require(after == before + sum(e[3] for e in edits), "word delta mismatch")
    require(after <= LIMIT, f"over trial budget of {LIMIT} words")
    summary = (f"{version} {ref[:10]} | {len(edits)} edits | "
               f"{before} -> {after} words | {LIMIT - after} spare")
    if args.diff:
        print(summary, file=sys.stderr)
        sys.stdout.writelines(difflib.unified_diff(
            source.splitlines(True), output.splitlines(True), "a/" + DRAFT, "b/" + DRAFT))
    else:
        print(summary)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(f"readback: {error}")
