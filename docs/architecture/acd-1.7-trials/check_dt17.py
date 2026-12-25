"""Check DT17 reading tables, without evaluating any law. 作成: OpenAI Codex.

Run python3 -I -B check_dt17.py [--complete] [--trial FILE] [--tables DIR].
Partial batches may be checked independently. No writes or network calls.
"""
import argparse
import itertools
import re
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TRIAL = "TRIAL-1.7-FULL-TEXT.md"
REV = "7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f"
DIGEST = "0727d87bf75ac506b1356722588b352a7401f975deab44c224e5f52b1396cdd0"
URL = ("https://github.com/yutapr0117-design/portfolio/blob/" + REV
       + "/docs/architecture/acd-1.7-trials/" + TRIAL + "?plain=1#L")
AXES = "ABCD"


def check(ok, why):
    if not ok:
        raise ValueError(why)


def trial_map(raw):
    check(sha256(raw).hexdigest() == DIGEST, "trial drift, use --trial at " + REV)
    line_to_section = {}
    section = None
    for i, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        match = re.match(r"^  (\d+\.\d+) +", line)
        if match:
            section = match[1]
        if re.match(r"^\d+\. |^END OF TERMS", line):
            section = None
        if section and line.strip():
            line_to_section[i] = section
    check(len(set(line_to_section.values())) == 55, "section count")
    return line_to_section


def truth(formula, axes, universe):
    """Sets of satisfying inputs. Do not run expressions as code."""
    hits = set()
    for term in formula.split("+"):
        check(re.fullmatch(r"(?:!?[" + axes + r"])+", term), "invalid term")
        active = set(universe)
        used = set()
        for token in re.findall(r"!?[A-D]", term):
            axis = token[-1]
            check(axis not in used, "repeated condition")
            used.add(axis)
            desired = "0" if token.startswith("!") else "1"
            active &= {s for s in universe if s[axes.index(axis)] == desired}
        hits |= active
    return hits


def one(pattern, text):
    matches = re.findall(pattern, text, re.M)
    check(len(matches) == 1, "missing or duplicate field " + pattern[:20])
    return matches[0]


def audit(name, text, source):
    tag, section, title = one(r"^# (DT17-\d{3})　§(\d+\.\d+)　(.+)$", text)
    check(name == tag + ".md" and 1 <= int(tag[5:]) <= 119, "wrong ID")
    cites = re.findall(r"\[§(\d+\.\d+) L(\d+)(?:-(\d+))?\]\(([^)]+)\)", text)
    check(len(cites) == text.count("[§") >= 2 and cites[0][0] == section, "references")
    for label, start, end, link in cites:
        end = end or start
        check(link == URL + start + "-L" + end, "pin or range mismatch")
        lo, hi = int(start), int(end)
        check(lo <= hi <= max(source) and source.get(lo) == source.get(hi) == label,
              "clause mismatch")
    facts = re.findall(r"^- \*\*([A-D])\*\*　(.+)$", text, re.M)
    axes = "".join(letter for letter, _ in facts)
    check(2 <= len(axes) <= 4 and axes == AXES[:len(axes)], "conditions")
    check(len({phrase for _, phrase in facts}) == len(axes), "duplicate fact")
    rows = ["".join(bits) for bits in itertools.product("01", repeat=len(axes))]
    first, other = one(r"^試読 \x60([^\x60]+)\x60 ／ 対照 \x60([^\x60]+)\x60$", text)
    left, right = (truth(s, axes, rows) for s in (first, other))
    expected = ["| 入力 | 試読 | 対照 |", "| --- | --- | --- |"]
    expected += [f"| \x60{s}\x60 | {int(s in left)} | {int(s in right)} |" for s in rows]
    check([s for s in text.splitlines() if s.startswith("|")] == expected, "truth table")
    diff = sorted(left ^ right)
    stated = one(r"^\*\*読みが分かれる入力\*\*　(.+)$", text)
    check(diff and "、".join(f"\x60{s}\x60" for s in diff) == stated, "contrast")
    pairs = one(r"^\*\*一条件で試読が反転する組\*\*　(.+)$", text).split(" ／ ")
    check(len(pairs) == len(axes), "pair count")
    for position, pair in enumerate(pairs):
        m = re.fullmatch(r"([A-D]) \x60([01]+) ↔ ([01]+)\x60", pair)
        check(m and m[1] == axes[position], "pair label")
        p, q = m[2], m[3]
        check(p in rows and q in rows, "pair input")
        check([i for i in range(len(axes)) if p[i] != q[i]] == [position],
              "pair changes another condition")
        check((p in left) != (q in left), "pair has identical answers")
    return title, section, (len(rows), len(diff), len(axes))


def scan(folder, raw, complete=False):
    source = trial_map(raw)
    names, titles, sections = set(), set(), set()
    counts = [0, 0, 0]
    for path in sorted(folder.glob("DT17-*.md")):
        try:
            title, section, values = audit(path.name, path.read_text(encoding="utf-8"), source)
            check(title not in titles, "duplicate question")
        except ValueError as exc:
            raise ValueError(f"{path.name} {exc}") from exc
        names.add(path.stem)
        titles.add(title)
        sections.add(section)
        counts = [a + b for a, b in zip(counts, values)]
    check(names, "no DT17 tables")
    if complete:
        check(names == {f"DT17-{i:03d}" for i in range(1, 120)}, "incomplete IDs")
        check(sections == set(source.values()), "incomplete primary section coverage")
        check(counts == [728, 132, 294], "aggregate drift")
    return len(names), len(sections), *counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tables", type=Path, default=ROOT / "decision-tables")
    parser.add_argument("--trial", type=Path, default=ROOT / TRIAL)
    parser.add_argument("--complete", action="store_true")
    args = parser.parse_args()
    try:
        print("tables=%d sections=%d rows=%d differences=%d pairs=%d" %
              scan(args.tables, args.trial.read_bytes(), args.complete))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
