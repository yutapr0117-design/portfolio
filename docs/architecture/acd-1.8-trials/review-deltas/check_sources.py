#!/usr/bin/env python3
"""Index ACD review notes and flag changed source clauses. Offline, read only.

Run from the repository root after collecting the review notes:
  python3 docs/architecture/acd-1.8-trials/review-deltas/check_sources.py
  python3 docs/architecture/acd-1.8-trials/review-deltas/check_sources.py --expect 48
  python3 docs/architecture/acd-1.8-trials/review-deltas/check_sources.py --self-test

To reproduce the original trial at the reviewed commit:
  trial=$(mktemp)
  git show 5684b8d57c6bdedc66a567781e1f32031ebafdf3:docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt > "$trial"
  python3 docs/architecture/acd-1.8-trials/review-deltas/check_sources.py --trial "$trial"

Exit 0 = matching words for the cited clauses, 1 = reread, 2 = incomplete input.
A match says nothing about legal effect, uncited clauses, external facts, votes,
or whether a version is ready for submission. Historical links stay pinned.
Output is Markdown. Save it outside the source notes or as README.md.
OpenAI Codex (ChatGPT) · AI-generated
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MARK = re.compile(r"^<!-- source (1\.[48]) (\d+\.\d+) ([0-9a-f]{64}) -->$", re.M)
LINK = re.compile(
    r"\[§(\d+\.\d+)\]\(https://github\.com/yutapr0117-design/portfolio/blob/"
    r"[0-9a-f]{40}/(LICENSES/ACD-1\.4\.txt|docs/architecture/acd-1\.8-trials/ACD-1\.8-DRAFT\.txt)"
    r"#L(\d+)-L(\d+)\)"
)
CLAUSE = re.compile(
    r"^  (\d+\.\d+) +.*?(?=^  \d+\.\d+ +|^\d+\. |^END OF TERMS|\Z)", re.M | re.S
)


def fingerprints(text: str, version: str) -> dict[str, str]:
    """Hash a clause with its own number and all lettered paragraphs."""
    parts = re.split(r"^-{80}$", text, flags=re.M)
    if len(parts) != 2 or [line.strip() for line in parts[1].strip().splitlines()[:2]] != [
        "Autonomous Commons Dedication", "Version " + version
    ]:
        raise ValueError(f"expected a single separator and version {version}")
    body = parts[1]
    if body.strip().splitlines()[-1] != "END OF TERMS":
        raise ValueError(f"incomplete text for {version}")
    out = {}
    for item in CLAUSE.finditer(body):
        key = item[1]
        if key in out:
            raise ValueError(f"duplicate clause {version} §{key}")
        out[key] = hashlib.sha256(" ".join(item[0].split()).encode()).hexdigest()
    if not out:
        raise ValueError(f"no clauses for {version}")
    return out


def inspect(note: str, current: dict[str, dict[str, str]]) -> list[str]:
    marks = MARK.findall(note)
    cited = LINK.findall(note)
    if not marks or len(marks) != len(re.findall(r"<!--\s*source\b", note)):
        raise ValueError("missing or malformed source record")
    if len(cited) != len(marks) or note.count("[§") != len(cited):
        raise ValueError("citation count or syntax")
    if {v for v, _, _ in marks} != {"1.4", "1.8"}:
        raise ValueError("both versions required")
    seen = set()
    changed = []
    for (v, key, saved), (label, path, start, end) in zip(marks, cited):
        if label != key or f"ACD-{v}" not in path or not 1 <= int(start) <= int(end):
            raise ValueError(f"link mismatch for {v} §{key}")
        if (v, key) in seen:
            raise ValueError(f"duplicate record for {v} §{key}")
        seen.add((v, key))
        if current[v].get(key) != saved:
            changed.append(f"{v} §{key}" + (" missing" if key not in current[v] else ""))
    return changed


def report(folder: Path, current: dict[str, dict[str, str]], expect: int | None) -> int:
    paths = sorted(p for p in folder.glob("*.md") if p.name != "README.md")
    if not paths or (expect is not None and expect != len(paths)):
        raise ValueError(f"found {len(paths)} notes, expected {expect or 'at least one'}")
    rows = []
    titles = set()
    cited = {v: set() for v in current}
    for path in paths:
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0] if text else ""
        if not title.startswith("# ") or title in titles:
            raise ValueError(f"{path.name}: missing or repeated title")
        titles.add(title)
        try:
            changed = inspect(text, current)
        except ValueError as error:
            raise ValueError(f"{path.name}: {error}") from error
        for version, key, _ in MARK.findall(text):
            cited[version].add(key)
        rows.append((changed, title[2:].replace("|", r"\|"), path.name))
    count = sum(bool(row[0]) for row in rows)
    print(f"Notes {len(rows)} · reread {count} · matching cited text {len(rows)-count}\n")
    for v, table in current.items():
        missing = [key for key in table if key not in cited[v]]
        print(f"ACD {v} · cited {len(table)-len(missing)}/{len(table)} · uncited {', '.join(missing) or '—'}\n")
    print("| Review note | Clauses to reread |\n|---|---|")
    for changed, title, name in sorted(rows, key=lambda row: (not row[0], row[1])):
        print(f"| [{title}]({name}) | {', '.join(changed) or '—'} |")
    return int(count > 0)


def self_test() -> None:
    def fixture(v):
        return ("-" * 80 + "\nAutonomous Commons Dedication\nVersion " + v
                + "\n1. TERMS\n  1.1  First\n       (a) text\n  1.2  Last\nEND OF TERMS\n")
    current = {v: fingerprints(fixture(v), v) for v in ("1.4", "1.8")}
    paths = {"1.4": "LICENSES/ACD-1.4.txt", "1.8": "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"}
    prefix = "https://github.com/yutapr0117-design/portfolio/blob/" + "0" * 40 + "/"
    note = "".join(f"[§1.1]({prefix}{p}#L5-L6)\n<!-- source {v} 1.1 {current[v]['1.1']} -->\n"
                   for v, p in paths.items())
    if inspect(note, current):
        raise ValueError("matching case failed")
    for revised, expected in (("   text", []), ("changed", ["1.8 §1.1"])):
        current["1.8"] = fingerprints(fixture("1.8").replace("text", revised), "1.8")
        if inspect(note, current) != expected:
            raise ValueError("word drift test failed")
    del current["1.8"]["1.1"]
    if inspect(note, current) != ["1.8 §1.1 missing"]:
        raise ValueError("missing clause test failed")
    for bad in ("", note + note, note.replace("source", "broken", 1), note.replace("[§1.1]", "[§1.2]", 1)):
        try:
            inspect(bad, current)
        except ValueError:
            continue
        raise ValueError("invalid note accepted")
    for broken in (fixture("1.4"), fixture("1.8").replace("1.2", "1.1"), fixture("1.8")[:-5]):
        try:
            fingerprints(broken, "1.8")
        except ValueError:
            continue
        raise ValueError("invalid input accepted")
    print("self-test OK")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--trial", type=Path, default=HERE.parent / "ACD-1.8-DRAFT.txt")
    parser.add_argument("--notes", type=Path, default=HERE)
    parser.add_argument("--expect", type=int)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
            return 0
        paths = {"1.4": ROOT / "LICENSES/ACD-1.4.txt", "1.8": args.trial}
        current = {v: fingerprints(path.read_text(encoding="utf-8"), v) for v, path in paths.items()}
        return report(args.notes, current, args.expect)
    except (OSError, ValueError) as error:
        print(f"incomplete: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
