"""Read ACD-1.4 OSD evidence as clause pairs, without copying submission prose.

Usage from repository root: python3 PATH_TO_THIS_FILE
Only checks the local 1.4 evidence, never approves a submission.
OpenAI Codex (ChatGPT) · AI-generated
"""
import re
from pathlib import Path

# An affirmative permission and an independent scope check for each item.
ANCHORS = {
    3: (("4.2", "adaptation"), ("4.5", "any terms You choose"), ("16.3", "anyone")),
    5: (("4.3", "persons, groups"), ("1.6", "person or entity")),
    6: (("4.3", "field of use"), ("6.1", "Computational Use")),
    9: (("10.1", "capacity as a Dedicator"), ("4.5", "collection containing it")),
}


def evidence(text):
    parts = text.split("\n" + "-" * 80 + "\n")
    if len(parts) != 2 or "Short identifier: ACD-1.4" not in parts[1].splitlines():
        raise ValueError("wrong source")
    terms = parts[1]
    if terms.count("\nEND OF TERMS") != 1:
        raise ValueError("unclear ending")
    terms = terms.partition("\nEND OF TERMS")[0]
    for item, checks in ANCHORS.items():
        for clause, phrase in checks:
            start = r"^  " + re.escape(clause) + r" +"
            end = r"(?=^  \d+\.\d+ |^\d+\. [A-Z]|\Z)"
            hits = re.findall(start + "(.*?)" + end, terms, re.M | re.S)
            if len(hits) != 1 or phrase not in " ".join(hits[0].split()):
                raise ValueError(f"OSD {item}: review §{clause} for {phrase!r}")
            yield f"OSD {item} / §{clause}\n" + " ".join(hits[0].split())


if __name__ == "__main__":
    raw = Path("LICENSES/ACD-1.4.txt").read_text(encoding="utf-8")
    print("\n\n".join(evidence(raw)))
