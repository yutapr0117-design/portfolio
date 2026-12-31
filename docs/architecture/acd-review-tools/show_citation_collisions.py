"""Expose ACD-1.4 machine fields that would silently change meaning at a trial swap.

Usage from the repository root: python3 PATH_TO_THIS_FILE
A reading queue, not a mapping of legal equivalence. OpenAI Codex (ChatGPT) · AI-generated
"""
import json
import re
from pathlib import Path

SOURCE = Path("LICENSES/ACD-1.4.machine.json")
TRIAL = Path("docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt")


def headings(text):
    parts = text.split("\n" + "-" * 80 + "\n")
    if len(parts) != 2 or parts[1].splitlines().count("END OF TERMS") != 1:
        raise ValueError("ambiguous terms")
    body, _, tail = parts[1].partition("\nEND OF TERMS")
    if tail.strip():
        raise ValueError("unreviewed trailer")
    result = {}
    for number, start in re.findall(r"^  ([0-9]+\.[0-9]+) +(\S.*)$", body, re.M):
        if number in result:
            raise ValueError("duplicate heading " + number)
        result[number] = start
    if not result:
        raise ValueError("no headings")
    return result


def citations(obj, path=""):
    if isinstance(obj, dict):
        if "clause" in obj:
            yield path, obj["clause"]
        for k, v in obj.items():
            yield from citations(v, path + "/" + k)
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            yield from citations(item, f"{path}/{i}")


def main():
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    old = headings(Path("LICENSES/ACD-1.4.txt").read_text(encoding="utf-8"))
    trial = TRIAL.read_text(encoding="utf-8")
    if "Short identifier: Autonomous-Commons-Dedication-1.8" not in trial.splitlines():
        raise ValueError("wrong trial version")
    new = headings(trial)
    fields = list(citations(data))
    if data.get("version") != "1.4" or not fields:
        raise ValueError("unexpected source")
    retained = 0
    for path, ref in fields:
        if ref not in old:
            raise ValueError(f"unknown old clause {ref} at {path}")
        retained += int(ref in new)
        print(f"{path} §{ref}\n  1.4 {old[ref]}\n  1.8 {new.get(ref, '[missing]')}")
    print(f"fields={len(fields)} same-number={retained} absent={len(fields)-retained}")


if __name__ == "__main__":
    main()
