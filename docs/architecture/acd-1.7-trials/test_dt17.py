"""Exercise check_dt17.py against actual decision tables. 作成: OpenAI Codex.

python3 -I -B test_dt17.py [--checker FILE] [--trial FILE] [--tables DIR]
Only use the reviewed check_dt17.py from DT17-120. No edits to any inputs.
"""
import argparse
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def require(ok, label):
    if not ok:
        raise RuntimeError(label)


def reject(action, reason, label):
    try:
        action()
    except ValueError as err:
        require(reason in str(err), f"{label} unexpected diagnostic {err}")
    else:
        raise RuntimeError(f"{label} was accepted")


def mutations(text):
    row = re.search(r"^\| \x60[01]+\x60 \| [01] \| [01] \|$", text, re.M)[0]
    pair = re.search(r"A \x60([01]+) ↔ ([01]+)\x60", text)
    p, q = pair.groups()
    two = q[0] + str(1-int(q[1])) + q[2:]
    label = re.search(r"\[§(\d+\.\d+) L", text)[0]
    head = re.search(r"^試読 \x60([^\x60]+)\x60 ／ 対照 \x60([^\x60]+)\x60$", text, re.M)
    bit = row.index(" | ") + 3
    flipped = row[:bit] + str(1-int(row[bit])) + row[bit+1:]
    return [
        (text.replace(row, "", 1), "truth table"),
        (text.replace(row, row + "\n" + row, 1), "truth table"),
        (text.replace(row, flipped, 1), "truth table"),
        (text.replace("?plain=1", "?plain=0", 1), "pin or range"),
        (text.replace(label, "[§0.0 L", 1), "references"),
        (text.replace("**B**", "**A**", 1), "conditions"),
        (text.replace(head[0], "試読 \x60Z\x60 ／ 対照 \x60A\x60"), "invalid term"),
        (text.replace(head[0], "試読 \x60AA\x60 ／ 対照 \x60A\x60"), "repeated condition"),
        (text.replace("**読みが分かれる入力**　", "**読みが分かれる入力**　x"), "contrast"),
        (text.replace(pair[0], f"A \x60{p} ↔ {two}\x60"), "changes another condition"),
        (text.replace(pair[0], f"A \x60{p} ↔ {q}0\x60"), "pair input"),
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checker", type=Path, default=ROOT / "check_dt17.py")
    parser.add_argument("--trial", type=Path, default=ROOT / "TRIAL-1.7-FULL-TEXT.md")
    parser.add_argument("--tables", type=Path, default=ROOT / "decision-tables")
    opts = parser.parse_args()
    spec = importlib.util.spec_from_file_location("dt17", opts.checker)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    raw = opts.trial.read_bytes()
    source = mod.trial_map(raw)
    reject(lambda: mod.trial_map(raw + b"\n"), "trial drift", "extra newline")
    tables = sorted(opts.tables.glob("DT17-*.md"))
    require(tables, "no tables")
    rejected = 0
    for path in tables:
        text = path.read_text(encoding="utf-8")
        mod.audit(path.name, text, source)
        for changed, reason in mutations(text):
            require(changed != text, path.name + " ineffective mutation")
            reject(lambda: mod.audit(path.name, changed, source), reason, path.name)
            rejected += 1
    print(f"originals={len(tables)} rejected_edits={rejected} rejected_trial_drift=1")


if __name__ == "__main__":
    main()
