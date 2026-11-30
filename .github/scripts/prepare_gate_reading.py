#!/usr/bin/env python3
"""prepare_gate_reading.py — 出す版を替える前の門 (ACD-N.M-GATE.md) の読みに渡す dir を、固定の印と照らしてから作る (2026-11-29・d7)。

**なぜ在るか**: 門の読みは 1 回だけで、1 文字でも読み手に届けば 1 回と数える (GATE.md・議題 29 / 31 / 38)。読み手に渡す dir には
previous.txt (出している版の本文)・candidate.txt (草案の本文)・listed-changes.txt (CHANGES の写し) の 3 つだけを置く決まりだが、
これまで dir は手で作っていた。区切り線より上の冒頭を含めた・別の版の file を置いた・4 つ目の file が紛れた、のどれでも、
取り返しのつかない 1 回を、固定した物と違う物の読みで使い切る。この道具は、固定の印 (GATE-PIN) の sha と照らしてから書く。

**しないこと**: 読み手 (agent) を起動しない。予行の読みの選択肢は作らない (予行でも読み手に届けば 1 回に数えうる)。
結果 (GATE-RESULT) を書かない (統合が数・日・models を 1 度で書く)。

使い方:
    python3 .github/scripts/prepare_gate_reading.py --check            # 何も書かず、いま読める状態かだけを言う
    python3 .github/scripts/prepare_gate_reading.py --out <空の dir>    # 3 つの file を書き、A / B の指示文を <DIR> を置き換えて出す
    python3 .github/scripts/prepare_gate_reading.py --out <空の dir> --as-of 2026-12-04   # 書く部分だけの確かめ (渡さない)

止まる (rc=1) とき: GATE.md が無い・結果が既に在る (読みは 1 回だけ)・印が崩れている (Check 504 の pin_problems)・固定から
days 日たっていない・書いた候補と一覧の sha が印と違う・--out の dir が空でない。
"""
from __future__ import annotations

import datetime
import hashlib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import submission_target_version  # noqa: E402
from _lib_gate_pin import PIN, RESULT, _block, _sha, gate_file, pin_problems  # noqa: E402
from moved_clauses import RULE, ROOT, working_draft  # noqa: E402
from submission_gate import frozen_text_problems  # noqa: E402


def below_rule(text: str) -> str:
    """区切り線 (80 個の -) の後の本文 (区切り線が無ければ全文)。印の body-sha256 と同じ切り方。"""
    return text.split("\n" + RULE + "\n", 1)[-1]


def previous_body(licenses: Path) -> tuple[str, str]:
    """比較元も凍結記録に当てる。候補と一覧の pin だけでは previous.txt の変更を検出できない。"""
    submission = (licenses / "ACD-1.0.submission.md").read_text(encoding="utf-8")
    targets = re.findall(r"<!--\s*SUBMISSION-TARGET:\s*ACD-(\d+\.\d+)\s*-->", submission)
    if len(targets) != 1 or len(re.findall(r"<!--\s*SUBMISSION-TARGET\b", submission)) != 1:
        raise ValueError("比較元の SUBMISSION-TARGET が一意に定まらない (1.0 への代替は使わない)")
    version = submission_target_version(licenses)
    frozen = (licenses / "FROZEN.md").read_text(encoding="utf-8")
    bad = frozen_text_problems(f"ACD-{version}", frozen, licenses)
    if bad:
        raise ValueError("比較元: " + "; ".join(bad))
    text = (licenses / f"ACD-{version}.txt").read_text(encoding="utf-8")
    if "\n" + RULE + "\n" not in text or not below_rule(text).strip():
        raise ValueError(f"比較元 ACD-{version} に区切り線か本文が無い")
    return version, below_rule(text)


def problems(v: str, today: datetime.date) -> tuple[list[str], dict | None]:
    f = gate_file(v)
    if not f.exists():
        return [f"{f.name} が無い (門を置いていない版)"], None
    t = f.read_text(encoding="utf-8")
    p, r = PIN.search(t), RESULT.search(t)
    bad = list(pin_problems(v) or [])
    if not p:
        return bad + ["固定の印 (GATE-PIN) が無い"], None
    if r and r["date"]:
        bad.append(f"読みの結果が既に在る (date={r['date']})。読みは 1 回だけなので、もう一度は作らない")
    left = (datetime.date.fromisoformat(p["since"]) + datetime.timedelta(days=int(p["days"])) - today).days
    if left > 0:
        bad.append(f"固定 ({p['since']}) から {p['days']} 日のうち、あと {left} 日残っている (UTC の日付で数える)")
    return bad, {"pin": p, "text": t}


def prompts(gate_text: str, out: str) -> dict[str, str]:
    """GATE-PROMPT の ### A と ### B の文を、<DIR> を置き換えて返す。"""
    blk = _block(gate_text, "GATE-PROMPT") or ""
    parts = re.split(r"(?m)^### ([AB])\s*$", blk)
    return {parts[i]: parts[i + 1].strip().replace("<DIR>", out) for i in range(1, len(parts) - 1, 2)}


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv or not argv:
        print(__doc__)
        return 0 if argv else 2
    d = working_draft()
    v = re.match(r"ACD-(\d+\.\d+)-DRAFT", d.name).group(1)
    today = datetime.datetime.now(datetime.timezone.utc).date()
    if "--as-of" in argv:  # 書く部分だけを前もって確かめるための日付 (読み手に渡さないこと・早く読んでも Check 504 が結果の日で止める)
        today = datetime.date.fromisoformat(argv[argv.index("--as-of") + 1])
        print(f"注意: --as-of {today} で判定している。書いた dir を読み手に渡さない (確かめ専用)")
    bad, ctx = problems(v, today)
    if bad:
        print("STOP: いまは読めない:\n  " + "\n  ".join(bad))
        return 1
    try:
        prev_v, previous = previous_body(ROOT / "LICENSES")
    except (OSError, UnicodeError, ValueError) as e:
        print(f"STOP: 比較元の凍結を確認できない: {e}")
        return 1
    changes = ROOT / "LICENSES" / f"CHANGES-ACD-{v}.txt"
    files = {"previous.txt": previous,
             "candidate.txt": below_rule(d.read_text(encoding="utf-8")),
             "listed-changes.txt": changes.read_text(encoding="utf-8")}
    pin = ctx["pin"]
    # 印と同じ計算 (_lib_gate_pin._sha = 空白を畳んだ sha256) で照らす。初版は一覧を生の sha で計算して、正しい一覧を「印と違う」と止めた
    got_body, got_changes = _sha(files["candidate.txt"]), _sha(files["listed-changes.txt"])
    mism = [f"{k}: 印 {want[:12]}… / 書く物 {got[:12]}…" for k, want, got in
            (("body", pin["body"], got_body), ("changes", pin["changes"], got_changes)) if want != got]
    if mism:
        print("STOP: 書く物が固定の印と違う (固定した物と別の物を読ませることになる):\n  " + "\n  ".join(mism))
        return 1
    if "--check" in argv:
        print(f"OK: ACD-{v} の門はいま読める (previous = ACD-{prev_v} の区切り線より下・candidate = {d.name} の区切り線より下・"
              f"listed-changes = {changes.name}・比較元は凍結 SHA、候補と一覧は印と一致)。--out <空の dir> で書く")
        return 0
    if "--out" not in argv or argv.index("--out") + 1 >= len(argv):
        print("STOP: --out <空の dir> が要る")
        return 2
    out = Path(argv[argv.index("--out") + 1]).expanduser().resolve()
    if out.exists() and any(out.iterdir()):
        print(f"STOP: {out} が空でない (読み手の dir には 3 つの file だけを置く)")
        return 1
    if ROOT in out.parents or out == ROOT:
        print(f"STOP: {out} はリポジトリの中 (読み手が他の file を開ける)")
        return 1
    out.mkdir(parents=True, exist_ok=True)
    for name, body in files.items():
        (out / name).write_text(body, encoding="utf-8")
        print(f"書いた: {out / name}  sha256 {hashlib.sha256(body.encode()).hexdigest()}")
    for seat, text in prompts(ctx["text"], str(out)).items():
        print(f"\n===== 指示文 {seat}（<DIR> を置き換えた・この文だけを渡す） =====\n{text}")
    print("\n読みを始める前に、始める時刻を 4 人へ送る (GATE.md の手順)。結果は GATE-RESULT に 1 度で書く。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
