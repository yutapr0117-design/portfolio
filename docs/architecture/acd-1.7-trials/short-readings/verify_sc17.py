#!/usr/bin/env python3
"""Check SC17 comparisons against the pre-vote text, offline. No files written.

OpenAI Codex, agendas 137/157. Only checks wording, provenance and counts.
Run with --self-test even without any comparison files. With no arguments,
read the SC17-NNN.md files in this directory. --expect N guards against a
partial checkout. --pairs lists all lost or duplicated cross-quotations.
"""
import argparse
from dataclasses import dataclass, replace
import hashlib
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "TRIAL-1.7-FULL-TEXT.md"
PIN = "5a23421d073d8822fd73d543cfdb5261f2a41597"
DIGEST = "de9c4d9afb9cdcc79a3ca31e315931dffdc51e5437888471f9d0106fb30aeab0"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def norm(s):
    return " ".join(s.split())


def occurrences(text, phrase):
    """Count exact phrases at word boundaries, ignoring surrounding punctuation."""
    return len(re.findall(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", text))


def read_source(text):
    blocks = re.findall(r"^```text\n(.*?)^```$", text, flags=re.M | re.S)
    require(len(blocks) == 1, "expected one trial text fence")
    body = norm(blocks[0])
    require(hashlib.sha256(body.encode()).hexdigest() == DIGEST, "trial text changed")
    sections = {}
    current = None
    for line in blocks[0].splitlines():
        match = re.match(r"^  (\d+\.\d+) +(.+)$", line)
        if match:
            current, rest = match.groups()
            require(current not in sections, f"duplicate section {current}")
            sections[current] = [rest]
        elif line and not line.startswith(" "):
            current = None
        elif current:
            sections[current].append(line)
    require(len(sections) == 55 and len(body.split()) == 5197, "unexpected trial structure")
    return {k: norm(" ".join(v)) for k, v in sections.items()}


@dataclass(frozen=True)
class Edit:
    name: str
    section: str
    before: str
    after: str
    peer: str
    quote: str

    def apply(self, sections):
        source = sections[self.section]
        require(source.count(self.before) == occurrences(source, self.before) == 1, f"{self.name}: original not unique")
        require(occurrences(sections[self.peer], self.quote) == 1, f"{self.name}: peer not unique")
        changed = source.replace(self.before, self.after, 1)
        require(changed.count(self.after) == 1 and
                changed.replace(self.after, self.before, 1) == source,
                f"{self.name}: ambiguous reversal")
        return changed


def one(pattern, text):
    matches = re.findall(pattern, text, re.M)
    require(len(matches) == 1, f"expected one {pattern!r}, got {len(matches)}")
    return matches[0]


def parse(path, trial, sections, prefer_alternative=False):
    text = path.read_text(encoding="utf-8")
    name, section = one(r"^# ACD 1\.7 (SC17-\d{3}) §(\d+\.\d+)｜", text)
    require(path.stem == name, "ID and filename disagree")
    old = one(r"^- 試案　`([^`\n]+)`$", text)
    new = one(r"^- 短縮案　`([^`\n]+)`$", text)
    peer, quote = one(r"^\[§(\d+\.\d+)\]\([^)]+\) の `([^`\n]+)` と併読", text)
    edit = Edit(name, section, old, new, peer, quote)
    links = re.findall(r"\[§(\d+\.\d+)\]\([^)]*/blob/([0-9a-f]+)/docs/architecture/"
                       r"acd-1\.7-trials/TRIAL-1\.7-FULL-TEXT\.md\?plain=1#L(\d+)(?:-L(\d+))?\)", text)
    require(len(links) == 2, "expected two source links")
    for (number, pin, lo, hi), (target, phrase) in zip(links, [(section, old), (peer, quote)]):
        excerpt = norm(" ".join(trial.splitlines()[int(lo) - 1:int(hi or lo)]))
        require(pin == PIN and number == target and phrase in excerpt, f"{name}: stale link")
    changed = edit.apply(sections)
    counts = one(r"§(\d+\.\d+) は (\d+) → (\d+) 語、表題から END OF TERMS までは 5,197 → ([\d,]+) 語", text)
    start, end = len(sections[section].split()), len(changed.split())
    require(start > end and counts == (section, str(start), str(end), f"{5197-start+end:,}"),
            f"{name}: incorrect word counts")
    options = re.findall(r"^## 限定を残す別案（試案比で([^）]+)）\n\n`([^`\n]+)`$", text, re.M)
    require(len(options) == text.count("## 限定を残す別案") <= 1, "malformed alternative")
    for reported, alt in options:
        diff = len(alt.split()) - len(old.split())
        expect = "同数" if not diff else f"{abs(diff)}語" + ("減" if diff < 0 else "増")
        require(reported == expect and norm(alt) == alt and alt not in (old, new),
                f"{name}: alternative count or text")
    if prefer_alternative and options:
        edit = replace(edit, after=options[0][1])
    return edit


def compare(edits, sections):
    require(len({e.name for e in edits}) == len(edits), "duplicate ID")
    spans = {}
    links = []
    for e in edits:
        changed = e.apply(sections)
        start = sections[e.section].index(e.before)
        spans.setdefault(e.section, []).append((start, start + len(e.before), e))
        for other in edits:
            if other.peer == e.section and occurrences(changed, other.quote) != 1:
                links.append((e.name, other.name, e.section, other.quote))
    combined = sections.copy()
    for section, changes in spans.items():
        right = len(sections[section])
        for lo, hi, e in sorted(changes, key=lambda item: item[0], reverse=True):
            require(hi <= right, f"{e.name}: conflicting replacement")
            combined[section] = combined[section][:lo] + e.after + combined[section][hi:]
            right = lo
    lost = sorted(e.name for e in edits if occurrences(combined[e.peer], e.quote) != 1)
    reduction = sum(len(sections[s].split()) - len(combined[s].split()) for s in spans)
    return len(spans), reduction, links, lost


def self_test(trial, sections):
    require(occurrences("a right, two rights", "right") == 1, "partial word")
    left = Edit("A", "1.1", "Sections 1 to 10", "Sections 1–10", "1.2", "separable parts")
    right = Edit("B", "1.2", "separable parts", "parts", "1.1", "Sections 1 to 10")
    # "parts" in this clause must still be unique for the reverse check.
    n, delta, links, lost = compare([left, right], sections)
    require((n, delta, len(links), lost) == (2, 3, 2, ["A", "B"]), "paired edit")
    for fn, expected in [
        (lambda: compare([left, left], sections), "duplicate ID"),
        (lambda: compare([left, Edit("C", "1.1", "1 to 10", "1–10", "1.2",
                                    "separable parts")], sections), "conflicting replacement"),
        (lambda: read_source(trial.replace("separable parts", "separable items")), "trial text changed"),
        (lambda: left.apply({**sections, "1.2": ""}), "peer not unique"),
    ]:
        try:
            fn()
        except ValueError as err:
            require(expected in str(err), str(err))
        else:
            raise ValueError(f"negative control missed: {expected}")
    print("self-test OK")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--pairs", action="store_true")
    ap.add_argument("--alternative", action="store_true",
                    help="use the second option where present, the first elsewhere")
    ap.add_argument("--expect", type=int)
    ap.add_argument("files", type=Path, nargs="*")
    args = ap.parse_args()
    trial = SOURCE.read_text(encoding="utf-8")
    sections = read_source(trial)
    if args.self_test:
        self_test(trial, sections)
        if not args.files and args.expect is None and not args.pairs:
            return
    paths = args.files or sorted(HERE.glob("SC17-[0-9][0-9][0-9].md"))
    require(paths, "no comparison files (try --self-test)")
    require(args.expect in (None, len(paths)), f"expected {args.expect}, found {len(paths)}")
    edits = [parse(p, trial, sections, args.alternative) for p in paths]
    n, delta, links, lost = compare(edits, sections)
    print(f"{len(edits)} cases, {n} sections, {delta} words removed in the mechanical combination")
    print(f"{len(links)} ordered citation changes, {len(lost)} cases to reread after combining")
    linked = {name for row in links for name in row[:2]}
    isolated = [e for e in edits if e.name not in linked]
    _, saved, _, unexpected = compare(isolated, sections)
    print(f"{len(isolated)} cases outside citation changes, {saved} words removed, "
          f"{len(unexpected)} combined citation changes in that subset")
    if args.pairs:
        print("edit\treread\tsection\toriginal citation")
        for row in sorted(links):
            print(*row, sep="\t")
        print("combined:", *lost)


if __name__ == "__main__":
    main()
