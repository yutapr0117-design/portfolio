#!/usr/bin/env python3
"""record_read.py — スレッドを読んだ記録を、READ-THREADS・census・AS-OF・READ-THREADS-LOG へ 1 回で通す。

**なぜ在るか (2026-11-15・2f の依頼)**: 読了のたびに同じ 4 段を手で書いていた (毎回同じ python を手で書き直した)。
(1) READ-THREADS.txt に「会話の始まりの日付<TAB>件名」の行を日付の位置へ足す (会話を読んだときだけ)、
(2) `census_decision_statements.py threads --pin` を回して候補・読了・残りの数を得る、
(3) AS-OF.md の「未読スレッドの残り」のセルの日付・件数・「直近の 1 件」を入れ替える、
(4) 前の「直近の 1 件」を READ-THREADS-LOG.md の先頭 (今日の見出しの下) へ下ろす。
Check 498 (h) は AS-OF の件数を READ-THREADS と THREAD-CANDIDATES から導出して照らすので、(1) と (3) の食い違いは RED になる。

使い方:
    DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/record_read.py \\
        --start 2018-06-04 --subject "Some notes for license submitters" \\
        --entry '"Some notes for license submitters"（`license-review` 2018-06）を `review-readings-2.md` §1.224 へ（…）'
    --entry は単一引用符で渡す (二重引用符だと zsh が `…` を command substitution として評価し、消える・2f が踏んだ)。
    --entry は空欄・改行・制御文字を含まない一行とする。AS-OF へ書くときの | は \\| として渡す。
    --no-thread を付けると (1) を飛ばす (会話を読んだのではなく、通だけを引いたとき・件数は動かない)。--dry-run は書かない。
    --log-only は AS-OF の直近の 1 件を動かさず、LOG にだけ 1 項目を足す (読んだが新しい論点の無い会話をまとめた項目など・
    件数は直す)。候補の数が変わったら、項目の末尾に「候補は X → Y・今回の census による再集計」を書き足す。
    候補の増減には写しの更新も含まれるので、件数差だけから読了による増加とは決めない。
"""
from __future__ import annotations

import argparse
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
L = ROOT / "LICENSES"


def require_read_target(start: str, subject: str, through: str | None = None) -> str | None:
    """開始日・件名で選んだ会話のどの通までかを UTC で返す。読んだ事実の証明ではない。"""
    from census_decision_statements import conversations, title_key
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", start):
        raise ValueError("--start は YYYY-MM-DD の会話の開始日で指定する")
    datetime.date.fromisoformat(start)
    if any(c in subject for c in "\n\r\t"):
        raise ValueError("--subject は会話1本の件名を1行で指定する")
    key = title_key(subject)
    groups = conversations().get(key, [])
    matches = [group for group in groups if group[0] == start]
    if len(matches) != 1:
        raise ValueError(f"取得済みのアーカイブに開始日と件名が一致する会話が一意に無い: {start} {subject!r}。"
                         "read_thread.py と同じ会話の完全な件名・start を確認する")

    _, last, messages = matches[0]
    if through is None:
        return last.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ") if last else None

    from _lib_census_rows import THROUGH
    if not THROUGH.fullmatch(through):
        raise ValueError("--through は UTC の YYYY-MM-DDTHH:MMZ または YYYY-MM-DDTHH:MM:SSZ で指定する")
    fmt = "%Y-%m-%dT%H:%M:%SZ" if through.count(":") == 2 else "%Y-%m-%dT%H:%MZ"
    if not any(m[0] is not None and m[0].astimezone(datetime.timezone.utc).strftime(fmt) == through
               for m in messages):
        raise ValueError(f"--through {through} に一致する通が指定の会話に無い")
    return through


def target_selftest() -> int:
    """一時 mbox の会話同定と、失敗時に書込みへ進まない実 main の対照。"""
    import contextlib
    import io
    from unittest.mock import patch
    import census_decision_statements as c
    cases = (("exact", "2026-11-01", "Valid review subject", True),
             ("reply-prefix", "2026-11-01", "Re: Valid review subject", True),
             ("unknown", "2026-11-01", "Mistyped review subject", False),
             ("wrong-start", "2026-10-31", "Valid review subject", False),
             ("partial-title", "2026-11-01", "Valid review", False),
             ("bad-date", "2026-02-30", "Valid review subject", False),
             ("multiple-lines", "2026-11-01", "Valid review subject\nOther subject", False))
    bad = []
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        cache = root / "cache"
        cache.mkdir()
        (cache / "license-review-2026-November.txt").write_text(
            "From example at example.invalid  Sun Nov  1 00:00:00 2026\n"
            "From: example at example.invalid (Example)\nDate: Sun, 01 Nov 2026 00:00:00 +0000\n"
            "Subject: Valid review subject\n\nA synthetic source body.\n", encoding="utf-8")
        before = {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}
        with patch.object(c, "CACHE", cache), patch.dict(main.__globals__, ROOT=root, L=root / "LICENSES"):
            for label, start, subject, valid in cases:
                try:
                    require_read_target(start, subject)
                    accepted = True
                except ValueError:
                    accepted = False
                if accepted != valid:
                    bad.append(label + ": identity")
                if not valid:
                    with contextlib.redirect_stdout(io.StringIO()):
                        rc = main(["--entry", "synthetic target control", "--start", start, "--subject", subject])
                    after = {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}
                    if rc != 2 or after != before:
                        bad.append(label + ": write boundary")
    print(f"target self-test: {len(cases) - len(bad)} passed / {len(cases)}")
    for problem in bad:
        print(problem, file=sys.stderr)
    return 1 if bad else 0


def atomic_write(path: Path, data: bytes) -> None:
    """1つのfileは同じdirの一時fileから置き換え、途中のbytesを見せない。"""
    mode = path.stat().st_mode & 0o777 if path.exists() else 0o644
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
            temporary = Path(out.name)
            out.write(data)
        temporary.chmod(mode)
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def commit_updates(changes: dict[Path, bytes], before: dict[Path, bytes | None]) -> None:
    """計画中に変わったfileには書かず、書込途中の例外は書いたfileを戻して伝える。"""
    for path, original in before.items():
        current = path.read_bytes() if path.exists() else None
        if current != original:
            raise RuntimeError(f"計画中に {path.name} が変わった。新しい状態でやり直す")
    written = []
    try:
        for path, data in changes.items():
            atomic_write(path, data)
            written.append(path)
    except BaseException as exc:
        failed = []
        for path in reversed(written):
            try:
                if before[path] is None:
                    path.unlink(missing_ok=True)
                else:
                    atomic_write(path, before[path])
            except OSError as restore:
                failed.append(f"{path}: {restore}")
        if failed:
            raise RuntimeError(f"書込失敗後の復旧にも失敗: {failed}") from exc
        raise


def staged_record(o: argparse.Namespace) -> int:
    """census・AS-OF・LOG・行数表の更新を全部一時ツリーで完了してから反映する。"""
    from census_decision_statements import read_threads_file_for, split_files, READ_THREADS_SPLIT
    rt = read_threads_file_for(o.start or "0000", ROOT / "LICENSES")
    targets = {rt, ROOT / "LICENSES/AS-OF.md", ROOT / "LICENSES/READ-THREADS-LOG.md",
               ROOT / "docs/architecture/file-size-budget.md",
               ROOT / "LICENSES/THREAD-CANDIDATES.txt", ROOT / f"LICENSES/THREAD-CANDIDATES-{READ_THREADS_SPLIT}.txt"}
    targets.update(split_files("THREAD-CANDIDATES", ROOT / "LICENSES"))
    before = {p: p.read_bytes() if p.exists() else None for p in targets}
    cache = Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", "archive-cache")).expanduser()
    env = {**os.environ, "DOSSIER_ARCHIVE_CACHE": str(cache.resolve() if cache.is_absolute() else (ROOT / cache).resolve())}
    with tempfile.TemporaryDirectory(prefix="record-read-") as temporary:
        stage = Path(temporary)
        shutil.copytree(ROOT / "LICENSES", stage / "LICENSES")
        shutil.copytree(ROOT / ".github/scripts", stage / ".github/scripts", ignore=shutil.ignore_patterns("__pycache__"))
        (stage / "docs/architecture").mkdir(parents=True)
        shutil.copyfile(ROOT / "docs/architecture/file-size-budget.md", stage / "docs/architecture/file-size-budget.md")
        # censusは追跡された分析文書だけを読む。元のindexと同じLICENSESの集合を一時indexへ入れる。
        tracked = subprocess.run(["git", "ls-files", "-z", "LICENSES"], cwd=ROOT, capture_output=True, check=True).stdout
        subprocess.run(["git", "init", "-q", str(stage)], capture_output=True, check=True)
        subprocess.run(["git", "add", "--pathspec-from-file=-", "--pathspec-file-nul"], cwd=stage,
                       input=tracked, capture_output=True, check=True)
        code = record_in_tree(o, stage, env)
        if code:
            return code
        changes = {p: (stage / p.relative_to(ROOT)).read_bytes() for p in sorted(targets)
                   if (stage / p.relative_to(ROOT)).read_bytes() != before[p]}
        if o.dry_run:
            print("dry-run: 追加後の件数と更新を一時ツリーで確かめた。元のfileには何も書かない")
            return 0
        commit_updates(changes, before)
    print("書いた (行数の表も直した)。verify で Check 498 (h) を確かめる")
    return 0


def utc_today() -> datetime.date:
    """記録に書く日付は UTC で数える。"""
    return datetime.datetime.now(datetime.timezone.utc).date()


def reading_date_problem(o: argparse.Namespace, today: datetime.date) -> str | None:
    """読了日を証拠へ書く前に、暦日と会話の開始日との順序を確かめる。"""
    try:
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", o.date):
            raise ValueError
        day = datetime.date.fromisoformat(o.date)
    except ValueError:
        return f"--date {o.date!r} は実在する YYYY-MM-DD の日付でない"
    if day > today:
        return f"--date {o.date} は実行日 {today} より後の読了を述べている"
    if not o.no_thread:
        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", o.start):
                raise ValueError
            start = datetime.date.fromisoformat(o.start)
        except ValueError:
            return f"--start {o.start!r} は実在する YYYY-MM-DD の日付でない"
        if start > day:
            return f"--date {o.date} は会話の開始日 {o.start} より前"
    return None


def entry_problem(entry: str, *, in_table: bool) -> str:
    """AS-OF の一セルと LOG の一項目へ、そのまま書ける入力だけを受け付ける。"""
    if not entry.strip():
        return "--entry は空欄にせず、記録する内容を一段落で指定する"
    if any(ord(char) < 32 or ord(char) == 127 for char in entry):
        return "--entry に改行・tab・制御文字は使えない。一段落を一行で指定する"
    # 道具が「YYYY-MM-DD に 」を頭に付ける (2026-12-22・機械層): 日付から書いた entry が「2026-12-22 に 2026-12-22 に」と 2 重になった
    #   (PR 10799 の AS-OF の直近の 1 件と LOG の 4 項目)
    if re.match(r"\s*\d{4}-\d{2}-\d{2}\s*に", entry):
        return "--entry は日付から書かない —— 道具が「YYYY-MM-DD に 」を頭に付ける（日付の後ろの本文だけを渡す）"
    if in_table:
        backslashes = 0
        for char in entry:
            if char == "|" and backslashes % 2 == 0:
                return r"--entry の表区切り | は \| として渡す（code span の中も同じ）"
            backslashes = backslashes + 1 if char == "\\" else 0
    return ""


def main(argv: list[str]) -> int:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_git_guard import require_unambiguous_origin
    require_unambiguous_origin()  # origin/main が古い作業 branch に解決されないこと (2026-11-23)
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--entry", required=True, help="直近の 1 件の本文 (「YYYY-MM-DD に 」の後ろ)。単一引用符で渡す (` を含むため)")
    ap.add_argument("--start", help="会話の始まりの日付 (census の start・READ-THREADS の行の日付)")
    ap.add_argument("--subject", help="件名 (アーカイブのとおり)")
    ap.add_argument("--no-thread", action="store_true", help="会話を読んだのではない (READ-THREADS に足さない)")
    ap.add_argument("--log-only", action="store_true",
                    help="AS-OF の直近の 1 件は動かさず、LOG にだけ 1 項目を足す (新しい論点の無い会話をまとめた項目など・件数は直す)")
    # 記録の日付は UTC の約束 (OSI-EVENTS と同じ)。JST の朝やローカルの日付で 1 日ずれて止まらないように (2026-12-03・採掘の指摘)
    today = utc_today()
    ap.add_argument("--date", default=today.isoformat(), help="読了日 (YYYY-MM-DD・UTC の実行日以前)")
    ap.add_argument("--through", help="どの通まで読んだか (UTC・2026-12-03T04:04Z)。省けば、写しの中のその会話の最後の通の時刻 (2026-12-07)")
    ap.add_argument("--dry-run", action="store_true")
    o = ap.parse_args(argv)
    if not o.no_thread and not (o.start and o.subject):
        print("STOP: 会話を読んだなら --start と --subject が要る (通だけなら --no-thread)")
        return 2
    if not o.no_thread:
        try:
            o.through = require_read_target(o.start, o.subject, o.through)
        except ValueError as exc:
            print(f"STOP: {exc}")
            return 2
    try:
        return staged_record(o)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(f"STOP: 読了の更新を完了できない: {exc}")
        return 1


def record_in_tree(o: argparse.Namespace, root: Path, env: dict[str, str]) -> int:
    """元のツリーには書かず、検証済みの更新を一時ツリーで作る。"""
    ROOT, L = root, root / "LICENSES"
    outside_read = False
    problem = reading_date_problem(o, utc_today())
    if problem:
        print(f"STOP: {problem}")
        return 2
    problem = entry_problem(o.entry, in_table=not o.log_only)
    if problem:
        print(f"STOP: {problem}")
        return 2
    from census_decision_statements import read_rows, read_threads_file_for
    # 書く file は会話の始まりの年で選ぶ (2026-11-16 に 2 つに分けた)。--no-thread は行を足さない
    rt = read_threads_file_for(o.start or "0000", L)
    rtt = rt.read_text(encoding="utf-8")
    advanced = False
    if not o.no_thread:
        # --start は census の会話の始まりの日付 (THREAD-CANDIDATES の行の日付) でなければならない (Check 498 (h) は
        #   (件名の key, 日付) の組で照らす)。最初の通の日付 (アーカイブの月の境で別の日になる) を渡すと、候補の外の
        #   会話を読んだと数えられ、件数が合わない (2f が 2026-11-15 に 10-04 と 10-06 で 1 度踏んだ・5 人で読む日の依頼)。
        #   同じ件名の候補が在って日付が違えば止まる。件名が候補に無いのは「候補の外」を読んだときで、正当なので知らせるだけ
        from census_decision_statements import title_key
        from census_decision_statements import candidate_rows
        same = [d for k, d, _t in candidate_rows(L) if k == title_key(o.subject)]
        if same and o.start not in same:
            print(f"STOP: --start {o.start} は THREAD-CANDIDATES の同じ件名の会話の日付 {', '.join(same)} のどれでもない。"
                  "census の start (会話の始まり) を渡す")
            return 2
        if not same:
            print("注意: この件名は THREAD-CANDIDATES に無い。取得済みの会話との一致を確認し、候補外の読了として記録する。件数は census で確かめる")
            outside_read = True
        # どの通まで読んだか (3 列目・2026-12-07): 読了の後に同じ会話へ届いた通を census が数え、ゲート 6c が止める
        from _lib_census_rows import read_throughs
        through = o.through
        if through and through[:10] > o.date:
            print(f"STOP: 最後に読んだ通 {through} が読了日 {o.date} より後。読了日までの通を --through で指定する")
            return 2
        row = f"{o.start}\t{o.subject}" + (f"\t{through}" if through else "")
        if (title_key(o.subject), o.start) in {(k, d) for k, d, _t in read_rows(L)}:
            old = read_throughs(L).get((title_key(o.subject), o.start))
            if not through or (old and old >= through):
                print(f"STOP: READ-THREADS に既に在る: {row}" + (f" (どの通まで: {old})" if old else ""))
                return 1
            # 読了の後に届いた通を読んだ: 行の 3 列目だけを進める (行は足さない・件数は動かない)
            lines = rtt.split("\n")
            i = next(i for i, ln in enumerate(lines) if ln.startswith(f"{o.start}\t") and title_key(ln.split("\t")[1]) == title_key(o.subject))
            lines[i] = row
            rtt = "\n".join(lines)
            print(f"どの通まで読んだかを進めた: {old or '(無し)'} → {through}")
            advanced = True  # 下の差し込みを飛ばす
        # 並べ直さずに、日付が新しい行より前の位置へ 1 行だけ差し込む (全体を並べ直すと同じ日付の行の順が動き、
        #   差分が 31 行になった・2026-11-15 の試し)
    if not o.no_thread and not advanced:
        lines = rtt.split("\n")
        at = next((i for i, ln in enumerate(lines) if ln and not ln.startswith("#") and ln[:10] > o.start), None)
        if at is None:
            at = max(i for i, ln in enumerate(lines) if ln) + 1
        rtt = "\n".join(lines[:at] + [row] + lines[at:])
    # (2) 追加した読了を含む一時ツリーでcensusを回し、--pinの候補もここだけへ書く。
    out = ROOT / "threads.json"
    rt.write_text(rtt, encoding="utf-8")
    r = subprocess.run([sys.executable, str(ROOT / ".github/scripts/census_decision_statements.py"), "threads", str(out), "--pin"],
                       cwd=ROOT, text=True, capture_output=True, env=env)
    matches = re.findall(r"^AS-OF: 候補 (\d+) 本のうち (\d+) 本を読んだ。(\d+) 本は読んでいない$", r.stdout, re.M)
    if r.returncode != 0 or len(matches) != 1:
        print(f"STOP: census が正常に完了しないか件数が一意でない (終了コード {r.returncode})\n{r.stdout[-500:]}{r.stderr[-500:]}")
        return 1
    n, read, unread = matches[0]
    if int(n) != int(read) + int(unread):
        print("STOP: census の候補・読了・未読の和が合わない")
        return 1
    # (3) AS-OF のセル
    af = L / "AS-OF.md"
    at = af.read_text(encoding="utf-8")
    cell = re.search(r"^\| \*\*未読スレッドの残り\*\* \| \*\*(\d{4}-\d{2}-\d{2}) · (.*?)\*\* \| \*\*候補 \d+ 本のうち \d+ 本を読んだ。"
                     r"\d+ 本は読んでいない\*\*（直近の 1 件: (.*?)(?:）。|。）) \*\*それより前の", at, re.M | re.S)
    # 閉じ方は「）。」と「。）」の両方を読む (2026-11-16・2f の報告: 手で追記したセルが「…無い。）」で終わり、道具が STOP した)。
    #   書くときは「）。」に揃える (下の new_cell)
    if not cell:
        print("STOP: AS-OF.md の「未読スレッドの残り」のセルの形を読めない (形が変わったなら道具を直す)")
        return 1
    old_recent = cell.group(3)
    old_n = int(re.search(r"\*\*候補 (\d+) 本", cell.group(0)).group(1))
    entry = o.entry
    if int(n) != old_n:
        # 再取得などによる候補の増減もここへ来る。--no-thread でも変わりうるので、
        # 件数差だけから、読んだことが母数を増やしたとは推定しない。
        # 候補外の会話を読み、それだけで候補が 1 本増えたときは、読んだことが母数に入った理由そのもの (2026-12-03・採掘の指摘:
        #   #6860 の Apertus の記録の形)。それ以外の増減は再取得などもありうるので、理由を推定しない
        if outside_read and int(n) == old_n + 1:
            entry += f"（候補は {old_n} → {n}・読んだ候補外の会話を母数に入れた）"
        else:
            entry += f"（候補は {old_n} → {n}・今回の census による再集計）"
    recent = old_recent if o.log_only else f"{o.date} に {entry}"
    new_cell = (f"| **未読スレッドの残り** | **{o.date} · {cell.group(2)}** | **候補 {n} 本のうち {read} 本を読んだ。"
                f"{unread} 本は読んでいない**（直近の 1 件: {recent}）。 **それより前の")
    at2 = at[:cell.start()] + new_cell + at[cell.end():]
    # (4) LOG の先頭へ前の直近を下ろす
    lg = L / "READ-THREADS-LOG.md"
    lt = lg.read_text(encoding="utf-8")
    heading = f"## {o.date} の読了（新しいものが上）"
    item = f"- {o.date} に {entry}\n\n" if o.log_only else f"- {old_recent}\n\n"
    if heading in lt:
        i = lt.index(heading) + len(heading)
        i = lt.index("\n\n", i) + 2
        lt2 = lt[:i] + item + lt[i:]
    else:
        first = re.search(r"^## \d{4}-\d{2}-\d{2} の読了", lt, re.M)
        at_ = first.start() if first else len(lt)
        lt2 = lt[:at_] + heading + "\n\n" + item + lt[at_:]
    # LOG の frontmatter の last-updated を書いた日に合わせる (2026-12-01・統合の観測: 項目を足しても日付が 11-15 のままで
    #   Check 461b の ADVISORY「申告 11-15 / 実際 12-01」が出た。読む側に「更新されていない文書」と見せない)
    lt2 = re.sub(r"(?m)^last-updated: \d{4}-\d{2}-\d{2}$", f"last-updated: {o.date}", lt2, count=1)
    print(f"READ-THREADS: {'足さない (--no-thread)' if o.no_thread else row}")
    print(f"AS-OF: 候補 {n} 本のうち {read} 本を読んだ。{unread} 本は読んでいない")
    print(f"LOG の先頭へ: {item[2:102]}…" + ("" if o.log_only else " (前の直近の 1 件を下ろす)"))
    af.write_text(at2, encoding="utf-8")
    lg.write_text(lt2, encoding="utf-8")
    # READ-THREADS と LOG の行数が予算表 (Check 424) とずれるので、行数の表も直す (2026-11-16・50 の依頼: 読了を足す PR が
    #   424 で赤になり、5 人とも sync-sizes を回し忘れうる)
    subprocess.run([sys.executable, str(ROOT / ".github/scripts/sync_size_table.py")], cwd=ROOT, capture_output=True, check=True)
    return 0


def selftest_errors() -> list[str]:
    """一時fixtureで成功・予行・子プロセス失敗・部分書込・同時編集を確かめる。"""
    import contextlib
    import io
    from unittest.mock import patch
    failures = []
    cases = ("success", "dry-run", "census-failed", "counts", "asof", "log", "sync", "write", "concurrent", "no-thread")
    for case in cases:
        with tempfile.TemporaryDirectory(prefix="record-read-test-") as temporary:
            root = Path(temporary)
            cell = "| **未読スレッドの残り** | **2026-11-29 · fixture** | **候補 1 本のうち 0 本を読んだ。1 本は読んでいない**（直近の 1 件: 前の記録）。 **それより前の記録** |\n"
            files = {"LICENSES/READ-THREADS.txt": "# old shard\n", "LICENSES/READ-THREADS-2010.txt": "# current shard\n",
                     "LICENSES/THREAD-CANDIDATES.txt": "# old candidates\n",
                     "LICENSES/THREAD-CANDIDATES-2010.txt": "# candidates\n2026-11-28\tExpected thread study\n",
                     "LICENSES/AS-OF.md": cell, "LICENSES/READ-THREADS-LOG.md": "# LOG\n\n",
                     "docs/architecture/file-size-budget.md": "original table\n"}
            for rel, content in files.items():
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
            if case in ("asof", "log"):
                (root / ("LICENSES/AS-OF.md" if case == "asof" else "LICENSES/READ-THREADS-LOG.md")).unlink()
            scripts = root / ".github/scripts"
            scripts.mkdir(parents=True)
            census = ("from pathlib import Path\nimport sys\n"
                      "read = int('2026-11-28' in Path('LICENSES/READ-THREADS-2010.txt').read_text())\n"
                      "Path('LICENSES/THREAD-CANDIDATES.txt').write_text('# refreshed candidates\\n')\n"
                      "print(f'AS-OF: 候補 1 本のうち {read} 本を読んだ。{1-read} 本は読んでいない')\n")
            if case == "census-failed":
                census += "sys.exit(2)\n"
            if case == "counts":
                census = census.replace("{1-read}", "9")
            (scripts / "census_decision_statements.py").write_text(census, encoding="utf-8")
            sync = "from pathlib import Path\nPath('docs/architecture/file-size-budget.md').write_text('updated table\\n')\n"
            if case == "sync":
                sync += "raise SystemExit(2)\n"
            (scripts / "sync_size_table.py").write_text(sync, encoding="utf-8")
            subprocess.run(["git", "init", "-q", str(root)], check=True, capture_output=True)
            subprocess.run(["git", "add", "LICENSES"], cwd=root, check=True, capture_output=True)
            before = {rel: (root / rel).read_bytes() if (root / rel).exists() else None for rel in files}
            args = ["--entry", "新しい記録", "--date", "2026-11-30", "--start", "2026-11-28", "--subject", "Expected thread study"]
            if case == "dry-run":
                args.append("--dry-run")
            if case == "no-thread":
                args += ["--no-thread", "--log-only"]
            original_write, original_record = atomic_write, record_in_tree
            def fail_once(path, data):
                if path == root / "LICENSES/READ-THREADS-2010.txt":
                    raise OSError("injected write failure")
                original_write(path, data)
            def concurrent(o, stage, env):
                result = original_record(o, stage, env)
                (root / "LICENSES/READ-THREADS-LOG.md").write_text("concurrent edit\n", encoding="utf-8")
                return result
            output = io.StringIO()
            # 2026-12-01 (ec91d6): PR 5707 の require_read_target は実アーカイブの会話を照らすので、写しの無い CI では
            #   census の messages() が STOP する (Check 489 が RED になった)。自己検査は一時 fixture で動く対照なので、
            #   会話の表だけを差し替える (実アーカイブは読まない・STOP の経路は会話が無い case で別に確かめている)。
            import census_decision_statements as _cds
            fake_conversations = lambda: {_cds.title_key("Expected thread study"): [("2026-11-28", None, ["fixture"])]}
            with patch.dict(main.__globals__, ROOT=root), contextlib.redirect_stdout(output), \
                    patch.object(_cds, "conversations", fake_conversations), \
                    patch.dict(main.__globals__, atomic_write=fail_once if case == "write" else original_write,
                               record_in_tree=concurrent if case == "concurrent" else original_record):
                code = main(args)
            after = {rel: (root / rel).read_bytes() if (root / rel).exists() else None for rel in files}
            if case in ("success", "no-thread"):
                valid = code == 0 and after["docs/architecture/file-size-budget.md"] != before["docs/architecture/file-size-budget.md"]
                valid = valid and ((b'2026-11-28' in after["LICENSES/READ-THREADS-2010.txt"]) == (case == "success"))
                valid = valid and ("0 本は読んでいない" if case == "success" else "1 本は読んでいない").encode() in after["LICENSES/AS-OF.md"]
            elif case == "dry-run":
                valid = code == 0 and before == after and "1 本を読んだ。0 本は読んでいない" in output.getvalue()
            elif case == "concurrent":
                expected = {**before, "LICENSES/READ-THREADS-LOG.md": b"concurrent edit\n"}
                valid = code != 0 and after == expected
            else:
                valid = code != 0 and before == after
            if not valid:
                failures.append(f"{case}: rc={code}, {output.getvalue()[-300:]}")
    return failures


def population_selftest() -> tuple[int, list[str]]:
    """一時 mbox と実 census/record の経路で、件数差を読了の根拠にしないことを検査する。"""
    import hashlib
    import json
    import os
    from pathlib import Path
    import shutil
    import subprocess
    import sys
    import tempfile

    repo=Path(__file__).resolve().parents[2]
    rows=[]
    for label,add_thread,log_only,more_candidates in (
     ('new archive candidate without read',False,False,True),
     ('new archive candidate log only',False,True,True),
     ('one read and another new candidate',True,False,True),
     ('one read and another candidate log only',True,True,True),
     ('unchanged candidate count',False,True,False),
    ):
     with tempfile.TemporaryDirectory(prefix='record-count-cause-') as td:
      root=Path(td);(root/'LICENSES').mkdir()
      shutil.copytree(repo/'.github/scripts',root/'.github/scripts',ignore=shutil.ignore_patterns('__pycache__'))
      (root/'docs/architecture').mkdir(parents=True)
      shutil.copyfile(repo/'docs/architecture/file-size-budget.md',root/'docs/architecture/file-size-budget.md')
      for stem in ('READ-THREADS','THREAD-CANDIDATES'):
       for suffix in ('','-2010'):
        (root/'LICENSES'/f'{stem}{suffix}.txt').write_text('# synthetic fixture\n')
      (root/'LICENSES/THREAD-CANDIDATES-2010.txt').write_text('# synthetic fixture\n2026-11-01\tFirst synthetic review\n')
      cell='| **未読スレッドの残り** | **2026-11-29 · fixture** | **候補 1 本のうち 0 本を読んだ。1 本は読んでいない**（直近の 1 件: 前の記録）。 **それより前の記録** |\n'
      (root/'LICENSES/AS-OF.md').write_text(cell)
      (root/'LICENSES/READ-THREADS-LOG.md').write_text('# LOG\n\n')
      cache=root/'cache';cache.mkdir()
      text=''
      for index,subject in enumerate(['First synthetic review']+(['Second synthetic review'] if more_candidates else [])):
       for offset in (1,2,3):
        day=index*3+offset
        text+=(f'From bruce at perens.com  Sun Nov  {day} 00:00:00 2026\n'
               'From: bruce at perens.com (Bruce Perens)\n'
               f'Date: Sun, {day:02d} Nov 2026 00:00:00 +0000\n'
               f'Subject: {subject}\n\n'+'grant patent legal review words '*30+'\n\n')
      (cache/'license-review-2026-November.txt').write_text(text)
      subprocess.run(['git','init','-q',td],check=True,capture_output=True)
      subprocess.run(['git','add','LICENSES'],cwd=root,check=True,capture_output=True)
      reads=[root/'LICENSES/READ-THREADS.txt',root/'LICENSES/READ-THREADS-2010.txt']
      before={p.name:p.read_bytes() for p in reads}
      cmd=[sys.executable,str(root/'.github/scripts/record_read.py'),'--entry','Synthetic scope control','--date','2026-11-30']
      if add_thread:cmd+=['--start','2026-11-01','--subject','First synthetic review']
      else:cmd+=['--no-thread']
      if log_only:cmd+=['--log-only']
      p=subprocess.run(cmd,cwd=root,env={**os.environ,'DOSSIER_ARCHIVE_CACHE':str(cache)},capture_output=True,text=True,timeout=30)
      files={name:(root/'LICENSES'/name).read_text() for name in ['AS-OF.md','READ-THREADS-LOG.md']}
      result={'case':label,'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'files':files,
              'read_ledger_unchanged':all(path.read_bytes()==before[path.name] for path in reads),
              'unsupported_cause':any('読んだので母数に入った' in t for t in files.values())}
      rows.append(result)
    bad=[]
    for row in rows:
     expected_n=1 if row['case']=='unchanged candidate count' else 2
     expected_read=1 if row['case'].startswith('one read') else 0
     count_line=f"AS-OF: 候補 {expected_n} 本のうち {expected_read} 本を読んだ。{expected_n-expected_read} 本は読んでいない"
     text="\n".join(row['files'].values())
     has_delta=f"候補は 1 → {expected_n}・今回の census による再集計" in text
     if (row['exit']!=0 or row['unsupported_cause'] or count_line not in row['stdout']
         or row['read_ledger_unchanged']!=(expected_read==0) or has_delta!=(expected_n!=1)):
      bad.append(row['case'])
    return len(rows),bad


def date_selftest() -> tuple[int, list[str]]:
    """一時資料で実 record/census を実行し、不正日付が記録されないことを確かめる。"""
    import hashlib
    import shutil
    repo = Path(__file__).resolve().parents[2]
    today = utc_today().isoformat()
    cases = [
        ('invalid-calendar', '2026-02-30', False, False, False, False),
        ('invalid-format', 'tomorrow', False, False, False, False),
        ('compact-format', '20261130', False, False, False, False),
        ('future-read', '9999-12-31', True, False, False, False),
        ('future-no-thread', '9999-12-31', False, False, False, False),
        ('future-log-only', '9999-12-31', False, True, False, False),
        ('invalid-dry-run', '2026-02-30', False, False, True, False),
        ('before-thread', '2026-10-31', True, False, False, False),
        ('valid-historical-read', '2026-11-30', True, False, False, True),
        ('valid-historical-log', '2026-11-30', False, True, False, True),
        ('valid-leap-day', '2000-02-29', False, False, False, True),
        ('valid-default-date', None, False, False, False, True),
        ('valid-dry-run', today, False, False, True, True),
    ]
    results = []
    # 読了日が正しくても、どの通まで読んだかが写しや読了日と合わなければ止める。
    boundaries = [
        ('partial-minute', '2026-11-02', '2026-11-02T00:00Z', True),
        ('partial-second', '2026-11-02', '2026-11-02T00:00:37Z', True),
        ('missing-second', '2026-11-02', '2026-11-02T00:00:38Z', False),
        ('after-archive', '2026-11-30', '2026-11-04T00:00Z', False),
        ('after-read', '2026-11-02', '2026-11-03T00:00Z', False),
        ('implicit-after-read', '2026-11-02', None, False),
    ]
    controls = [(*case, None) for case in cases]
    controls.extend((label, day, True, False, False, ok, stamp) for label, day, stamp, ok in boundaries)
    for label, day, add_thread, log_only, dry_run, accepted, through in controls:
        with tempfile.TemporaryDirectory(prefix='record-date-control-') as td:
            root = Path(td)
            (root / 'LICENSES').mkdir()
            shutil.copytree(repo / '.github/scripts', root / '.github/scripts',
                            ignore=shutil.ignore_patterns('__pycache__'))
            (root / 'docs/architecture').mkdir(parents=True)
            shutil.copyfile(repo / 'docs/architecture/file-size-budget.md',
                            root / 'docs/architecture/file-size-budget.md')
            for stem in ('READ-THREADS', 'THREAD-CANDIDATES'):
                for suffix in ('', '-2010'):
                    (root / 'LICENSES' / f'{stem}{suffix}.txt').write_text('# synthetic fixture\n', encoding='utf-8')
            (root / 'LICENSES/THREAD-CANDIDATES-2010.txt').write_text(
                '# synthetic fixture\n2026-11-01\tSynthetic date review\n', encoding='utf-8')
            (root / 'LICENSES/AS-OF.md').write_text(
                '| **未読スレッドの残り** | **2026-11-29 · fixture** | **候補 1 本のうち 0 本を読んだ。1 本は読んでいない**'
                '（直近の 1 件: 前の記録）。 **それより前の記録** |\n', encoding='utf-8')
            (root / 'LICENSES/READ-THREADS-LOG.md').write_text('# LOG\n\n', encoding='utf-8')
            cache = root / 'cache'
            cache.mkdir()
            text = ''
            for offset in (1, 2, 3):
                text += (f'From bruce at perens.com  Sun Nov  {offset} 00:00:00 2026\n'
                         'From: bruce at perens.com (Bruce Perens)\n'
                         f'Date: Sun, {offset:02d} Nov 2026 09:00:37 +0900\n'
                         'Subject: Synthetic date review\n\n' + 'grant patent legal review words ' * 30 + '\n\n')
            (cache / 'license-review-2026-November.txt').write_text(text, encoding='utf-8')
            subprocess.run(['git', 'init', '-q', td], check=True, capture_output=True)
            subprocess.run(['git', 'add', 'LICENSES'], cwd=root, check=True, capture_output=True)

            def hashes():
                return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                        for folder in ('LICENSES', 'docs', 'cache') for p in (root / folder).rglob('*') if p.is_file()}

            before = hashes()
            command = [sys.executable, str(root / '.github/scripts/record_read.py'), '--entry', 'Synthetic date control']
            if day is not None:
                command += ['--date', day]
            command += ['--start', '2026-11-01', '--subject', 'Synthetic date review'] if add_thread else ['--no-thread']
            if through is not None:
                command += ['--through', through]
            if log_only:
                command.append('--log-only')
            if dry_run:
                command.append('--dry-run')
            process = subprocess.run(command, cwd=root, env={**os.environ, 'DOSSIER_ARCHIVE_CACHE': str(cache)},
                                     text=True, capture_output=True, timeout=30)
            after = hashes()
            asof = (root / 'LICENSES/AS-OF.md').read_text(encoding='utf-8')
            log = (root / 'LICENSES/READ-THREADS-LOG.md').read_text(encoding='utf-8')
            wanted_read = int(add_thread and not dry_run)
            count = f'AS-OF: 候補 1 本のうち {wanted_read} 本を読んだ。{1-wanted_read} 本は読んでいない'
            if accepted:
                correct = process.returncode == 0 and count in process.stdout
                correct = correct and (before == after if dry_run else (day or today) in asof and (day or today) in log)
                if through is not None:
                    rows = (root / 'LICENSES/READ-THREADS-2010.txt').read_text(encoding='utf-8').splitlines()
                    correct = correct and f'2026-11-01\tSynthetic date review\t{through}' in rows
            else:
                correct = process.returncode == 2 and before == after and 'STOP:' in process.stdout
            results.append({'case': label, 'accepted': accepted, 'date': day, 'exit': process.returncode,
                            'stdout': process.stdout, 'stderr': process.stderr, 'asof': asof, 'log': log,
                            'before_sha256': before, 'after_sha256': after, 'all_bytes_unchanged': before == after,
                            'correct': correct})
    return len(results), [row["case"] for row in results if not row["correct"]]


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test-target"]:
        sys.exit(target_selftest())
    if sys.argv[1:] == ["--self-test"]:
        errors = selftest_errors()
        print(f"self-test: {10 - len(errors)} passed" + (f"; {errors}" if errors else ""))
        sys.exit(1 if errors else 0)
    if sys.argv[1:] == ["--self-test-population"]:
        count, bad = population_selftest()
        print(f"population self-test: {count - len(bad)}/{count} passed" + (f" {bad}" if bad else ""))
        sys.exit(1 if bad else 0)
    if sys.argv[1:] == ["--self-test-dates"]:
        count, bad = date_selftest()
        print(f"date self-test: {count - len(bad)}/{count} passed" + (f" {bad}" if bad else ""))
        sys.exit(1 if bad else 0)
    sys.exit(main(sys.argv[1:]))
