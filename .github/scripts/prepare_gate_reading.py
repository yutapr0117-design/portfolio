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
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import submission_target_version  # noqa: E402
from _lib_gate_pin import PIN, RESULT, _block, _sha, gate_file, pin_problems  # noqa: E402
from moved_clauses import RULE, ROOT, working_draft  # noqa: E402


def below_rule(text: str) -> str:
    """区切り線 (80 個の -) の後の本文 (区切り線が無ければ全文)。印の body-sha256 と同じ切り方。"""
    return text.split("\n" + RULE + "\n", 1)[-1]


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


READING_FILES = ("previous.txt", "candidate.txt", "listed-changes.txt")


def publish_reading_directory(out: Path, files: dict[str, str]) -> None:
    """同じ filesystem の一時 dir で3点を完成させ、最後に dir 全体を指定先へ置く。

    書込み/rename が失敗したら指定先には一部だけの資料を残さない。空でない
    指定先は置換しない。成功後の変更や電源断に対する永続化は保証しない。
    """
    if set(files) != set(READING_FILES):
        raise ValueError("読み資料は previous / candidate / listed-changes の3点が必要")
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise FileExistsError(f"{out} が空の dir ではない")
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=f".{out.name}-preparing-", dir=out.parent) as temporary:
        stage = Path(temporary) / "ready"
        stage.mkdir()
        for name in READING_FILES:
            (stage / name).write_text(files[name], encoding="utf-8")
        # os.replace と同じ保証。非空 dir への競合は失敗し、相手の file を消さない。
        stage.replace(out)


def publication_selftest() -> int:
    """実ゲートの内容を使わず、合成3文字列で成功と途中失敗を検証する。"""
    from unittest.mock import patch
    files = dict(zip(READING_FILES, ("old\n", "new\n", "delta\n")))
    write_text = Path.write_text
    passed = 0
    for existing in (False, True):
        for failure in (None, *READING_FILES, "rename"):
            with tempfile.TemporaryDirectory() as temporary:
                out = Path(temporary) / "reading"
                if existing:
                    out.mkdir()
                observations = []

                def write(path, text, *args, **kwargs):
                    observations.append(sorted(p.name for p in out.iterdir()) if out.exists() else [])
                    if path.name == failure:
                        raise OSError("synthetic write failure")
                    return write_text(path, text, *args, **kwargs)

                try:
                    with patch.object(Path, "write_text", write):
                        if failure == "rename":
                            with patch.object(Path, "replace", side_effect=OSError("synthetic rename failure")):
                                publish_reading_directory(out, files)
                        else:
                            publish_reading_directory(out, files)
                    assert failure is None
                except OSError:
                    assert failure is not None
                assert all(not seen for seen in observations), "partial output became visible"
                if failure is None:
                    assert {p.name: p.read_text(encoding="utf-8") for p in out.iterdir()} == files
                else:
                    assert out.exists() == existing and (not existing or not any(out.iterdir()))
                assert sorted(p.name for p in Path(temporary).iterdir()) == (["reading"] if out.exists() else [])
                passed += 1
    with tempfile.TemporaryDirectory() as temporary:
        out = Path(temporary) / "reading"
        out.mkdir()
        (out / "keep.txt").write_text("keep", encoding="utf-8")
        try:
            publish_reading_directory(out, files)
        except FileExistsError:
            assert {p.name: p.read_text() for p in out.iterdir()} == {"keep.txt": "keep"}
        else:
            raise AssertionError("nonempty output was replaced")
        passed += 1
    print(f"self-test: {passed} passed; 0 failed")
    return 0


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv or not argv:
        print(__doc__)
        return 0 if argv else 2
    if argv == ["--self-test-publication"]:
        return publication_selftest()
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
    prev_v = submission_target_version(ROOT / "LICENSES")
    prev = ROOT / "LICENSES" / f"ACD-{prev_v}.txt"
    changes = ROOT / "LICENSES" / f"CHANGES-ACD-{v}.txt"
    files = {"previous.txt": below_rule(prev.read_text(encoding="utf-8")),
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
              f"listed-changes = {changes.name}・印と一致)。--out <空の dir> で書く")
        return 0
    if "--out" not in argv or argv.index("--out") + 1 >= len(argv):
        print("STOP: --out <空の dir> が要る")
        return 2
    out = Path(argv[argv.index("--out") + 1]).expanduser().resolve()
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        print(f"STOP: {out} が空でない (読み手の dir には 3 つの file だけを置く)")
        return 1
    if ROOT in out.parents or out == ROOT:
        print(f"STOP: {out} はリポジトリの中 (読み手が他の file を開ける)")
        return 1
    try:
        publish_reading_directory(out, files)
    except (OSError, ValueError) as exc:
        print(f"STOP: 読み資料を完成した dir として置けない: {exc}", file=sys.stderr)
        return 1
    for name, body in files.items():
        print(f"書いた: {out / name}  sha256 {hashlib.sha256(body.encode()).hexdigest()}")
    for seat, text in prompts(ctx["text"], str(out)).items():
        print(f"\n===== 指示文 {seat}（<DIR> を置き換えた・この文だけを渡す） =====\n{text}")
    print("\n読みを始める前に、始める時刻を 4 人へ送る (GATE.md の手順)。結果は GATE-RESULT に 1 度で書く。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
