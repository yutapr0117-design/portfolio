#!/usr/bin/env python3
"""Replay sentence counts for unadopted SC17 trials without changing any text.

OpenAI Codex / agendas 137 and 157. Run locally, with no network access.
Without comparison files --self-test checks the pinned draft and boundaries.
With case files, use --expect 124 for the full set or pass selected case IDs.
On the 5198-word revision, --expect counts inputs before --omit-101.
Numbers describe wording. They say nothing about equivalence or adoption.
"""
import argparse
import hashlib
from pathlib import Path
import re
import runpy
import sys

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "TRIAL-1.7-FULL-TEXT.md"
CLARITY = HERE.parents[3] / ".github/scripts/measure_clause_clarity.py"
DIGEST = "de9c4d9afb9cdcc79a3ca31e315931dffdc51e5437888471f9d0106fb30aeab0"
RESTORE = {35, 38, 52, 58, 60, 65, 69, 80, 82, 91, 95, 121}


def check(condition, error):
    if not condition:
        raise ValueError(error)


UPDATED = "55b9b6011aa5ce38a9f90008d201d3f60a48339943cfbc960a810225bc79c96b"


def read_trial(source):
    blocks = re.findall(r"^```text\n(.*?)^```$", source.read_text(encoding="utf-8"), re.S | re.M)
    check(len(blocks) == 1, "trial fence missing or repeated")
    digest = hashlib.sha256(" ".join(blocks[0].split()).encode()).hexdigest()
    check(digest in (DIGEST, UPDATED), "review changed trial before reusing comparisons")
    return blocks[0], digest


def span(trial, phrase):
    # Match line wraps, never join two paragraphs to manufacture a match.
    pattern = r"(?:[ \t]+|[ \t]*\n[ \t]*)".join(re.escape(w) for w in phrase.split())
    hits = list(re.finditer(r"(?<!\w)" + pattern + r"(?!\w)", trial))
    check(len(hits) == 1, f"not unique in the trial: {phrase}")
    return hits[0].span()


def read_case(trial, number):
    name = f"SC17-{number:03d}"
    text = (HERE / (name + ".md")).read_text(encoding="utf-8")
    check(text.startswith(f"# ACD 1.7 {name} §"), f"{name}: mismatched heading")
    old = re.findall(r"^- 試案　`([^`\n]+)`$", text, re.M)
    new = re.findall(r"^- 短縮案　`([^`\n]+)`$", text, re.M)
    alt = re.findall(r"^## 限定を残す別案（[^）]+）\n\n`([^`\n]+)`$", text, re.M)
    check(len(old) == len(new) == 1 and len(alt) == text.count("## 限定を残す別案") <= 1,
          f"{name}: missing or repeated field")
    lo, hi = span(trial, old[0])
    return lo, hi, new[0], (alt or new)[0]


def project(trial, cases, mode):
    right = len(trial)
    text = trial
    for key in sorted(cases, key=lambda k: cases[k][0], reverse=True):
        lo, hi, short, alt = cases[key]
        check(hi <= right, f"overlap at {key}")
        patch = alt if mode == "alternative" or (mode == "restore" and key in RESTORE) else short
        text = text[:lo] + patch + text[hi:]
        right = lo
    return text


def measure(api, text):
    body = api["body"](text)
    sizes = [len(s.split()) for s in api["sentences"](body)]
    return (len(text.split()), len(sizes), sum(n > 45 for n in sizes), max(sizes))


def self_test(api, trial, digest):
    words = 5198 if digest == UPDATED else 5197
    check(measure(api, trial) == (words, 210, 24, 94), "baseline changed")
    check(span("word\n   wrap", "word wrap") == (0, 12), "line wrap mismatch")
    for source in ("word\n\nwrap", "word wrapped", "word wrap word wrap"):
        try:
            span(source, "word wrap")
        except ValueError:
            continue
        raise ValueError("negative phrase test failed")
    cases = {1: (0, 1, "A", "a"), 35: (2, 3, "BB", "bb")}
    check(project("1 2", cases, "restore") == "A bb", "mixed choice")
    try:
        project("1 2", {**cases, 2: (0, 2, "Z", "z")}, "short")
    except ValueError:
        print("self-test OK")
        return
    raise ValueError("overlap was not detected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--self-test", action="store_true")
    parser.add_argument("--expect", type=int)
    parser.add_argument("--single", action="store_true", help="show every isolated edit")
    parser.add_argument("ids", type=int, nargs="*")
    parser.add_argument("--trial", type=Path, default=SOURCE, help="trial Markdown from either pinned revision")
    parser.add_argument("--omit-101", action="store_true",
                        help="explicitly omit the obsolete signature edit on the 5198-word revision")
    args = parser.parse_args()
    trial, digest = read_trial(args.trial)
    api = runpy.run_path(str(CLARITY))
    if args.self_test:
        self_test(api, trial, digest)
        if args.expect is None and not args.ids and not args.single:
            return
    ids = args.ids or sorted(int(p.stem[-3:]) for p in HERE.glob("SC17-[0-9][0-9][0-9].md"))
    check(ids and len(ids) == len(set(ids)), "no cases or repeated case")
    check(args.expect in (None, len(ids)), f"expected {args.expect}, found {len(ids)}")
    if args.omit_101:
        check(digest == UPDATED and 101 in ids and len(ids) > 1, "--omit-101 needs the new trial and a set including 101")
        ids.remove(101)
        print("SC17-101 excluded: the signature clause changed", file=sys.stderr)
    check(digest != UPDATED or 101 not in ids, "SC17-101 changed. Recheck the signature clause or pass --omit-101 explicitly.")
    cases = {i: read_case(trial, i) for i in ids}
    print("case\tmode\twords\tsentences\tover45\tmax")
    print("base", "trial", *measure(api, trial), sep="\t")
    for mode in ("short", "alternative", "restore"):
        print("selected", mode, *measure(api, project(trial, cases, mode)), sep="\t")
        if args.single:
            for key, case in cases.items():
                print(f"SC17-{key:03d}", mode, *measure(api, project(trial, {key: case}, mode)), sep="\t")


if __name__ == "__main__":
    main()
