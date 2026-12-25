#!/usr/bin/env python3
"""Check cross-effects of the DP17 same-word-count controls without changing a file.

Requires the adjacent check_dp17.py and at least one paired-text record.
A changed quotation, context or related provision calls for review, not rejection.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent


def require(ok, why):
    if not ok:
        raise ValueError(why)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cases", type=Path, default=HERE / "paired-text")
    ap.add_argument("--trial", type=Path, default=HERE / "TRIAL-1.7-FULL-TEXT.md")
    ap.add_argument("--draft", type=Path, default=HERE.parents[2] / "LICENSES/ACD-1.6-DRAFT.txt")
    ap.add_argument("--expect", type=int, help="require exactly records 001 through N")
    ap.add_argument("--show", metavar="ID", help="print every affected record for this control")
    args = ap.parse_args()
    api = runpy.run_path(str(HERE / "check_dp17.py"))
    draft, trial = (api["parse"](p.read_text(encoding="utf-8")) for p in (args.draft, args.trial))
    require(list(draft) == list(trial) and len(trial) == 55, "source layout")
    items = {}
    edits = set()
    for path in sorted(args.cases.glob("DP17-*.json")):
        case = json.loads(path.read_text(encoding="utf-8"))
        require(path.stem == case["id"] and case["id"] not in items, f"bad ID {path.name}")
        key = api["inspect"](case, draft, trial)
        require(key not in edits, f"duplicate {path.name}")
        edits.add(key)
        items[case["id"]] = case
    require(items, "empty record set")
    if args.expect is not None:
        require(set(items) == {f"DP17-{k:03}" for k in range(1, args.expect + 1)}, "ID set")
    if args.show:
        require(args.show in items, "unknown control")
    totals = Counter()
    scores = []
    for tag, change in items.items():
        section = change["section"]
        span, body = trial[section]
        after = body.replace(change["trial"]["phrase"], change["counterexample"], 1)
        altered = dict(trial)
        altered[section] = (span, after)
        count = Counter()
        for other, check in items.items():
            state = api["probe"](check, altered, trial)
            if tag == other:
                require(state == "COUNTER", f"missed control {tag}")
            elif check["section"] == section:
                require(state in {"REREAD", "CONTEXT", "REPEAT", "CONFLICT", "COUNTER"},
                        f"missed same-section effect {tag} {other}")
            elif check.get("read_with") == section:
                require(state == "RELATED", f"missed linked section {tag} {other}")
            else:
                require(state == "SAME", f"unrelated record changed {tag} {other}")
            count[state] += 1
            if tag == args.show and state != "SAME":
                print(other, state, check["title"], sep="\t")
        totals.update(count)
        scores.append((len(items) - count["SAME"] - 1, tag, section))
    require(sum(totals.values()) == len(items) ** 2, "missing comparison")
    print(f"{len(items)} controls, {sum(totals.values())} readings", dict(sorted(totals.items())))
    print("Largest review sets (other records only)")
    for n, tag, section in sorted(scores, key=lambda row: (-row[0], row[1]))[:10]:
        print(n, tag, section, sep="\t")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, KeyError, TypeError) as exc:
        sys.exit(str(exc))
