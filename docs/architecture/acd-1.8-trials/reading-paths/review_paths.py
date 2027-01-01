"""Compare the ACD working text with a second trial without trusting its version label.

Run this file with Python 3.9+ from a checkout, optionally with
--other /path/to/second/ACD-1.8-DRAFT.txt (e.g. the file from 5684b8d57c).
Use --section 2.3 for the full wording and --show to print affected reading notes.
No network or repository writes. No conclusion about legal effect or approval.

Each adjacent NN-name.md has one 'acd-path' JSON comment. The four rows name the
clauses relied on, their combined digest and a literal from the first clause.
The first two rows cover 1.4 and 1.7. The last two are alternative 1.8 readings.
The digests bind the complete paragraphs, including exceptions, modulo whitespace.
They detect drift, not authenticity. Read the linked snapshots before updating.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def read_sections(path, version):
    lines = path.read_text(encoding="utf-8").splitlines()
    bar = "-" * 80
    if lines.count(bar) != 1 or lines.count("END OF TERMS") != 1:
        raise ValueError(f"{path}: missing or repeated boundary")
    body = lines[lines.index(bar) + 1:lines.index("END OF TERMS")]
    if not any(line.strip() == "Version " + version for line in body):
        raise ValueError(f"{path}: expected {version}")
    sections = {}
    key = None
    for line in body:
        if re.match(r"^\d+\. [A-Z]", line):
            key = None
        match = re.match(r"^  (\d+\.\d+) +(.+)$", line)
        if match:
            key, line = match.groups()
            if key in sections:
                raise ValueError(f"{path}: duplicate {key}")
            sections[key] = []
        if key:
            sections[key].extend(line.split())
    if len(sections) != (80 if version == "1.4" else 55):
        raise ValueError(f"{path}: unexpected clause count, recheck numbering")
    return {k: " ".join(v) for k, v in sections.items()}


def digest(text, refs):
    material = "\n".join(k + " " + text[k] for k in refs)
    return hashlib.sha256(material.encode()).hexdigest()


def matches(text, row):
    refs, expected, phrase = row
    if not isinstance(refs, list) or not refs or len(set(refs)) != len(refs):
        raise ValueError("invalid clause list")
    if not phrase.strip() or not re.fullmatch("[0-9a-f]{64}", expected):
        raise ValueError("invalid reference")
    return digest(text, refs) == expected and phrase in text[refs[0]]


def identify(text, rows):
    return "/".join(name for name, row in zip(("main-snapshot", "PR22414"), rows)
                    if matches(text, row)) or "RECHECK"


def review(args):
    licences = ROOT / "LICENSES"
    baseline = read_sections(licences / "ACD-1.4.txt", "1.4")
    previous = read_sections(licences / "ACD-1.7-DRAFT.txt", "1.7")
    trial = read_sections(args.trial, "1.8")
    other = read_sections(args.other, "1.8") if args.other else None
    if list(previous) != list(trial) or (other and list(other) != list(trial)):
        raise ValueError("1.7/1.8 numbering or order changed")
    if args.section and args.section not in trial:
        raise ValueError("unknown trial section")
    for label, left, right in (("1.7 -> trial", previous, trial), ("trial -> other", trial, other)):
        if right:
            changed = [k for k in left if left[k] != right[k]]
            print(label, len(changed), "changed clauses", *changed)
    if args.section:
        for label, doc in (("1.7", previous), ("trial", trial), ("other", other)):
            if doc:
                print(label, args.section, doc[args.section])
    seen = set()
    stale = 0
    for path in sorted(HERE.glob("[0-9][0-9]-*.md")):
        note = path.read_text(encoding="utf-8")
        tags = re.findall(r"^<!-- acd-path (.+) -->$", note, re.M)
        if len(tags) != 1 or path.name[:2] in seen:
            raise ValueError(f"{path}: missing metadata or duplicate ID")
        seen.add(path.name[:2])
        old, prior, main, proposed = json.loads(tags[0])
        if prior[0] != main[0] or main[0] != proposed[0]:
            raise ValueError(f"{path}: compare the same clauses across drafts")
        states = []
        if not matches(baseline, old):
            states.append("1.4 RECHECK")
        if not matches(previous, prior):
            states.append("1.7 RECHECK")
        states.append("trial=" + identify(trial, [main, proposed]))
        if other:
            states.append("other=" + identify(other, [main, proposed]))
        fail = any("RECHECK" in s for s in states)
        stale += int(fail)
        if fail or not args.section or args.section in main[0]:
            print(path.name, *states)
            if args.show:
                print(note.split("<!-- acd-path ")[0].strip())
    print(len(seen), "notes checked,", stale, "need re-reading")
    if not seen:
        print("No notes installed. Only draft structure and differences were inspected.")
    return int(bool(stale))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trial", type=Path, default=HERE.parent / "ACD-1.8-DRAFT.txt")
    parser.add_argument("--other", type=Path)
    parser.add_argument("--section")
    parser.add_argument("--show", action="store_true")
    try:
        return review(parser.parse_args())
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print("Cannot compare:", exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
