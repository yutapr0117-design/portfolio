"""Compare the ACD-1.4 XML prose to the frozen text independently of the generator.

Run from the repository root with Python 3. No file is written.
This tests the known 1.4 projection, not SPDX matching rules or legal effect.
OpenAI Codex (ChatGPT) · AI-generated
"""
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

NS = "{http://www.spdx.org/license}"
VERSION = "ACD-1.4"
LABEL = "Short identifier: " + VERSION


def tokens(text, xml):
    pieces = text.split("\n" + "-" * 80 + "\n")
    if len(pieces) != 2:
        raise ValueError("expected one status boundary")
    rows = [line.strip() for line in pieces[1].splitlines() if line.strip()]
    if rows[:3] != ["Autonomous Commons Dedication", "Version 1.4", LABEL]:
        raise ValueError("unexpected source title, version or identifier")
    root = ET.fromstring(xml)
    licences = root.findall(NS + "license")
    if len(licences) != 1 or licences[0].get("licenseId") != VERSION:
        raise ValueError("expected the single corresponding licence")
    blocks = licences[0].findall(NS + "text")
    if len(blocks) != 1:
        raise ValueError("expected one XML text block")
    # Omit exactly the third header row. Preserve later mentions of the ID.
    expected = " ".join(rows[:2] + rows[3:]).split()
    actual = " ".join(blocks[0].itertext()).split()
    if expected != actual:
        first = next((i for i, (a, b) in enumerate(zip(expected, actual))
                      if a != b), min(len(expected), len(actual)))
        raise ValueError(f"token {first + 1}: expected {expected[first:first+3]!r}, "
                         f"got {actual[first:first+3]!r}")
    return len(actual)


def main():
    src = Path("LICENSES/ACD-1.4.txt").read_text(encoding="utf-8")
    xml = Path("LICENSES/ACD-1.4.spdx.xml").read_text(encoding="utf-8")
    print("XML text tokens matching the projection:", tokens(src, xml))
    for label, broken in (
        ("lost negation", xml.replace("no condition", "a condition")),
        ("lost ending", xml.replace("END OF TERMS", "")),
        ("wrong ID", xml.replace('licenseId="ACD-1.4"', 'licenseId="ACD-1.0"')),
    ):
        try:
            tokens(src, broken)
        except ValueError:
            continue
        sys.exit("negative control failed: " + label)
    print("3 negative controls rejected")


if __name__ == "__main__":
    main()
