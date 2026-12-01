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

import argparse
import datetime
import hashlib
import re
import sys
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


def parse_day(value: str) -> datetime.date:
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
            raise ValueError
        return datetime.date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("--as-of は実在する YYYY-MM-DD の日付を指定する") from exc


def main(argv: list[str]) -> int:
    if argv == ["--argument-self-test"]:
        rows = argument_selftest(ROOT)
        bad = [f"{r['script']}: {r['label']}" for r in rows if not r['correct']]
        print(f"argument-self-test: {len(rows) - len(bad)}/{len(rows)} passed" + (f" {bad}" if bad else ""))
        return 1 if bad else 0
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="書込まずに準備状態を確認する")
    mode.add_argument("--out", metavar="DIR", help="3ファイルを置く空の外部ディレクトリ")
    parser.add_argument("--as-of", type=parse_day, metavar="YYYY-MM-DD", help="書く部分の確認専用日付。読み手に渡さない")
    try:
        options = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code)
    d = working_draft()
    v = re.match(r"ACD-(\d+\.\d+)-DRAFT", d.name).group(1)
    today = options.as_of or datetime.datetime.now(datetime.timezone.utc).date()
    if options.as_of is not None:  # 書く部分だけの確認。正式な読みの時点を変更しない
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
    if options.check:
        print(f"OK: ACD-{v} の門はいま読める (previous = ACD-{prev_v} の区切り線より下・candidate = {d.name} の区切り線より下・"
              f"listed-changes = {changes.name}・印と一致)。--out <空の dir> で書く")
        return 0
    out = Path(options.out).expanduser().resolve()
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


def argument_selftest(repo: Path) -> list[dict]:
    """合成資料だけで実出力・実書換えを試し、未知の引数で何も書かないことを照らす。"""
    import shutil
    import subprocess
    import tempfile
    gate_cases = [
        ('check', ['--check'], 0, False),
        ('out', ['--out', '{out}'], 0, True),
        ('out dry-run', ['--out', '{out}', '--dry-run'], 2, False),
        ('dry-run out', ['--dry-run', '--out', '{out}'], 2, False),
        ('out typo', ['--out', '{out}', '--chek'], 2, False),
        ('out extra', ['--out', '{out}', 'unexpected.txt'], 2, False),
        ('out check', ['--out', '{out}', '--check'], 2, False),
        ('check out', ['--check', '--out', '{out}'], 2, False),
        ('bad as-of', ['--out', '{out}', '--as-of', '2026-02-30'], 2, False),
        ('missing as-of', ['--out', '{out}', '--as-of'], 2, False),
        ('missing out', ['--out', '--check'], 2, False),
        ('as-of only', ['--as-of', '2026-11-30'], 2, False),
        ('premature check', ['--check', '--as-of', '1999-01-01'], 1, False),
        ('valid as-of', ['--out', '{out}', '--as-of', '2026-11-30'], 0, True),
        ('help', ['--help'], 0, False),
        ('empty', [], 2, False),
    ]
    renumber_cases = [
        ('preview', ['9.8', '9.9', 'note.md'], 0, False),
        ('apply first', ['--apply', '9.8', '9.9', 'note.md'], 0, True),
        ('apply middle', ['9.8', '9.9', '--apply', 'note.md'], 0, True),
        ('apply last', ['9.8', '9.9', 'note.md', '--apply'], 0, True),
        ('apply dry-run', ['9.8', '9.9', '--apply', 'note.md', '--dry-run'], 2, False),
        ('dry-run apply', ['--dry-run', '9.8', '9.9', '--apply', 'note.md'], 2, False),
        ('apply typo', ['9.8', '9.9', '--aply', 'note.md'], 2, False),
        ('apply unknown', ['9.8', '9.9', '--apply', 'note.md', '--check'], 2, False),
        ('missing file', ['9.8', '9.9', '--apply'], 2, False),
        ('one version', ['9.8'], 2, False),
        ('help', ['--help'], 0, False),
        ('empty', [], 2, False),
    ]
    rows = []
    for script, cases in [('prepare_gate_reading.py', gate_cases), ('renumber_refs.py', renumber_cases)]:
        for label, argv, expected_code, writes in cases:
            with tempfile.TemporaryDirectory(prefix='acd-preparation-args-') as td:
                base = Path(td)
                root, out = base / 'source', base / 'output'
                licenses = root / 'LICENSES'
                licenses.mkdir(parents=True)
                shutil.copytree(repo / '.github/scripts', root / '.github/scripts',
                                ignore=shutil.ignore_patterns('__pycache__'))
                previous = 'Synthetic previous header\n' + '-' * 80 + '\n  1.1 You may copy.\n'
                candidate = 'Synthetic candidate header\n' + '-' * 80 + '\n  1.2 You may copy.\n'
                changes = 'ACD-9.9 -- CHANGES FROM ACD-9.8 (DRAFT). Not part of the Dedication.\nSynthetic renumbering.\n'
                (licenses / 'ACD-9.8.txt').write_text(previous, encoding='utf-8')
                (licenses / 'ACD-9.9-DRAFT.txt').write_text(candidate, encoding='utf-8')
                (licenses / 'CHANGES-ACD-9.9.txt').write_text(changes, encoding='utf-8')
                (licenses / 'ACD-1.0.submission.md').write_text('<!-- SUBMISSION-TARGET: ACD-9.8 -->\n', encoding='utf-8')
                (licenses / 'FROZEN.md').write_text('<!-- FREEZE-DATA: synthetic -->\n```\n' +
                    hashlib.sha256(previous.encode()).hexdigest() + '  LICENSES/ACD-9.8.txt\n```\n', encoding='utf-8')
                (licenses / 'CLAUSE-MAP-9.8-9.9.tsv').write_text('1.1\t1.2\n', encoding='utf-8')
                (root / 'note.md').write_text('The permission is in §1.1.\n', encoding='utf-8')
                text = 'Synthetic only: 結果を見た後に選んだ門 落ちたら 1.4 のまま 3 つ目の門は作らない 1 回だけ PARTLY LISTED 全員一致 別の agent'
                prompt = '### A\nSynthetic instruction A: <DIR>.\n### B\nSynthetic instruction B: <DIR>.'
                def sha(s):
                    return hashlib.sha256(' '.join(s.split()).encode()).hexdigest()
                pin = '<!-- GATE-PIN: version=9.9 since=2000-01-01 days=7 ' + ' '.join(
                    k + '-sha256=' + sha(v) for k, v in [('body', candidate.split('\n' + '-' * 80 + '\n', 1)[1]),
                    ('changes', changes), ('text', text), ('prompt', prompt)]) + ' -->'
                (licenses / 'ACD-9.9-GATE.md').write_text('<!-- GATE-TEXT -->\n' + text + '\n<!-- /GATE-TEXT -->\n' +
                    '<!-- GATE-PROMPT -->\n' + prompt + '\n<!-- /GATE-PROMPT -->\n' + pin + '\n<!-- GATE-RESULT: none -->\n', encoding='utf-8')
                def hashes():
                    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                            for p in [*licenses.glob('*'), root / 'note.md']}
                before = hashes()
                args = [arg.replace('{out}', str(out)) for arg in argv]
                result = subprocess.run([sys.executable, str(root / '.github/scripts' / script), *args],
                                        cwd=root, text=True, capture_output=True)
                after = hashes()
                changed = sorted(k for k in before if before[k] != after[k])
                output = {p.name: p.read_text(encoding='utf-8') for p in out.glob('*')} if out.is_dir() else {}
                if script == 'prepare_gate_reading.py':
                    expected_output = {'previous.txt': previous.split('\n' + '-' * 80 + '\n', 1)[1],
                                       'candidate.txt': candidate.split('\n' + '-' * 80 + '\n', 1)[1],
                                       'listed-changes.txt': changes} if writes else {}
                    content_ok = changed == [] and output == expected_output and (writes or not out.exists())
                    if writes:
                        content_ok = content_ok and 'Synthetic instruction A:' in result.stdout and 'Synthetic instruction B:' in result.stdout
                else:
                    wanted = 'The permission is in §1.2.\n' if writes else 'The permission is in §1.1.\n'
                    content_ok = (root / 'note.md').read_text(encoding='utf-8') == wanted and changed == (['note.md'] if writes else [])
                rows.append({'script': script, 'label': label, 'argv': args, 'expected_exit': expected_code,
                             'exit': result.returncode, 'changed': changed, 'output_files': sorted(output),
                             'stdout': result.stdout, 'stderr': result.stderr,
                             'correct': result.returncode == expected_code and content_ok})
    return rows


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
