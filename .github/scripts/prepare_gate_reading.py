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
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _lib_dossier import submission_target_version  # noqa: E402
import _lib_gate_pin as gate_pin  # noqa: E402
from _lib_gate_pin import PIN, RESULT, _block, _sha, gate_file, pin_problems  # noqa: E402
from moved_clauses import RULE, ROOT, working_draft  # noqa: E402


def below_rule(text: str) -> str:
    """区切り線 (80 個の -) の後の本文 (区切り線が無ければ全文)。印の body-sha256 と同じ切り方。"""
    return text.split("\n" + RULE + "\n", 1)[-1]


def reading_history_problems(v: str, since: str) -> list[str]:
    """読みを始める前にも、確定時と同じ履歴の証拠を使う。既に一度読んだ結果は消しても再利用できない。"""
    try:
        shallow = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=gate_pin.ROOT,
                                 text=True, capture_output=True, check=True).stdout.strip()
        if shallow != "false":
            return ["git の履歴が浅いか完全性を判定できない。完全な履歴で過去の読みと固定期間を確かめる"]
        bad = gate_pin._moved_after(v, since)
        past = gate_pin._results_in_history(v)
    except (OSError, RuntimeError, subprocess.CalledProcessError, ValueError) as exc:
        return [f"読みの前に履歴を確かめられない: {exc}"]
    if past:
        bad.append(f"読みの結果が git の履歴に {len(past)} 通り在る。現行の結果を消しても、もう一度の読み資料は作らない")
    return bad


def problems(v: str, today: datetime.date) -> tuple[list[str], dict | None]:
    f = gate_file(v)
    if not f.exists():
        return [f"{f.name} が無い (門を置いていない版)"], None
    t = f.read_text(encoding="utf-8")
    p, r = PIN.search(t), RESULT.search(t)
    bad = list(pin_problems(v) or [])
    if not p:
        return bad + ["固定の印 (GATE-PIN) が無い"], None
    if bad:
        return bad, None
    if r and r["date"]:
        bad.append(f"読みの結果が既に在る (date={r['date']})。読みは 1 回だけなので、もう一度は作らない")
    left = (datetime.date.fromisoformat(p["since"]) + datetime.timedelta(days=int(p["days"])) - today).days
    if left > 0:
        bad.append(f"固定 ({p['since']}) から {p['days']} 日のうち、あと {left} 日残っている (UTC の日付で数える)")
    if not bad:
        bad += reading_history_problems(v, p["since"])
    return bad, {"pin": p, "text": t}


def prompts(gate_text: str, out: str) -> dict[str, str]:
    r"""A / B 各 1 つの指示文を、<DIR> を置き換えて返す。不備は書込み前に止める。

    >>> gate = '<!-- GATE-PROMPT -->\n### A\nRead <DIR>.\n### B\nCheck <DIR>.\n<!-- /GATE-PROMPT -->'
    >>> prompts(gate, '/tmp/reading')
    {'A': 'Read /tmp/reading.', 'B': 'Check /tmp/reading.'}
    >>> prompts(gate.replace('### B', '### A'), '/tmp/reading')
    Traceback (most recent call last):
    ...
    ValueError: 指示文は A / B が各 1 つ必要
    >>> prompts(gate.replace('Check <DIR>.', ''), '/tmp/reading')
    Traceback (most recent call last):
    ...
    ValueError: 指示文 B が空か <DIR> を持たない
    >>> prompts(gate.replace('Check <DIR>.', 'Check another directory.'), '/tmp/reading')
    Traceback (most recent call last):
    ...
    ValueError: 指示文 B が空か <DIR> を持たない
    """
    blk = _block(gate_text, "GATE-PROMPT")
    if blk is None:
        raise ValueError("GATE-PROMPT の区切りが 1 組でない")
    parts = re.split(r"(?m)^### ([A-Z])\s*$", blk)
    if sorted(parts[1::2]) != ["A", "B"]:
        raise ValueError("指示文は A / B が各 1 つ必要")
    for i in range(1, len(parts) - 1, 2):
        if not parts[i + 1].strip() or "<DIR>" not in parts[i + 1]:
            raise ValueError(f"指示文 {parts[i]} が空か <DIR> を持たない")
    return {parts[i]: parts[i + 1].strip().replace("<DIR>", out) for i in range(1, len(parts) - 1, 2)}


def checked_previous(v: str, changes: str, licenses: Path) -> tuple[str, str]:
    """固定された CHANGES の比較元・現在の提出対象・凍結済み bytes が一致した本文だけを返す。"""
    from submission_gate import frozen_text_problems
    header = changes.splitlines()[0] if changes.splitlines() else ""
    m = re.fullmatch(r"ACD-(\d+\.\d+) -- CHANGES FROM ACD-(\d+\.\d+) \(DRAFT\)\. Not part of the Dedication\.", header)
    if not m or m.group(1) != v or m.group(2) == v:
        raise ValueError("固定した CHANGES の冒頭が候補の版と別の比較元の版を一意に述べていない")
    prev_v = m.group(2)
    submission = (licenses / "ACD-1.0.submission.md").read_text(encoding="utf-8")
    targets = re.findall(r"<!--\s*SUBMISSION-TARGET:\s*ACD-(\d+\.\d+)\s*-->", submission)
    if len(targets) != 1 or len(re.findall(r"<!--\s*SUBMISSION-TARGET\b", submission)) != 1:
        raise ValueError("SUBMISSION-TARGET が一意に読めない。比較元を暗黙に 1.0 としない")
    if targets[0] != prev_v:
        raise ValueError(f"提出対象 ACD-{targets[0]} が固定した比較元 ACD-{prev_v} と違う")
    frozen = (licenses / "FROZEN.md").read_text(encoding="utf-8")
    bad = frozen_text_problems(f"ACD-{prev_v}", frozen, licenses)
    if bad:
        raise ValueError("比較元の凍結を確認できない: " + "; ".join(bad))
    previous = (licenses / f"ACD-{prev_v}.txt").read_text(encoding="utf-8")
    parts = previous.split("\n" + RULE + "\n")
    if len(parts) != 2 or not parts[1].strip():
        raise ValueError("比較元は区切り線が 1 本で、その下に本文が在ること")
    return prev_v, parts[1]


def previous_selftest_errors() -> list[str]:
    """架空の凍結資料で、比較元のすり替わり・不在・破損を止めることを検証する。"""
    import tempfile
    errors = []
    changes = "ACD-1.5 -- CHANGES FROM ACD-1.4 (DRAFT). Not part of the Dedication.\n"
    original = "fixture header\n" + RULE + "\n  1.1 Synthetic fixture only.\n"
    target = "<!-- SUBMISSION-TARGET: ACD-1.4 -->"
    with tempfile.TemporaryDirectory() as td:
        lic = Path(td)
        for name in ("valid", "missing target", "duplicate target", "different target", "different candidate",
                     "tampered previous", "missing freeze row", "duplicate freeze row", "missing separator",
                     "duplicate freeze table", "conflicting freeze table", "unclosed freeze marker", "changed header"):
            body = original if name != "missing separator" else "Synthetic fixture without separator.\n"
            sha = hashlib.sha256(body.encode()).hexdigest()
            row = f"{sha}  LICENSES/ACD-1.4.txt\n"
            (lic / "ACD-1.4.txt").write_text(body, encoding="utf-8")
            (lic / "ACD-1.0.submission.md").write_text(
                "" if name == "missing target" else target + "\n" + target if name == "duplicate target"
                else target.replace("1.4", "1.0") if name == "different target" else target, encoding="utf-8")
            freeze = "<!-- FREEZE-DATA: fixture -->\n```\n" + (
                "" if name == "missing freeze row" else row + row if name == "duplicate freeze row" else row) + "```\n"
            if name == "duplicate freeze table":
                freeze += freeze
            elif name == "conflicting freeze table":
                freeze += freeze.replace(sha, "0" * 64)
            elif name == "unclosed freeze marker":
                freeze += "<!-- FREEZE-DATA: unfinished"
            (lic / "FROZEN.md").write_text(freeze, encoding="utf-8")
            if name == "tampered previous":
                (lic / "ACD-1.4.txt").write_text(original + "Changed.\n", encoding="utf-8")
            elif name == "changed header":
                (lic / "ACD-1.4.txt").write_text(original.replace("fixture header", "changed header"), encoding="utf-8")
            try:
                got = checked_previous("1.5", changes.replace("ACD-1.5", "ACD-1.6") if name == "different candidate" else changes, lic)
            except (OSError, ValueError):
                if name == "valid":
                    errors.append("正常な比較元を止めた")
            else:
                if name != "valid" or got != ("1.4", below_rule(original)):
                    errors.append(f"{name}: 誤った比較元を通した")
    return errors


def reading_history_selftest_errors() -> list[str]:
    """実git履歴で未使用・削除済み結果・復元・浅い履歴・取得失敗を比べる。読み手は起動しない。"""
    import os
    import tempfile
    from unittest.mock import patch
    bad = []
    version, since = "9.9", "2000-01-01"
    for case in ("unused", "removed-result", "restored-body", "unavailable", "shallow", "git-error", "invalid-history"):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "full"
            root.mkdir()
            lic = root / "LICENSES"
            lic.mkdir()
            draft = lic / f"ACD-{version}-DRAFT.txt"
            draft.write_text("fixture\n" + RULE + "\n  1.1 Synthetic clause.\n", encoding="utf-8")
            (lic / f"CHANGES-ACD-{version}.txt").write_text("Synthetic changes.\n", encoding="utf-8")
            gate = lic / f"ACD-{version}-GATE.md"
            text = ("<!-- GATE-TEXT -->\n" + "\n".join(gate_pin.MUST_SAY) + "\n<!-- /GATE-TEXT -->\n"
                    "<!-- GATE-PROMPT -->\n### A\nSynthetic A.\n### B\nSynthetic B.\n<!-- /GATE-PROMPT -->\n")
            with patch.object(gate_pin, "ROOT", root):
                hashes = gate_pin.current(version, text)
            text += (f"<!-- GATE-PIN: version={version} since={since} days=7 body-sha256={hashes['body']} "
                     f"changes-sha256={hashes['changes']} text-sha256={hashes['text']} prompt-sha256={hashes['prompt']} -->\n"
                     "<!-- GATE-RESULT: none -->\n")
            gate.write_text(text, encoding="utf-8")

            def git(*args, day="1999-12-31"):
                env = {**os.environ, "GIT_AUTHOR_DATE": day + "T00:00:00Z", "GIT_COMMITTER_DATE": day + "T00:00:00Z"}
                return subprocess.run(["git", *args], cwd=root, text=True, capture_output=True, check=True, env=env)

            git("init", "--quiet")
            git("config", "user.name", "Offline fixture")
            git("config", "user.email", "fixture@example.invalid")
            git("config", "commit.gpgsign", "false")
            git("add", "--", str(draft), str(gate), str(lic / f"CHANGES-ACD-{version}.txt"))
            git("commit", "--quiet", "-m", "initial fixture")
            if case in ("removed-result", "shallow"):
                gate.write_text(text.replace("<!-- GATE-RESULT: none -->", "<!-- GATE-RESULT: date=2000-01-08 unlisted-high=0 partly-high=0 "
                                             "listed-high=0 listed-high-agreed=0 models=A,B reports=reports.txt -->"), encoding="utf-8")
                git("add", "--", str(gate))
                git("commit", "--quiet", "-m", "record fixture result", day="1999-12-31" if case == "shallow" else "2000-01-08")
                gate.write_text(text, encoding="utf-8")
                git("add", "--", str(gate))
                git("commit", "--quiet", "-m", "remove fixture result", day="1999-12-31" if case == "shallow" else "2000-01-09")
            elif case == "restored-body":
                body = draft.read_text(encoding="utf-8")
                draft.write_text(body.replace("Synthetic clause", "Changed synthetic clause"), encoding="utf-8")
                git("add", "--", str(draft))
                git("commit", "--quiet", "-m", "change fixture body", day="2000-01-03")
                draft.write_text(body, encoding="utf-8")
                git("add", "--", str(draft))
                git("commit", "--quiet", "-m", "restore fixture body", day="2000-01-04")
            if case == "shallow":
                shallow = Path(directory) / "shallow"
                git("clone", "--quiet", "--depth=1", root.as_uri(), str(shallow))
                root = shallow
            failures = {"unavailable": RuntimeError("synthetic history failure"),
                        "git-error": subprocess.CalledProcessError(128, ["git", "log"]),
                        "invalid-history": ValueError("synthetic missing history")}
            with patch.object(gate_pin, "ROOT", root):
                if case in failures:
                    with patch.object(gate_pin, "_results_in_history", side_effect=failures[case]):
                        found, _ = problems(version, datetime.date(2000, 1, 10))
                else:
                    found, _ = problems(version, datetime.date(2000, 1, 10))
            if bool(found) != (case != "unused"):
                bad.append(f"reading history self-test {case}: {found}")
            if case == "shallow" and not any("履歴が浅い" in problem for problem in found):
                bad.append(f"reading history self-test shallow completeness: {found}")
    return bad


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


def output_location_problem(out: Path, root: Path) -> str | None:
    """解決済みの出力先が空で、他の checkout を含む Git 管理領域の外にあること。"""
    try:
        if out.exists() and not out.is_dir():
            return f"{out} はディレクトリでない"
        if out.exists() and any(out.iterdir()):
            return f"{out} が空でない (読み手の dir には 3 つの file だけを置く)"
        if root in out.parents or out == root:
            return f"{out} はリポジトリの中 (読み手が他の file を開ける)"
        parent = out
        while not parent.exists():
            parent = parent.parent
        # 呼出元の GIT_DIR / GIT_WORK_TREE / discovery 上限で別の場所を判定しない。
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(LC_ALL="C", GIT_DISCOVERY_ACROSS_FILESYSTEM="1")
        result = subprocess.run(["git", "-C", str(parent), "rev-parse", "--absolute-git-dir"],
                                text=True, capture_output=True, env=env)
    except OSError as exc:
        return f"{out} の出力先を確認できない: {exc}"
    if result.returncode == 0:
        return f"{out} は Git のリポジトリ・worktree・管理領域の中 ({result.stdout.strip()})"
    # 壊れた .git、所有者の拒否、Git 自体の障害を「リポジトリ外」と扱わない。
    no_repository = "fatal: not a git repository (or any of the parent directories): .git"
    if result.returncode == 128 and result.stderr.strip() == no_repository:
        return None
    return f"{out} がリポジトリ外か確認できない (git exit {result.returncode}): {result.stderr.strip()[:200]}"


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
    try:
        seat_prompts = prompts(ctx["text"], "<DIR>")
    except ValueError as exc:
        print(f"STOP: 読み手へ渡す指示文が不完全: {exc}")
        return 1
    changes = ROOT / "LICENSES" / f"CHANGES-ACD-{v}.txt"
    files = {"candidate.txt": below_rule(d.read_text(encoding="utf-8")),
             "listed-changes.txt": changes.read_text(encoding="utf-8")}
    pin = ctx["pin"]
    # 印と同じ計算 (_lib_gate_pin._sha = 空白を畳んだ sha256) で照らす。初版は一覧を生の sha で計算して、正しい一覧を「印と違う」と止めた
    got_body, got_changes = _sha(files["candidate.txt"]), _sha(files["listed-changes.txt"])
    mism = [f"{k}: 印 {want[:12]}… / 書く物 {got[:12]}…" for k, want, got in
            (("body", pin["body"], got_body), ("changes", pin["changes"], got_changes)) if want != got]
    if mism:
        print("STOP: 書く物が固定の印と違う (固定した物と別の物を読ませることになる):\n  " + "\n  ".join(mism))
        return 1
    try:
        prev_v, files["previous.txt"] = checked_previous(v, files["listed-changes.txt"], ROOT / "LICENSES")
    except (OSError, ValueError) as exc:
        print(f"STOP: 比較元を確定できない: {exc}")
        return 1
    if "--check" in argv:
        print(f"OK: ACD-{v} の門はいま読める (previous = ACD-{prev_v} の区切り線より下・candidate = {d.name} の区切り線より下・"
              f"listed-changes = {changes.name}・印と一致)。--out <空の dir> で書く")
        return 0
    if "--out" not in argv or argv.index("--out") + 1 >= len(argv):
        print("STOP: --out <空の dir> が要る")
        return 2
    out = Path(argv[argv.index("--out") + 1]).expanduser().resolve()
    location_problem = output_location_problem(out, ROOT)
    if location_problem:
        print(f"STOP: {location_problem}")
        return 1
    try:
        publish_reading_directory(out, files)
    except (OSError, ValueError) as exc:
        print(f"STOP: 読み資料を完成した dir として置けない: {exc}", file=sys.stderr)
        return 1
    for name, body in files.items():
        print(f"書いた: {out / name}  sha256 {hashlib.sha256(body.encode()).hexdigest()}")
    for seat, text in seat_prompts.items():
        text = text.replace("<DIR>", str(out))
        print(f"\n===== 指示文 {seat}（<DIR> を置き換えた・この文だけを渡す） =====\n{text}")
    print("\n読みを始める前に、始める時刻を 4 人へ送る (GATE.md の手順)。結果は GATE-RESULT に 1 度で書く。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
