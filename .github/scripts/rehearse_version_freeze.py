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


def freeze_orphan_groups(mutations: list[dict], root: Path, draft: Path, applied: str) -> dict[str, list[str]]:
    """退役は次版へ切り替わる文書とCheckの組に限り、外向きの修復とは分ける。"""
    from mutation_samples_common import find_spans
    match = re.fullmatch(r"ACD-(\d+\.\d+)-DRAFT\.txt", draft.name)
    version = match.group(1) if match else "UNRESOLVED"
    retired = {
        f"LICENSES/ACD-{version}-CHANGELIST.md": {"468x", "468z"},
        f"LICENSES/CHANGES-ACD-{version}.txt": {"468b", "504"},
        f"LICENSES/ACD-{version}-EARLY-CLARITY-TRIAL.md": {"468y"},
        f"LICENSES/ACD-{version}-GATE.md": {"504"},
        f"LICENSES/ACD-{version}-CLAUSE-REFERENCE-DRAFT.md": {"468y"},
    }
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
            ("460 (x)", "LICENSES/ACD-OSI-BOTTLENECKS.md", f"（**確定した {applied} は題名から "),
        } or (code == "464b" and rel == f"LICENSES/{applied}.clause-reference.md" and not path.exists()))
        kind = "retire" if code in retired.get(rel, set()) else "repair" if repair else "unexpected"
        groups[kind].append(mutation["name"])
    return groups


def report_freeze_orphans(mutations: list[dict], root: Path, draft: Path, applied: str) -> int:
    groups = freeze_orphan_groups(mutations, root, draft, applied)
    for kind, explanation in (("retire", "次版の空の文書を打つ退役候補"),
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
        ("next-trial", "468y", "LICENSES/ACD-1.6-EARLY-CLARITY-TRIAL.md", "missing", None, "retire"),
        ("next-gate", "504", "LICENSES/ACD-1.6-GATE.md", "missing", None, "retire"),
        ("next-reference", "468y", "LICENSES/ACD-1.6-CLAUSE-REFERENCE-DRAFT.md", "missing", None, "retire"),
        ("reviewers", "444m", "LICENSES/REVIEWERS.md", "(ACD-1.5 is the one this repository applies)", "", "repair"),
        ("b3", "460 (x)", "LICENSES/ACD-OSI-BOTTLENECKS.md", "（**確定した ACD-1.5 は題名から ", "", "repair"),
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


def rehearse(tree: Path) -> list[str]:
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
    # 付録に変更の一覧の箇条が逐語で入ったか (2026-11-20・30: 一覧を草案の外 CHANGES-ACD-N.M.txt へ出した後、道具が草案の
    #   ファイルだけを読むと付録から一覧が落ちる)。確定した版は作業中の草案の版 (予行の木の前の状態) から読む
    ver = re.match(r"ACD-(\d+\.\d+)-DRAFT", next(p for p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt"))
                                                if "HAS BEEN FROZEN" not in p.read_text(encoding="utf-8").split("\n", 1)[0]).name).group(1)
    cl = (tree / "LICENSES" / f"ACD-{ver}-CHANGELIST.md").read_text(encoding="utf-8")
    app = cl.split("## 付録: 確定時点の草案ヘッダ（逐語）", 1)[-1] if "## 付録: 確定時点の草案ヘッダ（逐語）" in cl else ""
    # 状態の箇条 ("    * It has had no legal review") も同じ形なので、「Changes in this draft」より後の箇条だけを数える
    lst = app.split("Changes in this draft", 1)[1] if "Changes in this draft" in app else ""
    if len(re.findall(r"^    \* (?!ACD-\d+\.\d+: )", lst, re.M)) == 0:
        return [f"確定した ACD-{ver} の CHANGELIST の付録に、変更の一覧の箇条が無い (草案の外の一覧を写していない)"]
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
    red = {m.group(1) for m in re.finditer(r"^ERROR: Check (\S+?):", out, re.M)}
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
    first = {n: next((ln[len(f"ERROR: Check {n}: "):][:260] for ln in out.splitlines() if ln.startswith(f"ERROR: Check {n}:")), "")
             for n in red}
    problems = [f"一覧の外の RED: Check {n} —— {first[n]}" for n in sorted(red - EXPECTED)]
    m362 = re.search(r"^ERROR: Check 362: orphaned mutation find-anchor\(s\) \((\d+) 件\): (.*)$", out, re.M)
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
