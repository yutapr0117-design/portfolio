"""Verify MX17 reviewer questions. OpenAI Codex, internal agenda 137.

python3 -I -B check_mx17_questions.py [--complete] [--ledger FILE] [--trial FILE]
Read only. Checks coverage and citations, never a legal answer.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REV = "bd26ebe1ec85d2e3a63aaf524df518f58ede6129"
TRIAL = "TRIAL-1.7-FULL-TEXT.md"
LEDGER = "ACD-1.6.known-limits.md"
URL = "https://github.com/yutapr0117-design/portfolio/blob/" + REV + "/"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def scan(ledger, trial, docs, complete=False):
    start = ledger.index("## 3. Left because the law decides")
    questions = {}
    for number, row in enumerate(ledger[start + 1:], start + 2):
        if row.startswith("## "):
            break
        hit = re.match(r"^\d+\. .*?\b(LH-\d+)\)", row)
        if hit:
            require(hit[1] not in questions, "duplicate ledger row")
            questions[hit[1]] = number
    require(len(questions) == 27, "ledger group changed")
    require(docs, "no reviewer questions supplied")
    covered = set()
    for name, text in docs:
        def check(condition, reason):
            require(condition, f"{name}: {reason}")
        title = re.match(r"^# (MX17-\d{3})　(LH-\d+)　", text)
        check(title and title[1] == name, "identifier")
        lh = title[2]
        check(lh not in covered and lh in questions, "repeated or unknown ledger ID")
        covered.add(lh)
        link = f"[{lh}]({URL}LICENSES/{LEDGER}?plain=1#L{questions[lh]})"
        check(link in text, "ledger location")
        refs = re.findall(r"\[§(\d+\.\d+)\]\(([^)]+)\?plain=1#L(\d+)-L(\d+)\)", text)
        check(len(refs) == 2 and refs[0][0] != refs[1][0], "two section links")
        quote = re.findall(r"^\*\*Text to test\*\*　“(.+)”$", text, re.M)
        check(len(quote) == 1, "quoted text")
        for index, (section, path, lo, hi) in enumerate(refs):
            check(path == URL + "docs/architecture/acd-1.7-trials/" + TRIAL, "revision")
            lo, hi = int(lo), int(hi)
            check(0 < lo <= hi <= len(trial), "line bounds")
            lines = trial[lo - 1:hi]
            check(lines[0].startswith("  " + section + " "), "wrong heading")
            check(not any(re.match(r"^  \d+\.\d+ +", s) for s in lines[1:]), "extra section")
            check(hi == len(trial) or not trial[hi].strip(), "partial last paragraph")
            if index == 0:
                check(quote[0] in " ".join(" ".join(lines).split()), "quotation changed")
        for heading in ("Facts to compare", "Question", "What would resolve it", "Drafting consequence"):
            check(text.count("\n## " + heading + "\n\n") == 1, "missing or repeated " + heading)
    missing = sorted(set(questions) - covered)
    if complete:
        require(not missing, "uncovered records: " + ", ".join(missing))
    return len(covered), missing


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ledger", type=Path, default=ROOT.parents[2] / "LICENSES" / LEDGER)
    p.add_argument("--trial", type=Path, default=ROOT / TRIAL)
    p.add_argument("--complete", action="store_true")
    p.add_argument("files", nargs="*", type=Path)
    args = p.parse_args()
    files = args.files or sorted((ROOT / "review-questions").glob("MX17-*.md"))
    try:
        count, missing = scan(args.ledger.read_text(encoding="utf-8").splitlines(),
                              args.trial.read_text(encoding="utf-8").splitlines(),
                              [(f.stem, f.read_text(encoding="utf-8")) for f in files],
                              args.complete)
    except (ValueError, OSError) as exc:
        p.error(str(exc))
    print(f"{count}/27 checked. Missing: {', '.join(missing) or 'none'}")


if __name__ == "__main__":
    main()
