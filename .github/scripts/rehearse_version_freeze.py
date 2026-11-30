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

import datetime
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# 確定の直後に残って正しい RED。直し方は docs/files/.github/scripts/prepare_version_freeze.py.md の表にある。
# 2026-11-20: 予行が提出の前提の止め (段 6b) で毎週止まっていた間に、確定の道具が「人が直す」と出す 460 (x) (B3 の見出しの
#   「N.M 草案は」) と、版に固有の anchor を持つ 444・468x・498 の mutation が加わっていた (main でも同じ RED を確かめた)
EXPECTED = {"362", "444m", "460"}
# 362 は番号が同じまま別の mutation の anchor でも RED になるので、orphan の数が確定の道具の一覧の数と同じかを見る。
#   2026-11-08 の予行で、Check 496 の mutation が空の次版 CHANGELIST を指して 362 に加わっていたが、番号では見えなかった。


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
    if any(not re.match(r"Check \S+?:", error) for error in errors):
        return "consistency の失敗集計に、Check 番号を読めないエラーがある"
    return None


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
    """
    parts = re.split(r"(?m)^## 付録: 確定時点の草案ヘッダ（逐語）[ \t]*$", changelist)
    if len(parts) != 2:
        return "逐語の付録の見出しが一つに定まらない"
    blocks = re.findall(r"(?ms)^```\n(.*?)^```[ \t]*$", parts[1])
    if len(blocks) != 1:
        return "逐語の付録の fenced block が一つに定まらない"
    if blocks[0] != header.rstrip() + "\n":
        return "逐語の付録が確定直前の草案ヘッダ（外に置いた変更一覧を含む）と一致しない"
    return None


def rehearse(tree: Path) -> list[str]:
    # 確定後は草案と外の一覧が次版への案内に替わるので、予行の tree 自身から書換え前の全文を持つ。
    from _lib_draft_counts import with_changes
    drafts = [p for p in sorted((tree / "LICENSES").glob("ACD-*-DRAFT.txt"))
              if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]]
    if len(drafts) != 1 or not re.fullmatch(r"ACD-\d+\.\d+-DRAFT.txt", drafts[0].name):
        return [f"予行の木の作業中の草案が一つに定まらない: {[p.name for p in drafts]}"]
    ver = drafts[0].name.removeprefix("ACD-").removesuffix("-DRAFT.txt")
    draft = with_changes(drafts[0])
    if "-" * 80 + "\n" not in draft:
        return [f"ACD-{ver} の草案ヘッダの終端が無い"]
    header = draft.split("-" * 80 + "\n", 1)[0]
    # 予行は確定の仕組みが届くかを見るので、提出の前提 (段 6b の 30 日・ゲート 6c) は外す (2026-11-20: 前提の止めが入った後、
    #   予行は毎週ここで止まり、仕組みの壊れを見ていなかった)。前提の止めそのものは prepare_version_freeze の gate が持つ
    tool = subprocess.run([sys.executable, ".github/scripts/prepare_version_freeze.py", "--date", datetime.date.today().isoformat(),
                           "--not-for-submission", "--rehearsal"],
                          cwd=tree, text=True, capture_output=True)
    if tool.returncode != 0:
        return [f"確定の道具が止まった: {(tool.stderr or tool.stdout)[-300:]}"]
    # 確定の日の probe の一行 (2026-11-24): 規則が出力から消えると、確定の日に probe を回す手掛かりが無くなる
    if "gh workflow run mutation-probe.yml" not in tool.stdout:
        return ["確定の道具の出力に、確定の日に mutation-probe を回す一行 (PROBE_LINE) が無い"]
    # 箇条が一つ残るだけでも旧照合は通った。外の CHANGES も戻した事前の全文と照らす。
    cl = (tree / "LICENSES" / f"ACD-{ver}-CHANGELIST.md").read_text(encoding="utf-8")
    problem = appendix_problem(cl, header)
    if problem:
        return [f"確定した ACD-{ver} の CHANGELIST: {problem}"]
    major, minor = ver.split(".")
    if not (tree / "LICENSES" / f"CHANGES-ACD-{major}.{int(minor) + 1}.txt").exists():
        return [f"次版の変更の一覧 CHANGES-ACD-{major}.{int(minor) + 1}.txt が作られていない"]
    applied = re.search(r"^SPDX-License-Identifier: (\S+)$", (ROOT / "LICENSE").read_text(encoding="utf-8"), re.M).group(1)
    for name in ("LICENSE", "llms-full.txt"):
        if not re.search(rf"this\s+repository\s+applied\s+{re.escape(applied)}\b", (tree / name).read_text(encoding="utf-8")):
            return [f"{name} の適用の履歴が前の版 {applied} を述べていない"]
    # 日付つきの追記・訂正の中の歴史を書き換えていないか (2026-11-23・cd が見つけた: 道具が「**2026-10-29 追記**: … いまの作業場は
    #   `ACD-1.4-DRAFT.txt`」を 1.5 へ置換していた)。次版の草案は確定の日に生まれるので、それより前の日付の印に続く同じ行の中で
    #   次版の草案を名指すのは書き換えられた歴史である。468k は行の最後の名前しか見ないので、consistency では見えない
    today = datetime.date.today().isoformat()
    nxt_draft = f"ACD-{major}.{int(minor) + 1}-DRAFT.txt"
    rewritten = []
    for path in git("diff", "--name-only", "HEAD", cwd=tree).split():
        if not path.endswith(".md") or not (tree / path).exists():
            continue
        for n, line in enumerate((tree / path).read_text(encoding="utf-8").split("\n"), 1):
            for hit in re.finditer(re.escape(nxt_draft), line):
                marks = re.findall(r"(\d{4}-\d{2}-\d{2})[^|]{0,12}?(?:追記|訂正)", line[:hit.start()])
                if marks and marks[-1] < today:
                    rewritten.append(f"{path}:{n} ({marks[-1]})")
    if rewritten:
        return [f"確定の道具が日付つきの追記の中の作業場の名前を {nxt_draft} へ書き換えた: {rewritten[:5]}"]
    git("add", "--", *git("ls-files", "--others", "--exclude-standard", cwd=tree).split(), cwd=tree)
    check = subprocess.run([sys.executable, ".github/scripts/check_repository_consistency.py"], cwd=tree, text=True, capture_output=True)
    out = check.stdout + check.stderr
    if "Traceback" in out:
        return [f"consistency が traceback で止まった: {out[-300:]}"]
    execution_problem = consistency_execution_problem(check.returncode, out)
    if execution_problem:
        return [execution_problem]
    # errors.append で記録した Check は途中の ERROR 行を持たないので、最終集計も読む。
    messages = re.findall(r"^(?:ERROR: |  ::error::)Check (\S+?):\s*(.*)$", out, re.M)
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
    problems = [f"一覧の外の RED: Check {n} —— {first[n]}" for n in sorted(red - EXPECTED)]
    m362 = re.search(r"^(?:ERROR: |  ::error::)Check 362: orphaned mutation find-anchor\(s\) \((\d+) 件\): (.*)$", out, re.M)
    if "362" in red and not m362:
        problems.append("Check 362 の RED の形が読めない (名指された mutation を照合できない)")
    elif m362:
        # 362 の文は先頭の 5 件しか名指さないので、全件は確定の道具が出す一覧 (orphan_mutations の "  - <名>") から読む (2026-11-20)
        names = [ln[4:] for ln in tool.stdout.splitlines() if ln.startswith("  - Check ")]
        # 作業中の版のファイル (CHANGELIST・CHANGES・逐条の下書き・記述子の下書き) を打つ mutation は、確定で次版の空のファイルに
        #   替わるので的を外す (道具が退役の候補として名を出す)。予行が見るのは、362 の orphan がすべて道具の一覧に在ること
        #   (一覧の外の orphan = 道具が知らずに壊した anchor)。2026-11-20 に 18 件 (468n・468y・468z・471 (d)・460 (x)・444・498 …)
        if len(names) != int(m362.group(1)):
            problems.append(f"Check 362 の orphan {m362.group(1)} 件と、確定の道具が退役の候補に出した一覧 {len(names)} 件が合わない "
                            "(道具の一覧の外で anchor が壊れた)")
    return problems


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
