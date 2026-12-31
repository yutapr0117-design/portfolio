#!/usr/bin/env python3
"""Check the passages used by the review notes against a local checkout.

    python3 docs/architecture/acd-1.8-trials/review-deltas/check.py
    python3 docs/architecture/acd-1.8-trials/review-deltas/check.py --self-test

No network or writes. Exit 0 means the recorded passages still match.
It says nothing about unlisted passages, correct interpretation or approval.
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FILES = {"1.4": "LICENSES/ACD-1.4.txt",
         "1.8": "docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt"}
BASE = "https://github.com/yutapr0117-design/portfolio/blob/"
ROW = re.compile(r"\| \[(1\.[48]) §(\d+\.\d+)\]\(([^)]+)\) \| `([^`]+)` \| `([0-9a-f]{16})` \|")
META = re.compile(r"^<!-- evidence ([0-9a-f]{40}) ([1-9][0-9]*) -->$", re.M)


def stamp(passage: str) -> str:
    return hashlib.sha256(passage.encode("utf-8")).hexdigest()[:16]


def extract(text: str, version: str) -> dict[str, tuple[str, str]]:
    """Keep lettered paragraphs. Exclude file headers and section titles."""
    if text.splitlines().count("-" * 80) != 1:
        raise ValueError("missing or repeated separator")
    lines = text.splitlines()
    cut = lines.index("-" * 80)
    if [s.strip() for s in lines[cut+1:] if s.strip().startswith("Version ")] != ["Version " + version]:
        raise ValueError("wrong edition")
    if lines[-1] != "END OF TERMS":
        raise ValueError("missing end marker")
    result = {}
    for i, line in enumerate(lines[cut+1:], cut+1):
        match = re.match(r"^  (\d+\.\d+) ", line)
        if not match:
            continue
        key = match[1]
        if key in result:
            raise ValueError(f"duplicate §{key}")
        j = i + 1
        while j < len(lines) and not re.match(r"^(?:  \d+\.\d+ |\S)", lines[j]):
            j += 1
        while not lines[j-1].strip():
            j -= 1
        result[key] = (" ".join(" ".join(lines[i:j]).split()), f"#L{i+1}-L{j}")
    if not result:
        raise ValueError("no clauses")
    return result


def inspect(note: str, books: dict) -> list[str]:
    meta = META.findall(note)
    rows = [line for line in note.splitlines() if line.startswith("| [")]
    if len(meta) != 1 or len(rows) != int(meta[0][1]):
        return ["evidence count or source marker changed"]
    seen, errors = set(), []
    for line in rows:
        match = ROW.fullmatch(line)
        if not match:
            errors.append("malformed evidence row")
            continue
        v, key, url, phrase, digest = match.groups()
        where = f"{v} §{key}"
        if (v, key) in seen:
            errors.append(where + " repeated")
        seen.add((v, key))
        if key not in books[v]:
            errors.append(where + " missing")
            continue
        body, span = books[v][key]
        if phrase not in body:
            errors.append(where + " excerpt absent")
        if stamp(body) != digest:
            errors.append(where + " wording changed")
        if url != BASE + meta[0][0] + "/" + FILES[v] + span:
            errors.append(where + " check link or shifted lines")
    if {v for v, _ in seen} != set(FILES):
        errors.append("comparison requires both editions")
    return errors


def self_test() -> int:
    books = {}
    fake = "0" * 40
    lines = [f"<!-- evidence {fake} 2 -->"]
    for v, path in FILES.items():
        sample = "-" * 80 + f"\nVersion {v}\n  1.1  use\n       (a) freely\nEND OF TERMS\n"
        books[v] = extract(sample, v)
        label = f"[{v} §1.1]({BASE}{fake}/{path}#L3-L4)"
        lines.append(f"| {label} | `use` | `{stamp('1.1 use (a) freely')}` |")
    note = "\n".join(lines)
    if inspect(note, books):
        return 1
    bad = [note.replace("`use`", "`sell`"), note.replace("#L3", "#L4"),
           lines[0] + "\n" + lines[1], note.replace(lines[1], lines[2]),
           note.replace("1.8 §1.1", "1.8 §9.9"), note.replace(" | `", " | ")]
    if any(not inspect(item, books) for item in bad):
        return 1
    books["1.8"]["1.1"] = ("1.1 use (a) with consent", "#L3-L4")
    if inspect(note, books) != ["1.8 §1.1 wording changed"]:
        return 1
    print("8 evidence checks passed")
    return 0


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    if sys.argv[1:]:
        return 2
    try:
        books = {v: extract((ROOT / path).read_text(encoding="utf-8"), v)
                 for v, path in FILES.items()}
        notes = sorted(HERE.glob("[0-9][0-9]-*.md"))
        if not notes:
            raise ValueError("no review notes")
        bad = 0
        for path in notes:
            errors = inspect(path.read_text(encoding="utf-8"), books)
            if errors:
                bad += 1
                print(path.name, *errors, sep=" / ")
        print(f"{len(notes)} notes checked, {bad} need another reading")
        return int(bool(bad))
    except (ValueError, OSError) as error:
        print(error, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
