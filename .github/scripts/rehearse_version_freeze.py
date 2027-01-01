#!/usr/bin/env python3
"""rehearse_version_freeze.py — 確定の道具が今の tree で確定まで届くことを、使い捨ての worktree で確かめる。

**なぜ在るか。** `prepare_version_freeze.py` は確定の日にしか走らない。本文やドシエの形が変わって道具が
壊れても、確定の日まで分からない。週次の `mutation-probe.yml` がこれを回す。

**やること**: HEAD を別の worktree に取り出し、確定の道具を走らせ、新しい file を明示パスで add して
consistency を回す。RED が「人が読んで直す」一覧 `EXPECTED` の中に収まれば成功である。一覧の外の RED、
traceback、道具の失敗は失敗で、確定の日に止まる場所が増えたことを意味する。作業ツリーは触らない。

**予行が見ないもの (測って採らなかった・2026-11-24・fc)**: 確定で RED にならず黙る Check (前提が外れた mutation の型)。
確定の前後で consistency の OK の行の件数が 0 に落ちた Check を出す照合を試作したが、1.4 の確定の直前の commit (2dea1142^) で
対照を取ると、実際に黙った 468a・468x・468y・472 を 1 つも出さなかった —— 件数を自分の OK の行に出さない Check と、同じ件数の
まま別の file を見る Check を捕まえない。確定で黙る型は、確定の道具の PROBE_LINE (merge した日に mutation-probe を回す) と
Check 479e (作業中の版の名を mutation に直書きしない) が持つ。同じ試作を回し直さない。

使い方:
    python3 .github/scripts/rehearse_version_freeze.py
"""
from __future__ import annotations
from _lib_applied_license import applied_acd_match

import ast
import datetime
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# 確定の直後に残って正しい RED。直し方は docs/files/.github/scripts/prepare_version_freeze.py.md の表にある。
# 2026-11-20: 予行が提出の前提の止め (段 6b) で毎週止まっていた間に、確定の道具が「人が直す」と出す 460 (x) (B3 の見出しの
#   「N.M 草案は」) と、版に固有の anchor を持つ 444・468x・498 の mutation が加わっていた (main でも同じ RED を確かめた)
# 508 (2026-12-04・議題 69): 確定の道具は版の文字列だけを置換するので、適用の面の条番号は前の版のまま残りうる (1.5 の確定で 62 か所)。
#   対応は人が適用する版の逐条で引いて直す
# 444m は canonical-ref の枝 (冒頭の注の「適用している」)・508 は適用の面の版の名の無い文の § も含む (2026-12-04・議題 75 の採掘の条件):
#   確定の道具はどちらの面も置換しない (注の向きと条番号の対応は人が決める) ので、確定の直後に鳴りうる。枝の名の括弧は上の正規表現が外して番号で数える
EXPECTED = {"362", "444m", "460", "508"}
# 枝だけを一覧に入れる Check (議題 83・2026-12-05): 470 の「引用と条の結び」は確定で条番号が動くと最初に読む冊の行が外れうる —— 人が直す。
#   470 のほかの枝 (読みの冊・逐語の引用ほか) は一覧の外のまま (番号ごと入れると 470 の全部を黙らせる)
# 453d の「凍結本文の表の行」(2026-12-23・議題 149): 確定の道具は入口の凍結本文の表に新しい版の行を足さない (説明の文は人が書く・
#   finish() は TODO を出す)。札の無い 453d (pin の数・列挙・版の数の語) は finish() が直すので、一覧の外のまま
EXPECTED_BRANCH = {"470": "引用と条の結び", "453d": "凍結本文の表の行"}
# 362 は番号が同じまま別の mutation の anchor でも RED になるので、orphan の数が確定の道具の一覧の数と同じかを見る。
#   2026-11-08 の予行で、Check 496 の mutation が空の次版 CHANGELIST を指して 362 に加わっていたが、番号では見えなかった。


def retired_table(version: str) -> dict[str, set[str]]:
    """確定で次の版の空の冊に替わる冊と、そこへ的を置く Check。的を失うのが正しいので退役の候補に出す。"""
    return {
        f"LICENSES/ACD-{version}-CHANGELIST.md": {"468x", "468z"},
        f"LICENSES/CHANGES-ACD-{version}.txt": {"468", "468b", "468aq", "504"},  # 468: 案内の行の mutation (次版の一覧は確定の直後に案内の行を持たない・2026-12-09)
        f"LICENSES/CHANGES-ACD-{version}-FROM-1.0.txt": {"468ae", "468aq"},  # 次版の 1.0 からの差の一覧は確定の直後は空 (2026-12-08・468aq は 2026-12-25)
        f"LICENSES/ACD-{version}-EARLY-CLARITY-TRIAL.md": {"468y"},
        f"LICENSES/ACD-{version}-GATE.md": {"504"},
        f"LICENSES/ACD-{version}-CLAUSE-REFERENCE-DRAFT.md": {"468y", "468ag"},
        f"LICENSES/ACD-{version}-UNIQUE-READING.md": {"468al"},  # 468al: 次版の UNIQUE-READING は確定の直後に採った試作の行を持たない (2026-12-13)  # 468ag: 次版の逐条の下書きは確定の直後は空 (2026-12-10)
    }


def survives_table(version: str) -> dict[str, set[str]]:
    """作業版の冊に的を置くが、確定の後も的が在る Check (次の版の雛形がその字を持つか、的の file を最新の冊へ導く)。"""
    previous = f"{version.split('.')[0]}.{int(version.split('.')[1]) - 1}"
    return {
        f"LICENSES/ACD-{version}-CHANGELIST.md": {"468s"},  # 次版の CHANGELIST の雛形が、変更表の見出しの行を持つ
        f"LICENSES/ACD-{version}-UNIQUE-READING.md": {"468ac", "468ad"},  # UNIQUE_READING は在る中で最新の冊を指す
        f"LICENSES/CHANGES-ACD-{version}-FROM-{previous}.txt": {"468n", "468q"},  # CURRENT_CHANGES_LIST が次版の一覧へ移る (同じ見出しの行)
    }


def unclassified_draft_mutations(mutations: list[dict], root: Path, version: str) -> list[str]:
    """作業版の冊 (草案の本文を除く) に的を置く mutation のうち、退役の表にも、生き残る表にも無いもの (Check 479f)。

    予行は約 5 分かかり、PR の CI では回らない。2026-12-25 に 468aq の 3 本が表に無く、列の先頭の PR が safe_merge の予行で止まった。

    >>> m = lambda c, f: {"name": f"Check {c}: x", "file": Path("/r/LICENSES") / f, "find": "a"}
    >>> unclassified_draft_mutations([m("468aq", "CHANGES-ACD-1.7.txt"), m("468s", "ACD-1.7-CHANGELIST.md"), m("999", "ACD-1.7-GATE.md"),
    ...     m("999", "ACD-1.7-DRAFT.txt"), m("999", "ACD-1.6-GATE.md"), m("468n", "CHANGES-ACD-1.7-FROM-1.6.txt")], Path("/r"), "1.7")
    ['LICENSES/ACD-1.7-GATE.md: Check 999']
    """
    known = retired_table(version), survives_table(version)
    out = []
    for m in mutations:
        name = m["file"].name
        if not re.match(rf"(?:CHANGES-)?ACD-{re.escape(version)}[-.]", name) or name.endswith("-DRAFT.txt"):
            continue
        rel, code = m["file"].relative_to(root).as_posix(), re.match(r"Check (\d+[a-z]*(?: \([a-z]\))?):", m["name"])
        if not code or not any(code[1] in t.get(rel, set()) for t in known):
            out.append(f"{rel}: Check {code[1] if code else '?'}")
    return sorted(set(out))


def freeze_orphan_groups(mutations: list[dict], root: Path, draft: Path, applied: str) -> dict[str, list[str]]:
    """退役は次版へ切り替わる文書とCheckの組に限り、外向きの修復とは分ける。"""
    from mutation_samples_common import find_spans
    match = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", draft.name)
    version = match.group(1) if match else "UNRESOLVED"
    retired = retired_table(version)
    groups = {kind: [] for kind in ("retire", "repair", "unexpected")}
    for mutation in mutations:
        path = mutation["file"]
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        if find_spans(mutation, text):
            continue
        try:
            rel = path.relative_to(root).as_posix()
        except ValueError:
            rel = str(path)
        check = re.match(r"Check (\d+[a-z]*(?: \([a-z]\))?):", mutation["name"])
        code = check.group(1) if check else ""
        repair = ((code, rel, mutation["find"]) in {
            ("444m", "LICENSES/REVIEWERS.md", f"({applied} is the one this repository applies)"),
            # 錨は開き括弧を持たない (2026-12-24: mutation の錨から括弧を外した PR 13538 が、ここの字を直さず、確定の直後の 460 (x) が
            #   修復の群から一覧の外へ落ちて、main の予行が STOP で赤くなった)。錨の字は mutation_samples の 460 (x) と同じ字にする
            ("460 (x)", "LICENSES/ACD-OSI-BOTTLENECKS.md", f"**確定した {applied} は題名から "),
        } or (code == "464b" and rel == f"LICENSES/{applied}.clause-reference.md" and not path.exists()))
        kind = "retire" if code in retired.get(rel, set()) else "repair" if repair else "unexpected"
        groups[kind].append(mutation["name"])
    return groups


def report_freeze_orphans(mutations: list[dict], root: Path, draft: Path, applied: str) -> int:
    groups = freeze_orphan_groups(mutations, root, draft, applied)
    for kind, explanation in (("retire", "次版の空の文書を打つ退役候補 (消すのは retire_freeze_orphans.py)"),
                              ("repair", "適用版の説明を手で直す修復候補 (退役しない)")):
        if groups[kind]:
            print(f"anchor が無い mutation {len(groups[kind])} 件: {explanation}。Check 362 と各面の被覆を確認する:")
            for name in groups[kind]:
                print(f"  - {name[:100]}")
    if groups["unexpected"]:
        print("STOP: 既知の版切替と関係のない mutation の anchor が壊れた。退役扱いにせず、原因を直す:")
        for name in groups["unexpected"]:
            print(f"  ! {name[:100]}")
    return 1 if groups["unexpected"] else 0


def freeze_orphan_selftest_errors() -> list[str]:
    """既知の版切替と無関係の anchor 消失が、同じ退役一覧へ入らない対照。"""
    import contextlib
    import io
    cases = [
        ("next-list", "468x", "LICENSES/ACD-1.6-CHANGELIST.md", "missing", "", "retire"),
        ("next-changes", "468b", "LICENSES/CHANGES-ACD-1.6.txt", "missing", "", "retire"),
        ("next-changes-by-clause", "468aq", "LICENSES/CHANGES-ACD-1.6.txt", "missing", "", "retire"),
        ("next-from-1.0", "468aq", "LICENSES/CHANGES-ACD-1.6-FROM-1.0.txt", "missing", None, "retire"),
        ("older-changes", "468aq", "LICENSES/CHANGES-ACD-1.5.txt", "missing", "", "unexpected"),
        ("next-trial", "468y", "LICENSES/ACD-1.6-EARLY-CLARITY-TRIAL.md", "missing", None, "retire"),
        ("next-gate", "504", "LICENSES/ACD-1.6-GATE.md", "missing", None, "retire"),
        ("next-reference", "468y", "LICENSES/ACD-1.6-CLAUSE-REFERENCE-DRAFT.md", "missing", None, "retire"),
        ("reviewers", "444m", "LICENSES/REVIEWERS.md", "(ACD-1.5 is the one this repository applies)", "", "repair"),
        ("b3", "460 (x)", "LICENSES/ACD-OSI-BOTTLENECKS.md", "**確定した ACD-1.5 は題名から ", "", "repair"),
        ("applied-reference", "464b", "LICENSES/ACD-1.5.clause-reference.md", "missing", None, "repair"),
        ("unrelated-license", "444", "LICENSE", "missing", "Present licence.", "unexpected"),
        ("older-list", "468x", "LICENSES/ACD-1.5-CHANGELIST.md", "missing", "", "unexpected"),
        ("other-check", "999", "LICENSES/ACD-1.6-CHANGELIST.md", "missing", "", "unexpected"),
        ("other-anchor", "444m", "LICENSES/REVIEWERS.md", "other missing anchor", "", "unexpected"),
        ("existing-reference", "464b", "LICENSES/ACD-1.5.clause-reference.md", "missing", "Present explanation.", "unexpected"),
        ("valid", "444", "LICENSE", "Present licence.", "Present licence.", None),
    ]
    problems = []
    for label, code, rel, anchor, text, expected in cases:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / rel
            if text is not None:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            mutation = {"name": f"Check {code}: synthetic {label}", "file": path, "find": anchor, "replace": "changed"}
            args = ([mutation], root, root / "LICENSES/ACD-1.6-DRAFT.txt", "ACD-1.5")
            groups = freeze_orphan_groups(*args)
            actual = [kind for kind, names in groups.items() if names]
            with contextlib.redirect_stdout(io.StringIO()):
                status = report_freeze_orphans(*args)
            if actual != ([] if expected is None else [expected]) or status != int(expected == "unexpected"):
                problems.append(f"freeze orphan self-test {label}: {groups}, rc={status}")
            if expected == "unexpected":
                known = {**mutation, "name": "Check 468x: synthetic known", "file": root / "LICENSES/ACD-1.6-CHANGELIST.md"}
                with contextlib.redirect_stdout(io.StringIO()):
                    mixed = report_freeze_orphans([known, mutation], *args[1:])
                if mixed != 1:
                    problems.append(f"freeze orphan self-test mixed-{label}: rc={mixed}")
    return problems


def git(*args: str, cwd: Path = ROOT) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, text=True, capture_output=True).stdout


def consistency_execution_problem(returncode: int, output: str) -> str | None:
    r"""終了コードだけでなく最終集計の完了を確かめ、途中終了を RED 0 件にしない。

    >>> consistency_execution_problem(-9, "") is not None
    True
    >>> consistency_execution_problem(2, "python: can't open file") is not None
    True
    >>> consistency_execution_problem(1, "ERROR: Check 444m: expected failure\n") is not None
    True
    >>> consistency_execution_problem(0, "Repository consistency check passed — all invariants hold.\n")
    >>> consistency_execution_problem(0, "Repository consistency check passed with 2 warning(s).\n")
    >>> complete = "REPOSITORY CONSISTENCY CHECK FAILED — 1 error(s):\n  ::error::Check 444m: expected failure\n"
    >>> consistency_execution_problem(1, complete)
    >>> consistency_execution_problem(0, complete) is not None
    True
    >>> consistency_execution_problem(1, complete.replace("1 error", "2 error")) is not None
    True
    >>> consistency_execution_problem(1, complete.replace("Check 444m:", "Check 444m (canonical-ref):"))
    """
    if returncode not in (0, 1):
        return f"consistency が異常終了した (終了コード {returncode}): {output[-300:]}"
    failed = re.search(r"^REPOSITORY CONSISTENCY CHECK FAILED — (\d+) error\(s\):$", output, re.M)
    passed = re.search(r"^Repository consistency check passed (?:— all invariants hold\.|with \d+ warning\(s\)\.)$", output, re.M)
    if returncode == 0:
        if not passed or failed or re.search(r"^(?:ERROR: |  ::error::)", output, re.M):
            return "consistency の正常終了コードと完了した成功集計が一致しない"
        return None
    if not failed or passed:
        return "consistency が失敗したが、完了した失敗集計が無い"
    errors = re.findall(r"^  ::error::(.*)$", output[failed.end():], re.M)
    if not errors or len(errors) != int(failed.group(1)):
        return "consistency の失敗集計の件数と、最後まで出力されたエラーの件数が一致しない"
    # 枝の名を括弧で添える Check (「Check 444m (canonical-ref):」「Check 470 (作業版の読みの冊):」) も番号を読む (2026-12-04・議題 75 の採掘の条件)
    if any(not re.match(r"Check \S+?(?: \([^)]*\))?:", error) for error in errors):
        return "consistency の失敗集計に、Check 番号を読めないエラーがある"
    return None


def freeze_process_selftest_errors() -> list[str]:
    """途中で止まった consistency と、確定後に予定している RED を混同しない。"""
    from prepare_version_freeze import consistency_report
    from unittest.mock import patch
    good = "Repository consistency check passed — all invariants hold.\n"
    expected = "REPOSITORY CONSISTENCY CHECK FAILED — 1 error(s):\n  ::error::Check 468: planned transition\n"
    cases = ((consistency_report, 0, good, True), (consistency_report, 1, expected, True),
             (consistency_report, 1, "ERROR: Check 468: unfinished\n", False),
             (consistency_report, 0, "", False), (consistency_report, -9, "", False))
    errors = []
    for call, rc, output, allowed in cases:
        result = subprocess.CompletedProcess(["synthetic-freeze-worker"], rc, output, "")
        with patch.object(subprocess, "run", return_value=result):
            try:
                call()
                passed = True
            except SystemExit:
                passed = False
        if passed != allowed:
            errors.append(f"{call.__name__}: rc={rc}, completed={allowed}")
    return errors


def rehearsal_clock_selftest_errors() -> list[str]:
    """日境界でも、確定の子プロセスと履歴の比較が同じ UTC 日を使う。"""
    import contextlib
    import io
    from unittest.mock import patch
    problems = []
    real_date = datetime.date
    instants = [(datetime.datetime.fromisoformat(value), expected) for value, expected in (
        ("2001-01-02T00:30:00+09:00", "2001-01-01"),
        ("2001-01-01T23:30:00-08:00", "2001-01-02"),
        ("2001-01-02T12:00:00+00:00", "2001-01-02"),
        ("2001-01-01T23:59:59+00:00", "2001-01-01"))]
    with tempfile.TemporaryDirectory() as directory:
        tree = Path(directory)
        (tree / "LICENSES").mkdir()
        header = "Synthetic draft\n  Changes in this draft\n    * Synthetic change\n\n"
        (tree / "LICENSES/ACD-9.9-DRAFT.txt").write_text(header + "-" * 80 + "\nSynthetic body\n", encoding="utf-8")
        (tree / "LICENSE").write_text("SPDX-License-Identifier: LicenseRef-ACD-9.8\nthis repository applied ACD-9.8\n", encoding="utf-8")
        (tree / "llms-full.txt").write_text("this repository applied ACD-9.8\n", encoding="utf-8")
        (tree / "LICENSES/ACD-9.9-CHANGELIST-APPENDIX.md").write_text(  # 付録は別の冊 (議題 91)
            "## 付録: 確定時点の草案ヘッダ（逐語）\n\n```\n" + header.rstrip() + "\n```\n", encoding="utf-8")
        (tree / "LICENSES/CHANGES-ACD-9.10.txt").write_text("Synthetic next list\n", encoding="utf-8")
        (tree / "LICENSES/history.md").write_text("**2001-01-01 追記**: ACD-9.10-DRAFT.txt\n", encoding="utf-8")
        def fake_git(*args, **kwargs):
            return "LICENSES/history.md" if args[:1] == ("diff",) else ""
        def fake_run(command, **kwargs):
            output = ("gh workflow run mutation-probe.yml\n" if command[1].endswith("prepare_version_freeze.py")
                      else "Repository consistency check passed — all invariants hold.\n")
            return subprocess.CompletedProcess(command, 0, output, "")
        for instant, expected in instants:
            class Clock:
                calls = 0
                @classmethod
                def now(cls, zone=None):
                    current = instant + datetime.timedelta(seconds=2 if cls.calls else 0)
                    cls.calls += 1
                    return current.astimezone(zone) if zone else current.replace(tzinfo=None)
            class LocalDate(real_date):
                @classmethod
                def today(cls):
                    return Clock.now().date()
            with patch.dict(os.environ, {"ACD_CLOCK_TEST_ENV": "retained"}), \
                    patch.dict(globals(), {"ROOT": tree, "git": fake_git}), \
                    patch.object(datetime, "datetime", Clock), patch.object(datetime, "date", LocalDate), \
                    patch.object(subprocess, "run", side_effect=fake_run) as run, contextlib.redirect_stdout(io.StringIO()):
                result = rehearse(tree)
            if any(call.kwargs.get("env", {}).get("TZ") != "UTC"
                   or call.kwargs.get("env", {}).get("ACD_CLOCK_TEST_ENV") != "retained" for call in run.call_args_list):
                problems.append(f"child environment for {instant.isoformat()}: UTC or inherited configuration missing")
            commands = [call.args[0] for call in run.call_args_list if call.args[0][1].endswith("prepare_version_freeze.py")]
            if len(commands) != 1 or "--date" not in commands[0]:
                problems.append(f"freeze command for {instant.isoformat()}: {commands}, result={result}")
                continue
            actual = commands[0][commands[0].index("--date") + 1]
            if actual != expected:
                problems.append(f"freeze day for {instant.isoformat()}: {actual}, expected {expected}")
            wanted_history = "2001-01-01" < expected
            history_error = any("日付つきの追記" in problem for problem in result)
            if history_error != wanted_history or (result and not history_error):
                problems.append(f"history day for {instant.isoformat()}: {result}, earlier record={wanted_history}")
    return problems


def unexpected_count_failures(messages: list[tuple[str, str]]) -> list[str]:
    """Check 460 の全体を許さず、確定で残す長さの face (x) だけを許す。

    >>> prefix = "自己申告と実測がずれている: "
    >>> suffix = "。**読み手は数字を根拠に網羅を判断する**"
    >>> expected = "(x) 草案の長さを述べる行が見つからない"
    >>> unexpected_count_failures([("460", prefix + repr([expected]) + suffix)])
    []
    >>> bool(unexpected_count_failures([("460", prefix + repr(["REVIEWERS.md: 凍結件数が違う"]) + suffix)]))
    True
    >>> bool(unexpected_count_failures([("460", prefix + repr([expected, "FAQ 件数が違う"]) + suffix)]))
    True
    >>> all(unexpected_count_failures([("460", prefix + value + suffix)]) for value in ("[]", "[1]", "None", "[broken"))
    True
    >>> bool(unexpected_count_failures([("460", "件数照合の対象文書が無い")]))
    True
    >>> unexpected_count_failures([("444m", "適用している版の説明が古い")])
    []
    """
    problems = []
    for number, message in messages:
        if number != "460":
            continue
        match = re.fullmatch(r"自己申告と実測がずれている: (\[.*\])。\*\*読み手.*", message)
        try:
            details = ast.literal_eval(match.group(1)) if match else None
        except (ValueError, SyntaxError):
            details = None
        if not isinstance(details, list) or not details or any(not isinstance(item, str) for item in details):
            problems.append("Check 460 の RED の内訳が読めない (確定で残す face (x) と確認できない)")
        else:
            outside = [item for item in details if not item.startswith("(x) ")]
            if outside:
                problems.append(f"確定で残す face (x) 以外の RED: Check 460 —— {outside}")
    return list(dict.fromkeys(problems))


def volume_named_problem(licenses: Path, ver: str, volume: str) -> str | None:
    r"""凍結の冒頭 (ACD-<版>.txt) と一覧の pointer (CHANGES-ACD-<版>.txt) が、付録の冊を名指すか (議題 91 の条件 2)。在る file だけを見る。

    >>> import tempfile
    >>> d = Path(tempfile.mkdtemp())
    >>> _ = (d / "ACD-9.9.txt").write_text("its appendix, LICENSES/ACD-9.9-CHANGELIST-APPENDIX.md, keeps\n", encoding="utf-8")
    >>> _ = (d / "CHANGES-ACD-9.9.txt").write_text("kept in the appendix of LICENSES/ACD-9.9-CHANGELIST.md.\n", encoding="utf-8")
    >>> volume_named_problem(d, "9.9", "ACD-9.9-CHANGELIST-APPENDIX.md")
    'CHANGES-ACD-9.9.txt (凍結の冒頭か一覧の pointer) が付録の冊 ACD-9.9-CHANGELIST-APPENDIX.md を名指さない'
    >>> _ = (d / "CHANGES-ACD-9.9.txt").write_text("kept in the appendix of\n  LICENSES/ACD-9.9-CHANGELIST-APPENDIX.md.\n", encoding="utf-8")
    >>> volume_named_problem(d, "9.9", "ACD-9.9-CHANGELIST-APPENDIX.md") is None
    True
    """
    for named in (licenses / f"ACD-{ver}.txt", licenses / f"CHANGES-ACD-{ver}.txt"):
        if named.exists() and volume not in " ".join(named.read_text(encoding="utf-8").split()):
            return f"{named.name} (凍結の冒頭か一覧の pointer) が付録の冊 {volume} を名指さない"
    return None


def branch_expected(out: str, red: set[str]) -> set[str]:
    r"""RED の番号のうち、その番号の RED の全部が EXPECTED_BRANCH の枝の名を持つもの (枝だけが一覧に入る)。

    >>> sorted(branch_expected("ERROR: Check 470 (引用と条の結び・最初に読む冊): x\n", {"470"}))
    ['470']
    >>> sorted(branch_expected("ERROR: Check 470 (引用と条の結び・最初に読む冊): x\nERROR: Check 470: 読みの冊 y\n", {"470"}))
    []
    >>> sorted(branch_expected("ERROR: Check 470 (読みの冊の行): y\n", {"470"}))
    []
    >>> sorted(branch_expected("ERROR: Check 453d (凍結本文の表の行): x\n", {"453d"}))
    ['453d']
    >>> sorted(branch_expected("ERROR: Check 453d (凍結本文の表の行): x\nERROR: Check 453d: ['five / 6 版']\n", {"453d"}))
    []
    """
    labeled = re.findall(r"^(?:ERROR: |  ::error::)Check (\S+?)(?: \(([^)]*)\))?:", out, re.M)
    return {n for n, pat in EXPECTED_BRANCH.items() if n in red and all(pat in lab for num, lab in labeled if num == n)}


def appendix_problem(changelist: str, header: str) -> str | None:
    r"""付録の fence の中が、確定直前の草案ヘッダを一字ずつ保つことを確かめる。

    >>> header = 'Draft status\n  Changes in this draft\n    * First change.\n    * Second change.\n\n'
    >>> title = '## 付録: 確定時点の草案ヘッダ（逐語）\n\n'
    >>> appendix = title + 'Historical note outside the verbatim block.\n\n```\n' + header.rstrip() + '\n```\n'
    >>> appendix_problem(appendix, header)
    >>> appendix_problem(appendix.replace('    * Second change.\n', ''), header) is not None
    True
    >>> appendix_problem(appendix.replace('First change.', 'Changed words.'), header) is not None
    True
    >>> appendix_problem(appendix.replace('    * First', '  * First'), header) is not None
    True
    >>> appendix_problem(appendix + appendix, header) is not None
    True
    >>> appendix_problem(appendix.replace('```\n', '', 1), header) is not None
    True
    >>> appendix_problem('A changelist without its appendix.', header) is not None
    True
    >>> appendix_problem(appendix + '\n## 付録: 確定時点の CHANGES-ACD-9.6-FROM-9.0.txt（逐語）\n\n```\nother list\n```\n', header)
    """
    parts = re.split(r"(?m)^## 付録: 確定時点の草案ヘッダ（逐語）[ \t]*$", changelist)
    if len(parts) != 2:
        return "逐語の付録の見出しが一つに定まらない"
    # 節は次の「## 」の見出しまで (2 つ目以降の差の一覧の付録が後に続く・議題 80・2026-12-04)
    blocks = re.findall(r"(?ms)^```\n(.*?)^```[ \t]*$", re.split(r"(?m)^## ", parts[1], 1)[0])
    if len(blocks) != 1:
        return "逐語の付録の fenced block が一つに定まらない"
    if blocks[0] != header.rstrip() + "\n":
        return "逐語の付録が確定直前の草案ヘッダ（外に置いた変更一覧を含む）と一致しない"
    return None


def historical_rewrite_paths(tree: Path, paths: list[str], nxt_draft: str, today: str) -> list[str]:
    r"""Find dated historical notes that were rewritten to name the next draft.

    The freeze rehearsal must inspect every changed UTF-8 text file, not just Markdown:
    round logs and other disclosure ledgers may be .txt files. A dated note is
    historical evidence and must not be rewritten when the next draft is created.

    >>> import tempfile
    >>> with tempfile.TemporaryDirectory() as directory:
    ...     root = Path(directory)
    ...     _ = (root / "round.txt").write_text("**2026-12-01 追記**: ACD-9.10-DRAFT.txt\n", encoding="utf-8")
    ...     historical_rewrite_paths(root, ["round.txt"], "ACD-9.10-DRAFT.txt", "2026-12-15")
    ['round.txt:1 (2026-12-01)']
    >>> with tempfile.TemporaryDirectory() as directory:
    ...     root = Path(directory)
    ...     _ = (root / "round.txt").write_text("**2026-12-20 追記**: ACD-9.10-DRAFT.txt\n", encoding="utf-8")
    ...     historical_rewrite_paths(root, ["round.txt"], "ACD-9.10-DRAFT.txt", "2026-12-15")
    []
    """
    rewritten = []
    for rel in paths:
        path = tree / rel
        if not path.exists():
            continue
        try:
            lines = path.read_text(encoding="utf-8").split("\n")
        except UnicodeDecodeError:
            continue
        for n, line in enumerate(lines, 1):
            for hit in re.finditer(re.escape(nxt_draft), line):
                marks = re.findall(r"(\d{4}-\d{2}-\d{2})[^|]{0,12}?(?:追記|訂正)", line[:hit.start()])
                if marks and marks[-1] < today:
                    rewritten.append(f"{rel}:{n} ({marks[-1]})")
    return rewritten


def rehearse(tree: Path) -> list[str]:
    # 調べるのはコピー先の HEAD。呼出元の未commit変更を期待値へ混ぜない。
    drafts = [p for p in sorted((tree / "LICENSES").glob("ACD-*-DRAFT.txt"))
              if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1:
        return [f"予行の tree の作業中の草案が 1 つに定まらない: {[p.name for p in drafts]}"]
    version = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", drafts[0].name)
    applied_match = applied_acd_match((tree / "LICENSE").read_text(encoding="utf-8"))
    if not version or not applied_match:
        return ["予行の tree から確定前の草案版または適用版を読めない"]
    ver, applied = version.group(1), applied_match.group(1)
    # 確定後は草案と外の一覧が次版への案内に替わるので、予行の tree 自身から書換え前の全文を持つ (#5809)。
    from _lib_draft_counts import with_changes
    draft = with_changes(drafts[0])
    if "-" * 80 + "\n" not in draft:
        return [f"ACD-{ver} の草案ヘッダの終端が無い"]
    header = draft.split("-" * 80 + "\n", 1)[0]
    # 予行は確定の仕組みが届くかを見るので、提出の前提 (段 6b の 30 日・ゲート 6c) は外す (2026-11-20: 前提の止めが入った後、
    #   予行は毎週ここで止まり、仕組みの壊れを見ていなかった)。前提の止めそのものは prepare_version_freeze の gate が持つ
    # CI の UTC を予行の基準に採り、date.today() を使う子の検査も同じ日付に揃える。
    freeze_day = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    rehearsal_env = dict(os.environ, TZ="UTC")
    sys.path.insert(0, str(tree / ".github" / "scripts"))
    from _lib_freeze_extra_lists import extra_lists, appendix_file
    extras = {p.name: p.read_text(encoding="utf-8") for p in extra_lists(tree / "LICENSES", ver)}
    from _lib_freeze_extra_lists import merged_lists
    merged = [p.name for p in merged_lists(tree / "LICENSES", ver)]  # 議題 93: 草案ヘッダへ差し戻す冊 (FROM-<直前の版>)
    tool = subprocess.run([sys.executable, ".github/scripts/prepare_version_freeze.py", "--date", freeze_day,
                           "--not-for-submission", "--rehearsal"],
                          cwd=tree, text=True, capture_output=True, env=rehearsal_env)
    if tool.returncode != 0:
        # 止めの行 (STOP: …) から先を出す (2026-12-13: 末尾 300 字だけを出し、一覧の途中の 1 行 (Check 464b の E53) を原因のように見せた ——
        #   本当の止めは「既知の版切替と関係のない mutation の anchor が壊れた: Check 468al …」だった)
        msg = tool.stderr or tool.stdout
        at = msg.rfind("STOP:")
        return [f"確定の道具が止まった: {msg[at:at + 600] if at >= 0 else msg[-300:]}"]
    # 確定の日の probe の一行 (2026-11-24): 規則が出力から消えると、確定の日に probe を回す手掛かりが無くなる
    if "gh workflow run mutation-probe.yml" not in tool.stdout:
        return ["確定の道具の出力に、確定の日に mutation-probe を回す一行 (PROBE_LINE) が無い"]
    # 付録に変更の一覧の箇条が逐語で入ったか (2026-11-20・30: 一覧を草案の外 CHANGES-ACD-N.M.txt へ出した後、道具が草案の
    #   ファイルだけを読むと付録から一覧が落ちる)。箇条が一つ残るだけでも旧照合は通った。外の CHANGES も戻した事前の全文と照らす (#5809)
    # 逐語の付録は別の冊 (議題 91・ACD-<版>-CHANGELIST-APPENDIX.md)。凍結の冒頭と一覧の pointer がその冊を名指すかも照らす
    from _lib_freeze_extra_lists import appendix_volume_name
    vol = tree / "LICENSES" / appendix_volume_name(ver)
    if not vol.exists():
        return [f"確定した ACD-{ver} の付録の冊 {vol.name} が作られていない"]
    cl = vol.read_text(encoding="utf-8")
    if (miss := volume_named_problem(tree / "LICENSES", ver, vol.name)):
        return [miss]
    problem = appendix_problem(cl, header)
    if problem:
        return [f"確定した ACD-{ver} の CHANGELIST: {problem}"]
    # 2 つ目以降の差の一覧 (議題 80) も、確定直前の全文が付録に逐語で入り、file は pointer になったか
    for name, text in extras.items():
        sec = re.split(rf"(?m)^## 付録: 確定時点の {re.escape(name)}（逐語）[ \t]*$",
                       (tree / "LICENSES" / appendix_file(ver, name)).read_text(encoding="utf-8"))
        if len(sec) != 2 or re.findall(r"(?ms)^```\n(.*?)^```[ \t]*$", re.split(r"(?m)^## ", sec[1], 1)[0]) != [text.rstrip() + "\n"]:
            return [f"確定した ACD-{ver} の {appendix_file(ver, name)}: {name} の付録が確定直前の全文と一致しない"]
        if "THIS LIST HAS BEEN FROZEN" not in (tree / "LICENSES" / name).read_text(encoding="utf-8").split("\n", 1)[0]:
            return [f"{name} が確定の後も作業中の一覧のまま"]
    for name in merged:  # 差し戻した冊は付録の冊に草案ヘッダとして入り、確定で pointer になる
        if "THIS LIST HAS BEEN FROZEN" not in (tree / "LICENSES" / name).read_text(encoding="utf-8").split("\n", 1)[0]:
            return [f"{name} (草案ヘッダへ差し戻した一覧・議題 93) が確定の後も作業中の一覧のまま"]
    major, minor = ver.split(".")
    if not (tree / "LICENSES" / f"CHANGES-ACD-{major}.{int(minor) + 1}.txt").exists():
        return [f"次版の変更の一覧 CHANGES-ACD-{major}.{int(minor) + 1}.txt が作られていない"]
    for name in ("LICENSE", "llms-full.txt"):
        if not re.search(rf"this\s+repository\s+applied\s+{re.escape(applied)}\b", (tree / name).read_text(encoding="utf-8")):
            return [f"{name} の適用の履歴が前の版 {applied} を述べていない"]
    # 日付つきの追記・訂正の中の歴史を書き換えていないか (2026-11-23・cd が見つけた: 道具が「**2026-10-29 追記**: … いまの作業場は
    #   `ACD-1.4-DRAFT.txt`」を 1.5 へ置換していた)。次版の草案は確定の日に生まれるので、それより前の日付の印に続く同じ行の中で
    #   次版の草案を名指すのは書き換えられた歴史である。468k は行の最後の名前しか見ないので、consistency では見えない
    today = freeze_day
    nxt_draft = f"ACD-{major}.{int(minor) + 1}-DRAFT.txt"
    rewritten = historical_rewrite_paths(
        tree,
        list(filter(None, git("diff", "-z", "--name-only", "HEAD", cwd=tree).split("\\0"))),
        nxt_draft,
        today,
    )
    if rewritten:
        return [f"確定の道具が日付つきの追記の中の作業場の名前を {nxt_draft} へ書き換えた: {rewritten[:5]}"]
    git("add", "--", *filter(None, git("ls-files", "-z", "--others", "--exclude-standard", cwd=tree).split("\0")), cwd=tree)
    check = subprocess.run([sys.executable, ".github/scripts/check_repository_consistency.py"], cwd=tree, text=True, capture_output=True, env=rehearsal_env)
    out = check.stdout + check.stderr
    if "Traceback" in out:
        return [f"consistency が traceback で止まった: {out[-300:]}"]
    execution_problem = consistency_execution_problem(check.returncode, out)
    if execution_problem:
        return [execution_problem]
    # errors.append で記録した Check は途中の ERROR 行を持たないので、最終集計も読む。
    messages = re.findall(r"^(?:ERROR: |  ::error::)Check (\S+?)(?: \([^)]*\))?:\s*(.*)$", out, re.M)
    red = {number for number, _ in messages}
    print(f"確定の直後の RED: {sorted(red)}")
    # 確定の直後に鳴る ADVISORY も、人が読むものとして先に出す (2026-11-30・7e の依頼): 予行は RED だけで成否を決めるので、確定の日に
    #   初めて鳴る warning (例: 464b は適用した版の逐条を `ACD-<版>.clause-reference*.md` の名で探し、1.5 の逐条がまだ
    #   `-CLAUSE-REFERENCE-DRAFT` の名なら「見つからない」と鳴る) は、確定の日まで誰も見ない。成否は変えない
    _warns = [ln.strip()[len("::warning::"):][:220] for ln in out.splitlines() if ln.strip().startswith("::warning::")]
    if _warns:
        print(f"確定の直後の ADVISORY ({len(_warns)} 件・人が読む・予行の成否は変えない):")
        for _w in _warns[:8]:
            print(f"  - {_w}")
    # どの face で止まったかを 1 行で添える (2026-11-26・3f の条件・議題 36): 「一覧の外の RED: Check 468」だけでは帰属に二分探索が要った
    first = {n: next(message[:260] for number, message in messages if number == n) for n in red}
    problems = [f"一覧の外の RED: Check {n} —— {first[n]}" for n in sorted(red - EXPECTED - branch_expected(out, red))]
    problems += unexpected_count_failures(messages)
    m362 = re.search(r"^(?:ERROR: |  ::error::)Check 362: orphaned mutation find-anchor\(s\) \((\d+) 件\): (.*)$", out, re.M)
    if "362" in red and not m362:
        problems.append("Check 362 の RED の形が読めない (名指された mutation を照合できない)")
    elif m362:
        # 362 の文は先頭の 5 件しか名指さないので、全件は確定の道具が出す一覧 (orphan_mutations の "  - <名>") から読む (2026-11-20)
        names = [ln[4:] for ln in tool.stdout.splitlines() if ln.startswith("  - Check ")]
        # 作業中の版のファイル (CHANGELIST・CHANGES・逐条の下書き・記述子の下書き) を打つ mutation は、確定で次版の空のファイルに
        #   替わるので的を外す (道具がCheck/pathの組で退役候補を限定する)。適用版の説明の既知の修復候補は別に出す。予行が見るのは、362 の orphan がすべて道具の一覧に在ること
        #   (一覧の外の orphan = 道具が知らずに壊した anchor)。2026-11-20 に 18 件 (468n・468y・468z・471 (d)・460 (x)・444・498 …)
        if len(names) != int(m362.group(1)):
            problems.append(f"Check 362 の orphan {m362.group(1)} 件と、確定の道具が既知の退役・修復候補に出した一覧 {len(names)} 件が合わない "
                            "(道具の一覧の外で anchor が壊れた)")
    return problems


def rehearsal_tree_selftest_errors() -> list[str]:
    """Different caller and disposable trees must not exchange draft or licence identities."""
    from unittest.mock import patch

    errors = []
    header = "Synthetic draft\n  Changes in this draft\n    * Synthetic change\n\n"
    for caller_version, caller_applied in (("9.9", "ACD-9.8"), ("8.1", "ACD-8.0")):
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            caller, target = parent / "caller", parent / "target"
            for root, version, applied in ((caller, caller_version, caller_applied), (target, "9.9", "ACD-9.8")):
                (root / "LICENSES").mkdir(parents=True)
                (root / "LICENSES" / f"ACD-{version}-DRAFT.txt").write_text(header + "-" * 80 + "\nSynthetic body\n", encoding="utf-8")
                (root / "LICENSE").write_text(f"SPDX-License-Identifier: LicenseRef-{applied}\n", encoding="utf-8")
            (target / "LICENSES/ACD-9.9-CHANGELIST-APPENDIX.md").write_text(  # 付録は別の冊 (議題 91)
                "## 付録: 確定時点の草案ヘッダ（逐語）\n\n```\n" + header.rstrip() + "\n```\n", encoding="utf-8")
            (target / "LICENSES/CHANGES-ACD-9.10.txt").write_text("Synthetic next list\n", encoding="utf-8")

            def fake_run(command, **kwargs):
                if "prepare_version_freeze.py" in command[1]:
                    for name in ("LICENSE", "llms-full.txt"):
                        (target / name).write_text("Until today this repository applied ACD-9.8\n", encoding="utf-8")
                    return subprocess.CompletedProcess(command, 0, "gh workflow run mutation-probe.yml\n", "")
                return subprocess.CompletedProcess(command, 0, "Repository consistency check passed — all invariants hold.\n", "")

            with patch.dict(globals(), {"ROOT": caller}), patch(__name__ + ".git", return_value=""), \
                    patch(__name__ + ".subprocess.run", side_effect=fake_run):
                result = rehearse(target)
            if result:
                errors.append(f"rehearsal copied tree {caller_version}: {result}")
            if (caller / "LICENSE").read_text(encoding="utf-8") != f"SPDX-License-Identifier: LicenseRef-{caller_applied}\n":
                errors.append("rehearsal changed the caller")
    return errors


def main() -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_git_guard import require_unambiguous_origin
    require_unambiguous_origin()  # origin/main が古い作業 branch に解決されないこと (2026-11-23)
    with tempfile.TemporaryDirectory() as parent:
        tree = Path(parent) / "rehearsal"
        git("worktree", "add", "--detach", "--quiet", str(tree), "HEAD")
        try:
            problems = rehearse(tree)
        finally:
            git("worktree", "remove", "--force", str(tree))
    for problem in problems:
        print(f"ERROR: {problem}")
    if not problems:
        print("OK: 確定の道具は確定まで届き、残る RED は人が読む一覧の中に収まった")
    return 1 if problems else 0


if __name__ == "__main__":
    # --help は本処理を走らせずに docstring を出して終わる (2026-11-30・d7: 25 本の道具が --help で本処理を走らせていた —— 書き込む道具も含む)
    import sys as _sys_help
    if any(_a in ("-h", "--help") for _a in _sys_help.argv[1:]):
        print(__doc__ or 'rehearse_version_freeze.py (docstring なし)')
        _sys_help.exit(0)
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10 or later is required")
    sys.exit(main())