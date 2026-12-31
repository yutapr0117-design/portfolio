"""Build an internal 1.8 objection table on stdout. Never edits the 1.4 map.

Run with Python 3.9+ from any directory. With no arguments, read all sibling
O*.md files. Explicit file paths select a subset. A partial table is expected.
Each card stands alone. Its fingerprint covers the old row, the two sets of
numbered clauses and the proposed reading, ignoring whitespace only. Re-read
a changed source before recalculating the fingerprint with evidence_digest().
This checks provenance and clause references, not legal conclusions.
"""
import hashlib
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MAP = ROOT / "LICENSES/ACD-1.0.objection-map.md"
BASE = ROOT / "LICENSES/ACD-1.4.txt"
TRIAL = HERE.parent / "ACD-1.8-DRAFT.txt"


def unique(items, label):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"duplicate {label} {key}")
        result[key] = value
    return result


def sources():
    rows = re.findall(r"^(\| (O\d+) \| .+\|)$", MAP.read_text(encoding="utf-8"), re.M)
    return (unique(((key, line) for line, key in rows), "row"),
            clauses(BASE), clauses(TRIAL))


def clauses(path):
    raw = path.read_text(encoding="utf-8")
    _, rule, body = raw.partition("\n" + "-" * 80 + "\n")
    if not rule or "END OF TERMS" not in body:
        raise ValueError(f"missing text boundary in {path}")
    parts = re.split(r"(?m)^(?=  \d+\.\d+ +|\d+\. [A-Z]|END OF TERMS)", body)
    return unique(((p.split()[0], p) for p in parts if re.match(r"  \d+\.\d+ ", p)), path)


def evidence_digest(row, old, new, content):
    material = [row, *old, *new, content]
    normalized = "\n".join(" ".join(part.split()) for part in material)
    return hashlib.sha256(normalized.encode()).hexdigest()


def read_card(path, src):
    rows, base, trial = src
    text = path.read_text(encoding="utf-8")
    content, sep, tail = text.partition("\n<!-- evidence-sha256 ")
    if not sep or not re.fullmatch(r"[0-9a-f]{64} -->\n?", tail):
        raise ValueError("missing or malformed evidence digest")
    head = re.fullmatch(r"# (O\d+) — (.+)", content.splitlines()[0])
    if not head or head[1] != path.stem:
        raise ValueError("filename and objection must agree")
    key, subject = head.groups()
    answers = re.findall(r"^## Trial reading\n\n([^\n]+)\n", content, re.M)
    if len(answers) != 1 or "|" in answers[0] or "|" in subject:
        raise ValueError("expected one table-safe reading")
    groups = re.findall(r"^- (1\.[48]) · (.+)$", content, re.M)
    if [v for v, _ in groups] != ["1.4", "1.8"]:
        raise ValueError("expected evidence for both texts")
    ids = [re.findall(r"\[§(\d+\.\d+)\]", line) for _, line in groups]
    if any(not seq or len(seq) != len(set(seq)) for seq in ids):
        raise ValueError("missing or repeated clause")
    cited = set(re.findall(r"§(\d+\.\d+)", answers[0]))
    if not cited or cited.difference(ids[1]):
        raise ValueError("trial citation lacks trial evidence")
    expected = evidence_digest(rows[key], [base[x] for x in ids[0]],
                               [trial[x] for x in ids[1]], content)
    if expected != tail[:64]:
        raise ValueError("changed source or reading, recheck the merits")
    return key, (subject, answers[0])


def main(paths):
    if not paths:
        raise ValueError("no objection cards")
    src = sources()
    entries = []
    for path in paths:
        try:
            entries.append(read_card(path, src))
        except (ValueError, KeyError, IndexError) as exc:
            raise ValueError(f"{path.name}: {exc}") from exc
    cards = unique(entries, "objection")
    print("# ACD 1.8 trial readings\n")
    print(f"Internal working subset of {len(cards)} of {len(src[0])} map rows. "
          "The submission target remains 1.4. See each card for limits.\n")
    print("| Map | Question | Trial reading |\n| --- | --- | --- |")
    for key in sorted(cards, key=lambda k: int(k[1:])):
        subject, answer = cards[key]
        print(f"| [{key}]({key}.md) | {subject} | {answer} |")


if __name__ == "__main__":
    try:
        main([Path(arg) for arg in sys.argv[1:]] or sorted(HERE.glob("O*.md")))
    except (ValueError, OSError) as error:
        sys.exit(str(error))
