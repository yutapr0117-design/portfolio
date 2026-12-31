#!/usr/bin/env python3
"""Run a side-by-side reading of one proposed ACD trial edit at a time.

python3 read_pairs.py                    # validate every local card, count words
python3 read_pairs.py 01 --paper --seed 8   # give this output to a reader
python3 read_pairs.py 01 --key --seed 8     # compare after recording answers
python3 read_pairs.py --index             # Markdown navigation for the local set

Use --source FILE to recheck a moved trial. A card is a question, not a vote.
The seed only shuffles labels. This exercise does not establish independent
review, legal effect, OSD compliance, or approval. No draft files are written.
"""
import argparse
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT = HERE.parent / "ACD-1.8-DRAFT.txt"
FIELDS = ("Clause", "Read with", "Original", "Alternative", "Question",
          "Reading", "Trade-off", "Review")
HEAD = re.compile(r"^  (\d+\.\d+)\s+", re.M)


def sections(raw):
    cuts = list(re.finditer(r"^-{80}$", raw, re.M))
    if len(cuts) != 1:
        raise ValueError("expected one trial divider")
    body = raw[cuts[0].end():]
    if not re.search(r"^\s*Version 1\.8\s*$", body, re.M):
        raise ValueError("wrong version")
    parts = re.split(r"(?m)^(?:\d+\. [A-Z][^\n]*|END OF TERMS)\s*$", body)
    table = {}
    for part in parts:
        matches = list(HEAD.finditer(part))
        for i, marker in enumerate(matches):
            end = matches[i + 1].start() if i + 1 < len(matches) else len(part)
            key = marker[1]
            if key in table:
                raise ValueError("duplicate section " + key)
            table[key] = " ".join(part[marker.end():end].split())
    return table, len(body.split())


def parse(card):
    fields = {}
    for line in card.splitlines():
        if line.startswith("**"):
            name, sep, value = line[2:].partition("** ")
            if not sep or not value.strip() or name in fields:
                raise ValueError("malformed or repeated field " + name)
            fields[name] = value.strip()
    if set(fields) != set(FIELDS):
        raise ValueError("unexpected or missing fields " + str(set(fields) ^ set(FIELDS)))
    return fields


def render(f, table):
    section = f["Clause"]
    context = f["Read with"].split()
    if section in context or len(set(context)) != len(context):
        raise ValueError("repeated context")
    before = table[section]
    old, new = f["Original"], f["Alternative"]
    if before.count(old) != 1 or old == new:
        raise ValueError("expected one distinct edit in section " + section)
    after = before.replace(old, new, 1)
    return before, after, [(k, table[k]) for k in context]


def main():
    cli = argparse.ArgumentParser(description=__doc__,
                                  formatter_class=argparse.RawDescriptionHelpFormatter)
    cli.add_argument("ids", nargs="*", help="two-digit card numbers (default all)")
    cli.add_argument("--source", type=Path, default=DEFAULT)
    cli.add_argument("--seed", type=int, default=0)
    mode = cli.add_mutually_exclusive_group()
    for name in ("paper", "key", "index"):
        mode.add_argument("--" + name, action="store_true")
    args = cli.parse_args()
    table, count = sections(args.source.read_text(encoding="utf-8"))
    found = {}
    edits = set()
    for path in sorted(HERE.glob("[0-9][0-9]-*.md")):
        num = path.name[:2]
        if args.ids and num not in args.ids:
            continue
        try:
            card = path.read_text(encoding="utf-8")
            f = parse(card)
            pair = render(f, table)
            signature = (f["Clause"], f["Original"], f["Alternative"])
            if num in found or signature in edits:
                raise ValueError("duplicate number or edit")
            found[num] = path, card, f, pair
            edits.add(signature)
        except (KeyError, ValueError) as exc:
            cli.error(f"{path.name}: {exc}")
    if not found or set(args.ids) - found.keys():
        cli.error("no cards or unknown number")
    if args.paper:
        print("AI-generated trial exercise. No text below is operative.\n"
              "For A and B separately, state the outcome, decisive words, "
              "strongest contrary reading and any missing fact. Record ties.\n")
    for num, (path, card, f, pair) in found.items():
        before, after, context = pair
        delta = len(after.split()) - len(before.split())
        flip = random.Random(f"{args.seed}/{num}").randrange(2)
        tag = f"{num} §{f['Clause']}"
        if args.paper:
            print(tag, f["Question"], end="\n\n")
            for letter, clause in zip("AB", (before, after)[::1 - 2 * flip]):
                print(letter, clause, end="\n\n")
            for k, rest in context:
                print("§" + k, rest, end="\n\n")
        elif args.key:
            print(tag, "trial =", "AB"[flip], f["Reading"], f["Trade-off"], sep="\n")
        elif args.index:
            print(f"- [{card.splitlines()[0][2:]}]({path.name}) ({delta:+d})")
        else:
            print(tag, count, "->", count + delta, f"({delta:+d})", path.name)


if __name__ == "__main__":
    main()
