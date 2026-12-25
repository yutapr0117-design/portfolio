"""Produce four anonymous readings for one MX17 case, or a separate key.

OpenAI Codex. Internal agenda 137 experiment. Do not give to gate readers.
Show the two sections with the unchanged context of the pinned trial at hand.
python3 -I -B render_paired_readings.py paired-cuts/MX17-001.md --seed 6
The same invocation with --key reveals the allocation and discussion notes.
"""
import argparse
import hashlib
import itertools
import json
import re
from pathlib import Path

BASE = Path(__file__).with_name("TRIAL-1.7-FULL-TEXT.md")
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


LABELS = ("原文", "Aのみ", "Bのみ", "AとB")


def worksheet(source, case, seed, key):
    text = source.split("```text\n", 1)[1].split("```", 1)[0]
    text = archived_text(text)
    match = re.findall(r"^edits = (.+)$", case, re.M)
    if len(match) != 1:
        raise ValueError("expected one pair in JSON")
    edits = json.loads(match[0])
    if len(edits) != 2 or edits[0][0] == edits[1][0]:
        raise ValueError("need two different sections")
    content = []
    block = re.split(r"(?m)^(?=  \d+\.\d+ +|\d+\. [A-Z]|END OF TERMS)", text)
    for number, old, new in edits:
        # Use section headings, not paragraphs, for tables and subclauses.
        hits = [s for s in block if s.startswith("  " + number + " ")]
        if len(hits) != 1:
            raise ValueError("section missing or repeated " + number)
        original = " ".join(hits[0].split())
        if not old or original.count(old) != 1:
            raise ValueError("source phrase changed in " + number)
        variant = " ".join(original.replace(old, new).split())
        if len(variant.split()) >= len(original.split()):
            raise ValueError("not a cut in " + number)
        content.append((original, variant))
    order = list(itertools.permutations(range(4)))[seed % 24]
    case_id = re.findall(r"^# (MX17-\d{3})　", case)[0]
    out = [f"# {case_id} / {seed}　内部の読解実験", "8dd07011f8c8（5,197語）の仮編集。適用・提出・正式な門の判定には使わない。"]
    if key:
        out.append("## 配置と検討用の仮説")
        out.extend(f"{i} → {LABELS[mask]}" for i, mask in enumerate(order, 1))
        out.append(case.split("| --- | --- |\n", 1)[1].split("\n## 再現", 1)[0].strip())
    else:
        out.append(case.split("\n\n")[1])
        out.append("版ごとに結論、根拠の語、追加で必要な事実を記録する。他の条は共通の試案を参照する。")
        for i, mask in enumerate(order, 1):
            out.append(f"## {i}")
            out.extend("> " + pair[(mask >> bit) & 1].replace("<", "&lt;") for bit, pair in enumerate(content))
            out.append("判断　＿＿＿　根拠　＿＿＿　不足する事実　＿＿＿")
    return "\n\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path)
    parser.add_argument("--seed", required=True, type=int)
    parser.add_argument("--key", action="store_true")
    args = parser.parse_args()
    try:
        print(worksheet(BASE.read_text(encoding="utf-8"), args.case.read_text(encoding="utf-8"),
                        args.seed, args.key))
    except (IndexError, OSError, TypeError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
