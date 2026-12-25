"""Check MX17 fixtures against trial text, without running code from Markdown.

OpenAI Codex, unadopted comparison for agenda 137. Tests wording only.
Run with python3 -I -B .../check_paired_cuts.py [file.md ...].
"""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "TRIAL-1.7-FULL-TEXT.md"
PIN = "de9c4d9afb9cdcc79a3ca31e315931dffdc51e5437888471f9d0106fb30aeab0"
NEXT_PIN = "55b9b6011aa5ce38a9f90008d201d3f60a48339943cfbc960a810225bc79c96b"
BEFORE = "adopts such a notice as their signature to the fullest extent"
AFTER = "adopts such a notice as the Dedicator's signature, to the fullest extent"


def archived_text(raw):
    """Restore only the single documented change. Verify both full bodies."""
    def digest(t):
        return hashlib.sha256(" ".join(t.split()).encode()).hexdigest()

    if digest(raw) == NEXT_PIN:
        # Preserve the line indentation used to find section boundaries.
        match = re.compile(r"\s+".join(map(re.escape, AFTER.split())))
        raw, count = match.subn(BEFORE, raw)
        if count != 1:
            raise ValueError("expected one motion 9 signature change")
    if digest(raw) != PIN:
        raise ValueError("unknown body: use the trial at 8dd07011f8c8")
    return raw


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def flat(text):
    return " ".join(text.split())


def clauses(source):
    raw = source.split("```text\n", 1)[1].split("```", 1)[0]
    raw = archived_text(raw)
    result = {}
    for line in raw.splitlines():
        m = re.match(r"^  (\d+\.\d+) +", line)
        if m:
            key = m[1]
            require(key not in result, "duplicate section " + key)
            result[key] = flat(line)
        elif result and line.startswith("       "):
            result[key] = flat(result[key] + " " + line)
    require(len(result) == 55, "expected 55 sections")
    return result


def only(pattern, text):
    matches = re.findall(pattern, text, re.M)
    require(len(matches) == 1, "missing or repeated field " + pattern)
    return matches[0]


def check(path, sections):
    text = path.read_text(encoding="utf-8")
    case = only(r"^# (MX17-\d{3})　", text)
    require(case == path.stem, "case and path disagree")
    edits = json.loads(only(r"^edits = (.+)$", text))
    require(len(edits) == 2 and edits[0][0] != edits[1][0], "two sections required")
    sizes = json.loads(only(r"^assert sizes == (.+)$", text))
    delta = []
    for label, (number, before, after) in zip("AB", edits):
        clause = sections[number]
        require(before and clause.count(before) == 1, f"§{number}: ambiguous source")
        new = flat(clause.replace(before, after))
        change = len(new.split()) - len(clause.split())
        require(change < 0, "edit does not shorten")
        delta.append(change)
        description = only("^" + re.escape("- " + label + "　") + "(.+)$", text)
        expected = "の `" + before + "`" + (" を `" + after + "` に置換" if after else " を削除")
        require(description.endswith(expected + f"（{change}語）"), "description drift " + label)
        require(description.startswith(f"[§{number}]("), "section label drift " + label)
    a, b = delta
    require(sizes == [5197, 5197 + a, 5197 + b, 5197 + a + b], "bad word counts")
    for row in ("原文", "Aのみ", "Bのみ", f"AとB（{a+b}語）"):
        only(r"^\| " + re.escape(row) + r" \| (.+) \|$", text)
    return tuple(map(tuple, edits))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path)
    args = parser.parse_args()
    sections = clauses((ROOT / BASE).read_text(encoding="utf-8"))
    files = args.files or sorted((ROOT / "paired-cuts").glob("MX17-*.md"))
    if not files:
        parser.error("no MX17 files supplied or present")
    seen = set()
    for path in files:
        try:
            pair = frozenset(check(path, sections))
            require(pair not in seen, "duplicate pair")
            seen.add(pair)
        except (KeyError, ValueError, TypeError, IndexError, OSError) as exc:
            parser.error(f"{path}: {exc}")
    print(f"Trial 8dd07011f8c8 (5,197 words): {len(seen)} distinct pairs, descriptions and four counts checked")


if __name__ == "__main__":
    main()
