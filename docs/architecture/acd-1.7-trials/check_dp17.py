#!/usr/bin/env python3
"""Compare DP17 readings of the 1.6 draft and 1.7 trial. No legal conclusions.

Run with python3 -I -B check_dp17.py --self-test
For a later draft, pass --candidate PATH. Keep the original two sources
at the recorded revision for --draft and --trial. Nothing is written.
"""
import argparse
import json
from pathlib import Path
import re
import sys
from collections import Counter

HERE = Path(__file__).resolve().parent
REVISION = "7be504ddc1b1b3ee15c3f0e8fdd42674e200f78f"
HEADING = re.compile(r"^  (\d+\.\d+) +")
END = re.compile(r"^(?:\d+\. [A-Z]|END OF TERMS\s*$)")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def parse(text):
    """Retain 1-based source ranges. Ignore wrap and indentation in quotes."""
    rows = text.splitlines()
    out = {}
    for i, line in enumerate(rows):
        match = HEADING.match(line)
        if not match:
            continue
        key = match[1]
        require(key not in out, f"duplicate section {key}")
        end = i + 1
        while end < len(rows) and not (HEADING.match(rows[end]) or END.match(rows[end])):
            end += 1
        while end > i and not rows[end - 1].strip():
            end -= 1
        body = " ".join(" ".join([line[match.end():], *rows[i + 1:end]]).split())
        require(body, f"empty section {key}")
        out[key] = ([i + 1, end], body)
    require(out, "no numbered ACD sections")
    return out


def classify(body, expected, wrong):
    if wrong in body:
        return "CONFLICT" if expected in body else "COUNTER"
    n = body.count(expected)
    return "SAME" if n == 1 else "REPEAT" if n else "REREAD"


def inspect(record, draft, trial):
    section = record["section"]
    require(record["revision"] == REVISION, "source revision")
    require(all(record[k].strip() for k in ("title", "scenario", "review", "scope")),
            "missing reading")
    if "read_with" in record:
        require(record["read_with"] in trial, "cross-reference")
    wrong = record["counterexample"]
    for label, doc in (("draft", draft), ("trial", trial)):
        span, body = doc[section]
        item = record[label]
        require(span == item["lines"], label + " source range")
        require(item["phrase"] and body.count(item["phrase"]) == 1, label + " quote")
        require(wrong and wrong not in body, label + " counter already present")
    new = trial[section][1]
    old = draft[section][1]
    require(len(new.split()) - len(old.split()) == record["clause_word_delta"],
            "section word delta")
    good = record["trial"]["phrase"]
    mutant = new.replace(good, wrong, 1)
    require(len(new.split()) == len(mutant.split()), "word budget")
    require(classify(mutant, good, wrong) == "COUNTER", "mutation escaped")
    require(mutant.replace(wrong, good, 1) == new, "ambiguous reverse edit")
    return section, good, wrong


def probe(record, candidate, trial):
    section = record["section"]
    good = record["trial"]["phrase"]
    wrong = record["counterexample"]
    if section not in candidate:
        return "MISSING"
    body = candidate[section][1]
    state = classify(body, good, wrong)
    if state != "SAME":
        return state
    if body != trial[section][1]:
        return "CONTEXT"
    other = record.get("read_with")
    if other and (other not in candidate or candidate[other][1] != trial[other][1]):
        return "RELATED"
    return state


def self_test():
    src = "  2.1  keep both\n       paths.\n\n  2.2  Other rule.\n\nEND OF TERMS\n"
    trial = parse(src)
    require(trial["2.1"] == ([1, 2], "keep both paths."), "wrapping")
    record = {"section": "2.1", "trial": {"phrase": "both paths."},
              "counterexample": "one path.", "read_with": "2.2"}
    checks = [
        (src, "SAME"),
        (src.replace("both\n       paths.", "one path."), "COUNTER"),
        (src.replace("paths.", "paths. one path."), "CONFLICT"),
        (src.replace("paths.", "paths. both paths."), "REPEAT"),
        (src.replace("both", "these"), "REREAD"),
        (src.replace("keep", "lose"), "CONTEXT"),
        (src.replace("Other", "New"), "RELATED"),
        (src.replace("2.1", "2.3"), "MISSING"),
    ]
    for text, want in checks:
        require(probe(record, parse(text), trial) == want, "self-test " + want)
    print("Self-test OK. Eight candidate states distinguished.")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--draft", type=Path, default=HERE.parents[2] / "LICENSES/ACD-1.6-DRAFT.txt")
    cli.add_argument("--trial", type=Path, default=HERE / "TRIAL-1.7-FULL-TEXT.md")
    cli.add_argument("--cases", type=Path, default=HERE / "paired-text")
    cli.add_argument("--candidate", type=Path, help="additional ACD text with the same section layout")
    cli.add_argument("--expect", type=int, help="require IDs 001 through N, including every intermediate ID")
    cli.add_argument("--self-test", action="store_true")
    args = cli.parse_args()
    if args.self_test:
        self_test()
    paths = sorted(args.cases.glob("DP17-*.json"))
    require(paths, "no records")
    if args.expect is not None:
        require([p.stem for p in paths] == [f"DP17-{i:03}" for i in range(1, args.expect + 1)],
                "unexpected ID set")
    draft, trial = (parse(p.read_text(encoding="utf-8")) for p in (args.draft, args.trial))
    require(list(draft) == list(trial) and len(trial) == 55, "baseline section layout")
    candidate = parse(args.candidate.read_text(encoding="utf-8")) if args.candidate else trial
    seen = set()
    counts = Counter()
    for path in paths:
        try:
            rec = json.loads(path.read_text(encoding="utf-8"))
            require(rec["id"] == path.stem and re.fullmatch(r"DP17-\d{3}", path.stem), "record ID")
            token = inspect(rec, draft, trial)
            require(token not in seen, "duplicate counterexample")
            seen.add(token)
            state = probe(rec, candidate, trial)
            counts[state] += 1
            if state != "SAME":
                print(rec["id"], state, rec["title"])
        except (KeyError, TypeError, AttributeError, ValueError) as exc:
            raise ValueError(f"{path.name} {exc}") from exc
    print(f"{len(seen)} pairs, {len({k for k, _, _ in seen})} sections, "
          f"{len(seen)} reversible same-length controls", dict(counts))
    return int(counts["SAME"] != len(seen))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        sys.exit(str(error))
