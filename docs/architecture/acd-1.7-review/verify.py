"""Check evidence for the 1.7 review exercises. Run from the repository root.

This checks quoted premises, not conclusions. A mismatch asks for another
reading. It does not decide OSD compliance. No files are changed or executed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path("docs/architecture/acd-1.7-review")
LIC = Path("LICENSES")
MAP = LIC / "ACD-1.0.objection-map.md"
REGISTER = LIC / "ACD-OSI-BOTTLENECKS.md"
DEFAULT = LIC / "ACD-1.6-DRAFT.txt"
JOINT = {"J1", "J2", "J3"}
FENCE = re.compile(r"^~~~json\n(.*?)\n~~~$", re.M | re.S)
RULE = "-" * 80


def norm(text):
    return " ".join(text.split())


def digest(line):
    return hashlib.sha256(norm(line).encode("utf-8")).hexdigest()


def rows(text, prefix):
    result = {}
    for line in text.splitlines():
        found = re.match(r"^\|\s*(" + prefix + r"[1-9]\d*)\s*\|", line)
        if found:
            key = found[1]
            if key in result:
                raise ValueError(f"duplicate row {key}")
            result[key] = norm(line)
    if not result:
        raise ValueError(f"no {prefix} rows")
    return result


def clauses(text):
    # Exclude draft history, headings and any annex from operative anchors.
    parts = text.split("\n" + RULE + "\n")
    if len(parts) > 2:
        raise ValueError("multiple draft separators")
    body, stop, _ = parts[-1].partition("\nEND OF TERMS")
    if not stop:
        raise ValueError("missing END OF TERMS")
    found = {}
    section = None
    key = None
    for line in body.splitlines():
        heading = re.match(r"^(\d+)\. [A-Z]", line)
        if heading:
            section, key = heading[1], None
            continue
        start = re.match(r"^  (\d+\.\d+)\s+(.*)", line)
        if start:
            key = start[1]
            if key in found or key.split(".")[0] != section:
                raise ValueError(f"repeated or misplaced clause {key}")
            found[key] = [start[2]]
        elif key:
            found[key].append(line)
    if not found:
        raise ValueError("expected ACD numbered clauses")
    result = {k: norm(" ".join(v)) for k, v in found.items()}
    result["header"] = norm(parts[0]) if len(parts) == 2 else ""
    return result


def read(path):
    return path.read_text(encoding="utf-8")


def unique_keys(items):
    result = {}
    for k, v in items:
        if k in result:
            raise ValueError(f"duplicate field {k}")
        result[k] = v
    return result


def problems(record, sources, evidence):
    errors = []
    for key, expected in record["rows"].items():
        if key not in sources or digest(sources[key]) != expected:
            errors.append(f"re-read source {key}")
    for key, needle in record["anchors"]:
        if norm(needle) not in evidence.get(key, ""):
            errors.append(f"{key} lost {needle!r}")
    return errors


def verify(record, sources, evidence, mutate):
    if not isinstance(record, dict) or set(record) != {"id", "rows", "anchors"}:
        raise ValueError("expected id, rows and anchors")
    case, linked, anchors = record["id"], record["rows"], record["anchors"]
    if not isinstance(case, str) or case not in set(sources) | JOINT:
        raise ValueError(f"unknown case {case}")
    if not isinstance(linked, dict) or not linked or not set(linked) <= set(sources):
        raise ValueError(f"{case} needs known objection rows")
    if (case in JOINT and len(linked) < 2) or (case not in JOINT and set(linked) != {case}):
        raise ValueError(f"{case} incorrect source scope")
    if not isinstance(anchors, list) or len(anchors) < 2:
        raise ValueError(f"{case} needs two anchors")
    seen = set()
    for pair in anchors:
        if (not isinstance(pair, list) or len(pair) != 2 or
                not all(isinstance(x, str) and norm(x) for x in pair)):
            raise ValueError(f"{case} invalid anchor")
        if pair[0] in seen:
            raise ValueError(f"{case} needs independent locations")
        seen.add(pair[0])
    if not any(re.fullmatch(r"\d+\.\d+", k) for k in seen):
        raise ValueError(f"{case} needs an operative clause")
    errors = problems(record, sources, evidence)
    if errors:
        raise ValueError(f"{case}: " + " / ".join(errors))
    count = 0
    if mutate:
        # Single-fault probes. Do not touch the inputs or persist countertexts.
        for key, phrase in anchors:
            changed = dict(evidence)
            changed[key] = changed[key].replace(norm(phrase), "[removed]")
            if len(problems(record, sources, changed)) != 1:
                raise ValueError(f"{case} undetected loss in {key}")
            count += 1
        for key in linked:
            changed = dict(sources)
            changed[key] += " [revised]"
            if problems(record, changed, evidence) != [f"re-read source {key}"]:
                raise ValueError(f"{case} undetected source drift {key}")
            count += 1
    return count


def self_test():
    sample = ("history\n" + RULE + "\n1. HEAD\n  1.1  two\n       words.\n"
              "  1.2  keep this.\nEND OF TERMS\noutside")
    src = rows("| O1 | fact |", "O")
    parts = clauses(sample)
    item = {"id": "O1", "rows": {"O1": digest(src["O1"])},
            "anchors": [["1.1", "two words."], ["1.2", "keep this."]]}
    if verify(item, src, parts, True) != 3:
        raise ValueError("positive control failed")
    bad = [
        lambda: rows("| O1 | one |\n| O1 | two |", "O"),
        lambda: clauses(sample.replace("1.2 ", "1.1 ")),
        lambda: clauses(sample.replace("END OF TERMS", "continued")),
        lambda: verify(item, src, clauses(sample.replace("keep this.", "outside")), False),
        lambda: verify(item, {"O1": "changed"}, parts, False),
        lambda: verify(dict(item, anchors=[["1.1", "history"], ["1.2", "outside"]]), src, parts, False),
        lambda: verify(dict(item, id="J1"), src, parts, False),
        lambda: verify(dict(item, anchors=item["anchors"] * 2), src, parts, False),
    ]
    for probe in bad:
        try:
            probe()
        except ValueError:
            continue
        raise ValueError("negative control passed")
    print("OK: 1 baseline, 3 single faults, 8 invalid inputs")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    parser.add_argument("--draft", type=Path, default=DEFAULT)
    parser.add_argument("--complete", action="store_true", help="all map rows plus J1-J3")
    parser.add_argument("--mutate", action="store_true")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        if args.files or args.complete or args.mutate or args.draft != DEFAULT:
            parser.error("run --self-test alone")
        self_test()
        return
    files = args.files or sorted(HERE.glob("[OJ][0-9]*.md"))
    if not files:
        parser.error("supply at least one review file")
    sources = rows(read(MAP), "O")
    evidence = clauses(read(args.draft))
    evidence.update(rows(read(REGISTER), "B"))
    evidence["applied"] = norm(read(Path("LICENSE")))
    evidence["freeze"] = norm(read(LIC / "FROZEN.md"))
    evidence["gate"] = norm(read(LIC / "ACD-1.6-GATE.md"))
    cases = set()
    total = 0
    for path in files:
        blocks = FENCE.findall(read(path))
        if len(blocks) != 1:
            raise ValueError(f"{path} needs a single fenced JSON block")
        record = json.loads(blocks[0], object_pairs_hook=unique_keys)
        total += verify(record, sources, evidence, args.mutate)
        key = record["id"]
        if key in cases or path.stem.split("-")[0] != key:
            raise ValueError(f"duplicate or mismatched ID {key} in {path}")
        cases.add(key)
    if args.complete and cases != set(sources) | JOINT:
        raise ValueError("missing cases: " + ", ".join(sorted((set(sources) | JOINT) - cases)))
    print(f"OK: {len(cases)} cases, {total} single faults detected. Evidence only.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as exc:
        sys.exit(str(exc))
