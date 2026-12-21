#!/usr/bin/env python3
"""safe_merge.py — PR を「いまの main に重ねた形」で consistency check に通してから rebase merge する。

**なぜ在るか (2026-11-15)**: 5 人が並行して PR を merge すると、それぞれの PR の CI は緑でも、2 本がほぼ同時に
merge された main は赤になりうる。同じ日に実際に起きた: rounds/ に受領文を足す 2 本がどちらも README の在庫見出しを
「444」にして緑で merge され、main の Check 465 が 444 / 445 で赤になり、その後に出た無関係な PR (#3060) の CI まで
落ちた。PR の CI は PR を出した時点の main と重ねて回るので、merge の直前の main とは重ねていない。

**何をするか**: (1) origin/main と PR の head を取得する。(2) 一時的な worktree (detached) を origin/main に作り、PR の head
を merge する (衝突したら止まる)。(3) その worktree で `check_repository_consistency.py` を回す (verify の全段ではなく、
並行の merge で壊れるのは数と参照の照合なので consistency に絞る)。(4) 緑で、PR の CI も緑で、取得してから main が
動いていなければ `gh pr merge --rebase` する (動いていたら新しい main に重ね直して最大 3 回まで回し直す)。どこかで止まったら理由を出して非 0 で終わる。worktree は必ず消す。

**しないこと**: force-push・rebase した branch の push・auto merge。main が 3 回続けて動いたら止まる。

使い方:
    python3 .github/scripts/safe_merge.py 3060            # 確かめて merge する
    python3 .github/scripts/safe_merge.py 3060 --dry-run  # 確かめるだけ
    python3 .github/scripts/safe_merge.py 3060 --reland   # 衝突したら、数の行だけなら新しい branch へ載せ直して新しい PR を出す
    python3 .github/scripts/safe_merge.py 3060 --allow-revert  # main の最近の commit を巻き戻す PR を、意図した revert として通す
    python3 .github/scripts/safe_merge.py --resolve <file> …   # 手元の rebase / cherry-pick の衝突を、--reland と同じ規則で解く
        (2026-12-01・72 の観測: 同じ日に法令の写しを 6 本置き、在庫表の行の衝突を毎回手で解いた。--reland は統合が回すときだけ解くので、
        自分の branch を載せ直す作者にも同じ解き方を渡す。解けた file は書き換えて名を出し、解けない塊が残れば file を変えずに頭を出す。
        git add はしない —— 解いた形を読んでから add する)

**終了コード**: 0 = merge した (または dry-run で止まった)、1 = 止まった、2 = 引数の誤り、**3 = --reland で新しい PR を出した**
(最後の行 `RELANDED <旧> <新>`・新しい PR は列に入っていないので、**列の末尾でなく元の PR の位置 (すぐ次) に入れる** —— 2026-11-29 に末尾と書いたが、2026-12-11 に末尾へ足した載せ直し (#8610) と、それに依存する手前の PR (#8549) が互いを待って約 1 時間止まった)。

**--reland (2026-11-15・50 の依頼)**: 同じ日に 5 本が「main 側も動かした数の行」(rounds/README の在庫・長さの行・AS-OF の
件数) だけで衝突し、そのたびに手で載せ直した。--reland は、いまの main から `<branch>-reland` を作って PR の commit を
cherry-pick し、衝突の塊は片側だけの変更、予算表の実測行数だけの違い (main 側を採り、後で実測から書き直す)、
両側が行を足しただけの塊 (表の行・READ-THREADS の行・mutation の append-log の末尾 (2026-11-23)。両方を残す) に限って解く。それ以外の塊があれば何も
しないで止まる。載せ直した形で consistency を回し、緑なら push して新しい PR を出し、元の PR を閉じる。merge はしない
(新しい PR の CI を待ってから safe_merge.py で入れる)。push 済みの branch は rebase しない規則を守るための形である。
"""
from __future__ import annotations

import argparse

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def run(cmd: list[str], cwd: Path = ROOT, check: bool = True) -> subprocess.CompletedProcess:
    # git fetch は一時的に落ちる (2026-11-15・#3198 で CI 緑の後の fetch が exit 1 → traceback で merge されなかった。
    #   手で回し直すと通った)。fetch だけ 3 回まで間隔を空けて試す。他のコマンドは 1 回 (merge を 2 度打たない)
    tries = 3 if cmd[:2] == ["git", "fetch"] else 1
    for i in range(tries):
        r = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
        if r.returncode == 0 or i == tries - 1:
            break
        time.sleep(10 * (i + 1))
    if check and r.returncode:
        raise subprocess.CalledProcessError(r.returncode, cmd, r.stdout, r.stderr)
    return r


def validation_passed(result, *, rehearsal=False):
    """成功コードだけでなく、検証の最後まで届いた印を要求する。

    >>> from types import SimpleNamespace as R
    >>> validation_passed(R(returncode=0, stdout='', stderr=''))
    False
    >>> validation_passed(R(returncode=0, stdout='Repository consistency check passed — all invariants hold.\\n', stderr=''))
    True
    >>> validation_passed(R(returncode=1, stdout='Repository consistency check passed — all invariants hold.\\n', stderr='crashed'))
    False
    >>> validation_passed(R(returncode=0, stdout='Repository consistency check passed — all invariants hold.', stderr='ERROR: failed child\\n'))
    False
    """
    output = result.stdout + "\n" + result.stderr
    marker = (r"OK: 確定の道具は確定まで届き、残る RED は人が読む一覧の中に収まった" if rehearsal else
              r"Repository consistency check passed (?:— all invariants hold\.|with \d+ warning\(s\)\.)")
    return result.returncode == 0 and not re.search(r"^ERROR[: ]", output, re.M) and bool(re.search("^" + marker + "$", result.stdout, re.M))


def same_rehearsal_failure(result, baseline):
    """空の ERROR 集合・traceback・実行失敗を『既存の赤』と同一視しない。

    >>> from types import SimpleNamespace as R
    >>> same_rehearsal_failure(R(returncode=1, stdout='', stderr='Traceback'), R(returncode=0, stdout='', stderr=''))
    False
    >>> same_rehearsal_failure(R(returncode=1, stdout='ERROR: known\\n', stderr=''), R(returncode=1, stdout='ERROR: known\\n', stderr=''))
    True
    >>> same_rehearsal_failure(R(returncode=1, stdout='ERROR: known\\n', stderr='Traceback'), R(returncode=1, stdout='ERROR: known\\n', stderr=''))
    False
    """
    errors = []
    for r in (result, baseline):
        if r.returncode != 1 or r.stderr.strip():
            return False
        lines = {ln for ln in r.stdout.splitlines() if ln.startswith("ERROR: ")}
        if not lines or "Traceback (most recent call last)" in r.stdout:
            return False
        errors.append(lines)
    return errors[0] <= errors[1]


def validation_diagnostic(result):
    """Check に届く前の失敗も診断へ残す。"""
    return f"exit={result.returncode}\n" + "\n".join((result.stdout + "\n" + result.stderr).splitlines()[-12:])[:3000]


# 確定の予行の止めの文 (2026-12-14・統合の報告): --reland はこの止めでは走らない。予行の赤は PR の中身の欠陥で、いまの main へ載せ直しても
#   同じ赤が残る —— #8861 (議題 115 の採用・445e) が載せ直されて #8862 になり、元の PR が閉じた
REHEARSAL_STOP = "確定の予行が一覧の外で止まる"


def overlay_check(pr: str, head: str, base: str) -> tuple[bool, str]:
    """一時的な worktree を base に作り head を merge して consistency を回す。worktree は必ず消す。"""
    tmp = Path(tempfile.mkdtemp(prefix=f"safe-merge-{pr}-"))
    wt = tmp / "wt"
    try:
        run(["git", "worktree", "add", "-q", "--detach", str(wt), base])
        m = run(["git", "-c", "user.name=safe-merge", "-c", "user.email=safe-merge@localhost",
                 "merge", "-q", "--no-edit", head], cwd=wt, check=False)
        if m.returncode:
            return False, (f"STOP: #{pr} はいまの main ({base[:8]}) と衝突する。新しい branch へ cherry-pick して出し直す\n"
                           f"{m.stdout}{m.stderr}")
        c = run([sys.executable, ".github/scripts/check_repository_consistency.py"], cwd=wt, check=False)
        errors = [ln[:300] for ln in c.stdout.splitlines() if ln.startswith("ERROR:")]
        deferred = ""
        if not validation_passed(c):
            stop = (f"STOP: #{pr} をいまの main ({base[:8]}) に重ねると consistency が赤 ({len(errors)} 件):\n"
                    + ("\n".join(errors) if errors else validation_diagnostic(c)))
            # 議題 133 (2026-12-20): 口が開いていれば、489 の時間切れだけを head の CI の 489 に委ねる (条件は _lib_defer489 の docstring)
            if os.environ.get("SAFE_MERGE_DEFER_489_TIMEOUT") != "1" or c.returncode != 1:
                return False, stop
            import _lib_defer489
            dd = run(["git", "diff", "-z", "--name-only", f"{base}...{head}"], check=False)
            ok_d, why_d = (_lib_defer489.try_defer(c.stdout, [f for f in dd.stdout.split("\0") if f], head, wt)
                           if not dd.returncode else (False, "委ねない: 変更 file の取得に失敗"))
            if not ok_d:
                return False, f"{stop}\n{why_d}"
            deferred = "\n" + why_d
        # ADVISORY を知らせる (2026-11-30・d7): consistency は warning だけなら rc=0 なので、PR が新しい ADVISORY を足しても緑のまま
        #   merge されていた (#4770 が e2e の spec を 901 行にして Check 52 の advisory を鳴らし、main で 72 と 7e が見つけた)。
        #   merge は止めない (止める規則は合議の対象) —— 統合が読めるよう、重ねた形の warning を OK の文に添える。main は ADVISORY 0 の運用
        warns = [ln.strip()[:240] for ln in c.stdout.splitlines() if re.match(r"\s*::warning::", ln)]
        warn_note = ""
        if warns:
            # main だけでも出る warning は省く (2026-11-30・7e の条件): 赤の「main だけでも同じ赤か」と同じ比べ方。main に 1 件鳴っている間に
            #   どの PR の OK にも同じ行が出て、毎回帰属を確かめることになるため。main の consistency は warning があるときだけ回す (ふつうは 0)
            bwt = tmp / "base-warn"
            run(["git", "worktree", "add", "-q", "--detach", str(bwt), base])
            try:
                cb = run([sys.executable, ".github/scripts/check_repository_consistency.py"], cwd=bwt, check=False)
            finally:
                run(["git", "worktree", "remove", "--force", str(bwt)], check=False)
            base_warns = {ln.strip()[:240] for ln in cb.stdout.splitlines() if re.match(r"\s*::warning::", ln)}
            added = [w for w in warns if w not in base_warns]
            kept = len(warns) - len(added)
            if added:
                warn_note = (f"\n⚠ この PR が足した ADVISORY が {len(added)} 件 (main は 0 を保つ運用・merge は止めない —— 作者へ返す):\n"
                             + "\n".join(added[:6]))
            if kept:
                warn_note += f"\n(main にも在る ADVISORY {kept} 件は省いた)"
        warn_note = deferred + warn_note
        # 確定の道具と、確定の直後に効く面を触る PR は、確定の予行も重ねた形で回す (2026-11-24・fc): 予行は週次 (mutation-probe.yml)
        #   でしか回らず、#3922 (道具が空の「## 記述子の候補」を置く) と #3932 (468z がその節を読む) は、それぞれ緑で入ったのに
        #   組み合わせで次の確定を止めていた (#4000 で直した)。予行は 30 秒ほどかかるので、触った file で絞る
        diff = run(["git", "diff", "-z", "--name-only", f"{base}...{head}"], check=False)
        if diff.returncode:
            return False, "STOP: 変更 file の取得に失敗し、確定の予行の要否を判定できない:\n" + validation_diagnostic(diff)
        changed = [f for f in diff.stdout.split("\0") if f]
        if any(REHEARSE_TRIGGER.search(f) for f in changed):
            r = run([sys.executable, ".github/scripts/rehearse_version_freeze.py"], cwd=wt, check=False)
            if not validation_passed(r, rehearsal=True):
                errs = {ln for ln in (r.stdout + r.stderr).splitlines() if ln.startswith("ERROR")}
                # main だけでも同じ赤か (2026-11-26・59 の条件・議題 36): 既に main に在る赤で、無関係な PR を止め続けない。
                #   PR が新しい赤を足していなければ止めず、帰属を main と書く
                bwt = tmp / "base"
                run(["git", "worktree", "add", "-q", "--detach", str(bwt), base])
                try:
                    rb = run([sys.executable, ".github/scripts/rehearse_version_freeze.py"], cwd=bwt, check=False)
                finally:
                    run(["git", "worktree", "remove", "--force", str(bwt)], check=False)
                base_errs = {ln for ln in (rb.stdout + rb.stderr).splitlines() if ln.startswith("ERROR")} if rb.returncode else set()
                if same_rehearsal_failure(r, rb):
                    return True, (f"OK: #{pr} ({head[:8]}) をいまの main ({base[:8]}) に重ねて consistency は緑。確定の予行は赤だが、"
                                  f"同じ赤が main だけでも出る (帰属は main・この PR は足していない):\n" + "\n".join(sorted(errs)[:4]) + warn_note)
                new = sorted(errs - base_errs)
                return False, (f"STOP: #{pr} をいまの main ({base[:8]}) に重ねると、{REHEARSAL_STOP} (次の確定を止める・"
                               f"main だけでは出ない赤 {len(new)} 件、または未完了の実行):\n" + ("\n".join(new[:4]) if new else validation_diagnostic(r)))
            return True, f"OK: #{pr} ({head[:8]}) をいまの main ({base[:8]}) に重ねて consistency は緑・確定の予行も通る" + warn_note
        return True, f"OK: #{pr} ({head[:8]}) をいまの main ({base[:8]}) に重ねて consistency は緑" + warn_note
    finally:
        run(["git", "worktree", "remove", "--force", str(wt)], check=False)
        shutil.rmtree(tmp, ignore_errors=True)


# 確定の予行を重ねて回す PR の file (確定の道具・草案の Check・CHANGELIST の雛形を読む面・mutation の版の組み立て)
REHEARSE_TRIGGER = re.compile(r"^\.github/scripts/(?:prepare_version_freeze|rehearse_version_freeze|checks_license_draft|_lib_draft_\w+"
                              r"|checks_license_stated_counts|mutation_samples_common|make_redline"
                              # 照合の面と照合の本体も (2026-11-30・d7・議題 44): #4627 は checks_license_quotation.py だけを触って外向きの面を
                              #   広げ、PR の CI も safe_merge も緑のまま入り、週次の予行で初めて 470b が一覧の外の RED になった (#4649 で直した)。
                              #   checks_license_* と _lib_* と verify_dossier_* は、確定の後の tree で何を照らすかを変えうる
                              r"|checks_license_[a-z_]+|_lib_[a-z_]+|verify_dossier_[a-z_]+)\.py$"
                              # ドシエの文も (2026-11-26・df・議題 36): 468a は「N.M の草案」と書いて引いた逐語を、確定の後はその版の本文に当てる。
                              #   #4208 が変更の一覧の句を「1.5 の草案」として引き、PR の CI では緑のまま入って、週次の予行で初めて止まった。
                              #   受領文 (rounds/) は引用の当てに掛からないので外す
                              r"|^LICENSES/(?!rounds/)[^/]+\.(?:md|txt|json|tsv)$")  # tsv は CLAUSE-MAP (468 と確定の道具が読む・0d の条件)


# diff3 の形 (`||||||| base` の節) も読む。base は両側が書き換えた元の行で、reland は merge.conflictStyle=diff3 で cherry-pick する
_HUNK = re.compile(r"^<<<<<<< [^\n]*\n(.*?)(?:^\|\|\|\|\|\|\| [^\n]*\n(.*?))?^=======\n(.*?)^>>>>>>> [^\n]*\n", re.M | re.S)


_ASOF_ROW = "| **未読スレッドの残り** |"
_RECENT = re.compile(r"（直近の 1 件: (.*?)(?:）。|。）) \*\*それより前の")  # 閉じ方の両方を読む (record_read と同じ)
MOVED_RECENT: list[str] = []  # AS-OF の行の衝突で main 側を採ったとき、PR 側の「直近の 1 件」(LOG へ移す)


# mutation の append-log の行 (dict の entry の本文・閉じ・開き・コメント)
_APPEND_LINE = re.compile(r'^(?:\s+(?:"|#|[A-Za-z_(\]\[f\'])|\}\)\s*$|_\w+_TAIL\.append\(\{\s*$)')
_TAIL_OPEN = re.compile(r"^(_\w+_TAIL\.append\(\{)\s*$", re.M)


_DATE_LINE = re.compile(r"^(last-updated|Last-Updated)\s*:\s*(\d{4}-\d{2}-\d{2})\s*$")


def date_line_only(ours: str, theirs: str) -> str | None:
    r"""両側が `last-updated: YYYY-MM-DD` の 1 行 (と空行) だけなら新しい日付の側を返す。同じ日付なら ours。それ以外は None。

    >>> date_line_only("last-updated: 2026-12-01\n", "last-updated: 2026-12-02\n")
    'last-updated: 2026-12-02\n'
    >>> date_line_only("last-updated: 2026-12-02\n", "last-updated: 2026-12-02\n\n")
    'last-updated: 2026-12-02\n'
    >>> date_line_only("last-updated: 2026-12-01\nfile: a\n", "last-updated: 2026-12-02\n") is None
    True
    >>> date_line_only("updated: 2026-12-01\n", "updated: 2026-12-02\n") is None
    True
    """
    lines = [[ln for ln in side.splitlines() if ln.strip()] for side in (ours, theirs)]
    if any(len(side) != 1 for side in lines):
        return None
    mo, mt = _DATE_LINE.match(lines[0][0]), _DATE_LINE.match(lines[1][0])
    if not (mo and mt and mo.group(1) == mt.group(1)):
        return None
    return ours if mo.group(2) >= mt.group(2) else theirs


def resolve_numbers_only(text: str, *, path: str | None = None) -> tuple[str | None, list[str]]:
    """片側だけの変更、予算表の実測行数の差、両側による独立した追加に限って衝突を解く。

    返り値: (解いた本文 か 解けなければ None, 解けなかった塊の頭)。path は repository 相対。一般の数字には条番号・法令年・
    版・上限もあるため置換しない。実測から直せる予算表の第 2 セルだけ main 側を採る。独立した追加の順は main → PR。
    """
    bad = []

    def derived_count_only(ours, theirs):
        if path != "docs/architecture/file-size-budget.md":
            return False
        rows = ours.splitlines(), theirs.splitlines()
        if not rows[0] or len(rows[0]) != len(rows[1]):
            return False
        normalized = []
        for side in rows:
            matches = [re.fullmatch(r"(\|\s*`[^`|]+`\s*\|\s*)\d+(\s*\|.*)", row) for row in side]
            if not all(matches):
                return False
            normalized.append([m.group(1) + "<measured-lines>" + m.group(2) for m in matches])
        return normalized[0] == normalized[1]

    def fix(m):
        ours, base, theirs = m.group(1), m.group(2) or "", m.group(3)  # cherry-pick では ours = main 側 (HEAD)、theirs = PR の commit
        if ours == theirs or (m.group(2) is not None and theirs == base):
            return ours
        if m.group(2) is not None and ours == base:
            return theirs
        # frontmatter の `last-updated:` の行だけの塊 (2026-12-02・統合の依頼): 写しの docs と冊の頭の日付は、別々の PR が同じ日に
        #   書き換えるので数以外の衝突として列を止めていた (#6552 の REUSE.toml.md・#6574・#6570 は両側とも同じ値で隣の空行だけが違った)。
        #   新しい日付の側を採る (同じなら main 側)。file の頭 (40 行以内) の、日付の 1 行と空行だけから成る塊に限る
        _date = date_line_only(ours, theirs) if text[:m.start()].count("\n") < 40 else None
        if _date is not None:
            return _date
        # 両側が同じ元の行を書き換えた (元の行がどちらにも残っていない) のは「行を足した」ではない (2026-11-16・1c の報告):
        #   T77 の載せ直し (#3398) で、30 が #3396 で直した submission-osd の OSD 5 の行と、PR が同じ行を古い理由のまま
        #   書き換えた行が「表の行を足しただけ」として両方残り、古い形が戻った。
        o, t = ours.splitlines(keepends=True), theirs.splitlines(keepends=True)
        _both = [ln for ln in base.splitlines(keepends=True) if ln.strip() and ln not in o and ln not in t]
        if derived_count_only(ours, theirs):
            return ours
        if m.group(2) is None:
            bad.append("元の行が無く、独立した追加か変更かを判別できない")
            return m.group(0)
        if not ours.strip() or not theirs.strip():
            if not base.strip():
                return ours + theirs
            bad.append("削除と変更が競合した: " + base.splitlines()[0][:70])
            return m.group(0)
        # mutation の append-log の末尾 (2026-11-23・6d の依頼・fc): 5 人が同じ末尾に `_MUTATIONS_TAIL.append({…})` を 1 つずつ
        #   足すので、両側の entry の本文が同じ append の中で衝突する。両方を別々の append として残す (main → PR の順)。
        #   1 つの dict に融合させると片方の key が黙って消える (Check 480 の形) ので、間で閉じて開き直す
        if not _both and all(_APPEND_LINE.match(ln) for ln in o + t if ln.strip()):
            tail = _TAIL_OPEN.findall(text[:m.start()])
            if tail and not ours.rstrip().endswith("})") and not theirs.lstrip().startswith(tail[-1]):
                return ours + "})\n" + tail[-1] + "\n" + theirs
            if ours.rstrip().endswith("})") or theirs.lstrip().startswith(("_MUTATIONS_TAIL.append({", "_E2E_TAIL.append({")):
                return ours + theirs
        # AS-OF の「未読スレッドの残り」の行 (2026-11-15・50 の依頼): 5 人の record_read が毎回この 1 行を書き換える。
        #   main 側を採り、PR 側の「直近の 1 件」は LOG の先頭へ移す (reland が書く)。件数は sync_stated_counts が
        #   READ-THREADS と THREAD-CANDIDATES から導き直す (498 (h) と同じ数え方)
        if path == "LICENSES/AS-OF.md" and len(o) == len(t) == 1 and o[0].startswith(_ASOF_ROW) and t[0].startswith(_ASOF_ROW):
            mo, mt = _RECENT.search(o[0]), _RECENT.search(t[0])
            if mt and (not mo or mo.group(1) != mt.group(1)):
                MOVED_RECENT.append(mt.group(1))
            return ours
        if all(ln.startswith("|") for ln in o + t):
            bl = base.splitlines(keepends=True)
            # 元の行 (diff3 の段) が在り、3 つの側の行数が同じ塊は、行ごとに 3-way で解く (2026-11-29・d7): 片側だけが変えた行は
            #   その側を採り、両側が同じに変えた行はそれを採り、両側が別々に変えた行は解かない。下の「main 側に無い行を足す」だけの
            #   解き方は、main が B1・B2 を、PR が B3 を変えた BOTTLENECKS の塊 (#4367) で、PR 側の古い B1・B2 と新しい B3 を
            #   main 側の行の後に足し、B1〜B3 が 2 行ずつになった (古い行が戻る・Check 420 が mutation の anchor の重複で偶然止めた)
            if bl and len(o) == len(bl) == len(t):
                out_rows = []
                for oi, bi, ti in zip(o, bl, t):
                    if oi == bi or oi == ti:
                        out_rows.append(ti)
                    elif ti == bi or derived_count_only(oi, ti):
                        out_rows.append(oi)
                    else:
                        bad.append("両側が同じ表の行を別々に書き換えた: " + bi[:70])
                        return m.group(0)
                return "".join(out_rows)
            # 行数が違う塊で、PR 側が書き換えた元の行が main 側に元のまま残るなら、どの行を置き換えるか決められないので止める
            if bl and any(ln in o and ln not in t for ln in bl if ln.strip()):
                bad.append("PR 側が書き換えた表の行が main 側に元のまま在る (行数が違い、置き換える行を決められない): "
                           + next(ln for ln in bl if ln in o and ln not in t)[:70])
                return m.group(0)
            # 同じ path / 番号の異なる行を main 側優先で落とすと、根拠や条件の修正まで消える。同じ行、元のままの PR 行、
            #   予算表の実測行数だけの差以外は止める (単に 2 行を残すと、予算表の一意性も壊れる)。
            #   先頭のセルで同じ行と見なすのは、セルが path か番号のとき (予算表・反映の表) だけ。rounds/README の在庫表のように
            #   先頭が月 (「2002-10」) の表は、別の受領文の行まで落とすので、行全体で比べる
            def key(ln):
                c = ln.split("|")[1].strip() if ln.count("|") >= 2 else ln
                return c if re.fullmatch(r"`?[\w./\-]+/[\w./\-]+`?|`?[\w.\-]+\.(?:md|txt|py|js|json|yml)`?(?: \d+\.\d+)?|\d+(?:\.\d+)?", c) else ln
            have = {key(ln) for ln in o}
            for ln in t:
                same_key = [oi for oi in o if key(oi) == key(ln)]
                if ln not in o and ln not in bl and same_key and not all(derived_count_only(oi, ln) for oi in same_key):
                    bad.append("同じ key の表の行が異なる: " + ln[:70])
                    return m.group(0)
            _rest = [ln for ln in t if ln not in o and key(ln) not in have and ln not in bl]  # 元の行は PR が足した行ではない
            if _both:
                bad.append("両側が同じ表の行を書き換えた: " + _both[0][:70])
                return m.group(0)
            return ours + "".join(_rest)
        if all(re.match(r"\d{4}-\d{2}-\d{2}\t", ln) for ln in o + t) and not _both:
            return ours + "".join(ln for ln in t if ln not in o)
        # READ-THREADS-LOG の先頭の項目 (`- …` と空行): 5 人が同じ位置に 1 項目ずつ挿す。両方を残す (main → PR の順)
        if all(ln.startswith("- ") or not ln.strip() for ln in o + t) and not _both:
            new = [ln for ln in t if ln.strip() and ln not in o and text.count(ln) < 2]  # main が既に持つ項目は足さない
            return ours + "".join(ln + ("" if ln.endswith("\n\n") else "\n") for ln in new)
        bad.append(ours.splitlines()[0][:80] if ours.strip() else theirs.splitlines()[0][:80])
        return m.group(0)

    out = _HUNK.sub(fix, text)
    return (None if bad else out), bad


def closing_lines(body: str) -> list[str]:
    r"""元の PR の本文から、GitHub が issue を閉じる語の行 (close / fix / resolve の語形 + `#N`) と `Refs #N` の行を、書かれた順に返す。
    載せ直しの PR の本文へ写す (2026-12-11・統合の指摘: #8429 → #8431 の載せ直しで `Closes #8424` が落ち、merge で issue が閉じなかった
    —— 議題 110 の I-2・I-3 の型は「閉じる PR の本文に Closes #N」で issue を閉じるので、載せ直しで落ちると issue が開いたまま残る)。

    >>> closing_lines("本文。\n\nCloses #8424\nfixes #12 and more\n  Refs #7\nsee #9\n🤖 Generated")
    ['Closes #8424', 'fixes #12 and more', 'Refs #7']
    >>> closing_lines("Resolved #3, closed #4") == ['Resolved #3, closed #4']
    True
    >>> closing_lines(None)
    []
    """
    return [ln.strip() for ln in (body or "").splitlines()
            if re.match(r"\s*(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?|refs?)\s+#\d+", ln, re.I)]


def reland_drift(orig: str, new: str) -> list[str]:
    r"""元の PR の差 (orig) と載せ直した差 (new) の `git diff -U0` を file ごとに比べ、数字以外で食い違う file を返す。
    足した行と消した行を数字を均して数え、同じ形の足しと消しは打ち消す (数の行の同期は +1 −1 の数字だけの差で消える)。

    2026-12-21 (統合): #9308 (CLAUDE.md の段の 1 行の置き換え・+1 −1) が --reland で #10037 になったとき、衝突の解き方が置き換えを
    足し (+2 −0) に変え、§7 の段が 2 重のまま緑で merge された (Check 495 の byte の ADVISORY で気づいた)。consistency は段の重複を
    見ないので、載せ直しの前後で差そのものを比べる。良い例は #10094 → #10100 (予算表の行数の同期だけ)。
    逆側: 数字だけの差は見ない —— 条番号・errata の番号・取り置きの番号の取り違え (§5.5 → §5.6・E107 → E108) が載せ直しで
    落ちても、ここでは捕まらない (名で絞らないのは、AS-OF・在庫・長さの行の正しい載せ直しを止めないため・統合と合意)。

    >>> o = "diff --git a/A.md b/A.md\n+++ b/A.md\n@@ -1 +1 @@\n-old line\n+new line\n"
    >>> reland_drift(o, o)
    []
    >>> reland_drift(o, "diff --git a/A.md b/A.md\n+++ b/A.md\n@@ -1 +1,2 @@\n+old line\n+new line\n")
    ['A.md']
    >>> sync = "diff --git a/b.md b/b.md\n+++ b/b.md\n@@ -9 +9 @@\n-| `x.py` | 588 | 650 |\n+| `x.py` | 591 | 650 |\n"
    >>> reland_drift(o + sync, o.replace("@@ -1 +1 @@", "@@ -3 +3 @@") + sync.replace("591", "593"))
    []
    >>> reland_drift(o, o + sync.replace("588", "586"))
    []
    >>> reland_drift(o, "")
    ['A.md']
    """
    from collections import Counter

    def nets(diff):
        out, f = {}, None
        for line in diff.splitlines():
            if line.startswith("+++ "):
                f = line[6:] if line.startswith("+++ b/") else line[4:]
                out.setdefault(f, Counter())
            elif line.startswith("--- ") or line.startswith("diff --git") or f is None:
                continue
            elif line[:1] in "+-":
                out[f][(line[0], re.sub(r"\d+", "#", line[1:]))] += 1
        for c in out.values():  # 数字だけの差の +1 −1 を打ち消す
            for (sign, body) in list(c):
                if sign == "+" and c[("-", body)]:
                    k = min(c[("+", body)], c[("-", body)])
                    c[("+", body)] -= k
                    c[("-", body)] -= k
        return {f: +c for f, c in out.items()}
    a, b = nets(orig), nets(new)
    return sorted(f for f in set(a) | set(b) if a.get(f, Counter()) != b.get(f, Counter()))


def reland(pr: str, info: dict) -> int:
    """衝突した PR を、いまの main から新しい branch へ cherry-pick し、数の行だけの衝突を解いて新しい PR を出す。

    50 の依頼 (2026-11-15): 同じ日に 5 本が「main 側も動かした数の行」(rounds/README の在庫・長さの行・AS-OF の件数) だけで
    衝突し、そのたびに作者か 50 が手で載せ直した。push 済みの branch は rebase しない規則なので、新しい branch と新しい PR を
    作り、元の PR は閉じる (merge はしない —— 新しい PR の CI を待って safe_merge で入れる)。数以外の衝突があれば何もしないで止まる。
    """
    run(["git", "fetch", "-q", "origin", "main", info["headRefName"]])
    commits = run(["git", "rev-list", "--reverse", f"origin/main..{info['headRefOid']}"]).stdout.split()
    new = f"{info['headRefName']}-reland"
    # 統合役 (50) と作者が同時に回すと、2 人目は既在の branch で `worktree add -b` が落ちて traceback になった
    #   (2026-11-15・#3138)。先に local / remote の branch と、それを head にする open PR を見て、在れば止まる
    open_pr = json.loads(run(["gh", "pr", "list", "--head", new, "--state", "open", "--json", "number"]).stdout or "[]")
    local = run(["git", "rev-parse", "--verify", "--quiet", f"refs/heads/{new}"], check=False).returncode == 0
    remote = bool(run(["git", "ls-remote", "--heads", "origin", new], check=False).stdout.strip())
    if open_pr or local or remote:
        where = f"#{open_pr[0]['number']}" if open_pr else ("remote の branch" if remote else "local の branch")
        print(f"STOP: 既に載せ直し中: {new} ({where})。そちらの CI を待って safe_merge する")
        return 0
    tmp = Path(tempfile.mkdtemp(prefix=f"reland-{pr}-"))
    wt = tmp / "wt"
    ok = False
    try:
        run(["git", "worktree", "add", "-q", "-b", new, str(wt), "origin/main"])
        for c in commits:
            r = run(["git", "-c", "merge.conflictStyle=diff3", "cherry-pick", c], cwd=wt, check=False)
            if r.returncode == 0:
                continue
            files = [f for f in run(["git", "diff", "-z", "--name-only", "--diff-filter=U"], cwd=wt).stdout.split("\0") if f]
            for f in files:
                solved, bad = resolve_numbers_only((wt / f).read_text(encoding="utf-8"), path=f)
                if solved is None:
                    print(f"STOP: {f} に数以外の衝突がある ({bad})。手で載せ直す")
                    run(["git", "cherry-pick", "--abort"], cwd=wt, check=False)
                    return 1
                (wt / f).write_text(solved, encoding="utf-8")
                run(["git", "add", f], cwd=wt)
            while MOVED_RECENT:  # AS-OF の行で main 側を採ったので、PR 側の直近の 1 件を LOG の先頭の項目にする
                log = wt / "LICENSES" / "READ-THREADS-LOG.md"
                lt = log.read_text(encoding="utf-8")
                h = re.search(r"^## \d{4}-\d{2}-\d{2} の読了[^\n]*\n\n", lt, re.M)
                item = f"- {MOVED_RECENT.pop(0)}\n\n"
                if h and item not in lt:
                    log.write_text(lt[:h.end()] + item + lt[h.end():], encoding="utf-8")
                    run(["git", "add", str(log)], cwd=wt)
            run([sys.executable, ".github/scripts/sync_stated_counts.py", "--apply"], cwd=wt)
            run([sys.executable, ".github/scripts/sync_size_table.py"], cwd=wt)  # 予算表の実測の行数
            run(["git", "add", "-u"], cwd=wt)
            if run(["git", "diff", "--cached", "--quiet"], cwd=wt, check=False).returncode == 0:
                # 件数だけの commit は、main 側を採って sync で導き直すと変更が残らない。--continue は "nothing to commit" で
                #   落ちる (2026-11-15・50 が #3244 で再現)。sync が同じ数を導くので、その commit は落としてよい
                run(["git", "cherry-pick", "--skip"], cwd=wt)
                continue
            run(["git", "-c", "core.editor=true", "cherry-pick", "--continue"], cwd=wt)
        run([sys.executable, ".github/scripts/sync_stated_counts.py", "--apply"], cwd=wt)
        # 予算表の行数も最後に揃える (2026-11-19 #3683: 衝突の無い載せ直しでは上のループの sync_size_table が走らず、PR と main の両方が
        #   UNIQUE-READING に行を足すと Check 424 の表の行数だけがずれて STOP した)。どちらの sync が書き換えたかは diff で見る
        run([sys.executable, ".github/scripts/sync_size_table.py"], cwd=wt)
        run(["git", "add", "-u"], cwd=wt)
        if run(["git", "diff", "--cached", "--quiet"], cwd=wt, check=False).returncode != 0:
            run(["git", "commit", "-q", "-m", "chore: 載せ直しの後に、実測から導ける数と予算表の行数を sync_stated_counts.py --apply と "
                 "sync_size_table.py で書き直す"], cwd=wt)
        c = run([sys.executable, ".github/scripts/check_repository_consistency.py"], cwd=wt, check=False)
        errors = [ln[:200] for ln in c.stdout.splitlines() if ln.startswith("ERROR:")]
        if not validation_passed(c):
            print("STOP: 載せ直した形で consistency が赤または未完了。手で直す:\n" +
                  ("\n".join(errors) if errors else validation_diagnostic(c)))
            return 1
        drift = reland_drift(run(["git", "diff", "-U0", f"origin/main...{info['headRefOid']}"]).stdout,
                             run(["git", "diff", "-U0", "origin/main", "HEAD"], cwd=wt).stdout)
        if drift:  # 置き換えが足しに化けた・行が落ちた (2026-12-21・#10037) —— 数字だけの差は打ち消すので、同期の行では止まらない
            print(f"STOP: 載せ直した差が元の PR と数字以外で違う file: {drift}。`git diff -U0` を比べて手で載せ直す")
            return 1
        run(["git", "push", "-q", "-u", "origin", new], cwd=wt)
        meta = json.loads(run(["gh", "pr", "view", pr, "--json", "title,body"]).stdout)
        title = meta["title"]
        # 元の本文の Closes / Fixes / Resolves / Refs の行を写す (closing_lines の注) —— 落とすと merge で issue が閉じない
        carried = closing_lines(meta.get("body"))
        url = run(["gh", "pr", "create", "-B", "main", "-H", new, "-t", title, "-b",
                   f"#{pr} をいまの main へ載せ直したもの (safe_merge.py --reland)。数の行だけの衝突は main 側を採り、"
                   "sync_stated_counts.py --apply で実測から書き直した。行を足しただけの衝突は両方を残した。"
                   + ("\n\n" + "\n".join(carried) if carried else "")]).stdout.strip()
        run(["gh", "pr", "close", pr, "-c", f"いまの main と数の行で衝突したので {url} に載せ直しました (safe_merge.py --reland)。"])
        print(f"RELANDED: #{pr} → {url} (CI を待ってから safe_merge.py で merge する)")
        # 新しい PR は列に入っていない (2026-11-29・d7): 0 で終わると、PR を並べて順に回す列は次の PR へ進み、新しい PR が
        #   列から落ちた (#4348 → #4360 を統合が入れ忘れた)。終了コードを 3 にし、最後の行を決まった形にする —— 列は rc=3 を見たら
        #   新しい番号を元の PR の位置 (すぐ次) に入れる —— 末尾に足すと、依存先の載せ直しを待つ手前の PR と互いに待つ (2026-12-11・
        #   #8549 と #8610・統合の列の道具 merge_queue9 も同じ向きに直した) (`&&` や set -e で回す列は、黙って先へ進まずにここで止まる)
        print(f"RELANDED {pr} {url.rstrip('/').rsplit('/', 1)[-1]}")
        ok = True
        return 3
    finally:
        run(["git", "worktree", "remove", "--force", str(wt)], check=False)
        shutil.rmtree(tmp, ignore_errors=True)
        if not ok:  # 途中で止まったら作りかけの branch を消す (worktree を外してからでないと消せない)
            run(["git", "branch", "-D", new], check=False)


def _diff_lines(rng: list[str], files: list[str] | None = None) -> dict[str, tuple[set[str], set[str]]]:
    """git diff の範囲を file ごとの (足した行, 消した行) に。短い行 (10 字未満・括弧だけ等) は重なりの数に入れない。"""
    out: dict[str, tuple[set[str], set[str]]] = {}
    cur = None
    for ln in run(["git", "-c", "core.quotepath=off", "diff", "--no-color", "-U0", *rng, "--", *(files or [])]).stdout.splitlines():
        if ln.startswith("+++ "):
            cur = ln[6:] if ln.startswith("+++ b/") else None
            if cur:
                out.setdefault(cur, (set(), set()))
        elif cur and ln[:1] in "+-" and not ln.startswith(("+++", "---")) and len(ln[1:].strip()) >= 10:
            out[cur][0 if ln[0] == "+" else 1].add(ln[1:].strip())
    return out


def _sentences(rev: str, path: str) -> set[str]:
    """rev の path の文を、空白を均して文の区切り (. ; : ! ? 。) で割った集合 (無ければ空)。"""
    r = run(["git", "show", f"{rev}:{path}"], check=False)
    if r.returncode != 0:
        return set()
    flat = " ".join(r.stdout.split())
    return {s for s in re.split(r"(?<=[.;:!?。])\s+", flat) if len(s) >= 10}


def _sentence_revert(path: str, sha: str, head: str) -> bool:
    """行の比べで巻き戻しに見えたものを、文の単位で確かめる (2026-12-06・統合の依頼): 折り返しの段落 (草案の .txt) は、
    後の PR が同じ段の別の文を書き換えて段を折り返し直すと、行がたまたま古い折り返しと一致する (#8120 が 67faf43d を
    「巻き戻す」と止まった偽の当たり —— 67faf43d の足した言葉は #8120 にそのまま在った)。commit が足した文の半分以上が head に無く、
    消した文の半分以上が head に戻っているときだけ巻き戻しと読む。"""
    before, after, now = _sentences(f"{sha}^", path), _sentences(sha, path), _sentences(head, path)
    added, removed = after - before, before - after
    if not added or not removed:
        return True  # 文の単位で差が出ない (表の行の入れ替えなど) なら、行の比べの判定のまま
    return len(added - now) / len(added) >= 0.5 and len(removed & now) / len(removed) >= 0.5


def revert_check(head: str, base: str, days: int = 4) -> list[str]:
    """PR が main の最近の commit を巻き戻していないか (2026-11-23・6d の依頼・fc)。

    d7 の #3905 (9171a4b2) は、古い file の写しを commit して、同じ日に main へ入った #3902 / #3903 ほか 5 本の行を消し、古い形を
    戻した。consistency は「古いが整合した状態」なので緑のまま通り、safe_merge も気づかなかった。PR の commit の親には消された
    行が在ったので、merge-base より後の commit だけを見ても捕まらない。そこで、PR の diff (merge-base..head) が消す行と、main の
    最近 days 日の commit が足した行を file ごとに比べ、ある commit の足した行 (3 行以上) の
    半分以上を消し (PR が別の場所へ足し直した行は移したので除く)、かつその commit が消した行 (3 行以上) の半分以上を足し戻して
    いる (古い形の復元) なら、その commit を巻き戻していると読む。
    返り値は見つけた巻き戻しの文の list (空なら無い)。意図した revert は main() の --allow-revert で通す。
    """
    mb = run(["git", "merge-base", base, head]).stdout.strip()
    pr_diff = _diff_lines([mb, head])
    if not pr_diff:
        return []
    # 移した行 (同じ PR が別の file か同じ file の別の場所に足し直した行) は消したと数えない —— 在庫表の分冊・確定の付録への写し
    moved = set().union(*(a for a, _r in pr_diff.values()))
    since = f"{days} days ago"
    found = []
    for c in run(["git", "log", "--format=%H%x09%ct%x09%s", f"--since={since}", base, "--", *pr_diff]).stdout.splitlines():
        sha, _ct, subj = c.split("\t", 2)
        # 件名は commit の同一性を示さない。同じ件名の別 commit が修正を取り消しても、
        # その一致だけで検査から外さない。共通の履歴は merge-base、PR の変更は差分で区別する。
        # 「消して、しかも古い行を戻す」だけを数える (2026-11-23 に main の 150 commit で測った): 「24 時間以内の commit の行を消す」も
        #   条件にすると、同じ日の書き直し (試作の節番号の付け直し・T の追い書き) で 13 件当たった。この形では今日の #3905 の 1 件だけ
        for f, (ca, cr) in _diff_lines([f"{sha}^", sha], list(pr_diff)).items():
            if f not in pr_diff or len(ca) < 3:
                continue
            pa, pr_rm = pr_diff[f]
            lost = (ca & pr_rm) - moved
            gone = len(lost) / len(ca)
            restored = len(cr) >= 3 and len(cr & pa) / len(cr) >= 0.5
            if gone >= 0.5 and restored and _sentence_revert(f, sha, head):
                found.append(f"{sha[:8]} ({subj[:50]}) の {f}: 足した {len(ca)} 行のうち {len(lost)} 行を消し、"
                             f"消した {len(cr)} 行のうち {len(cr & pa)} 行を戻す")
    return found


def revert_selftest_errors() -> list[str]:
    """実 Git の一時履歴で、件名を変えても同じ巻戻しを見つけることを確認する。"""
    import datetime
    import os
    from unittest.mock import patch

    errors = []
    original_run = run
    cases = (("same-subject-revert", "docs: correct evidence", "revert", True),
             ("different-subject-revert", "docs: restore prior wording", "revert", True),
             ("same-subject-forward", "docs: correct evidence", "forward", False),
             ("same-subject-no-change", "docs: correct evidence", "unchanged", False),
             ("same-subject-move", "docs: correct evidence", "move", False),
             ("same-subject-unrelated", "docs: correct evidence", "unrelated", False),
             ("below-half-revert", "docs: correct evidence", "one-line", False),
             ("rewrap-keeps-meaning", "docs: correct evidence", "rewrap", False))
    for label, title, action, expected in cases:
        with tempfile.TemporaryDirectory(prefix="revert-identity-") as directory:
            root = Path(directory)

            def git(*args, age=0):
                date = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=age)).isoformat()
                env = dict(os.environ, GIT_AUTHOR_DATE=date, GIT_COMMITTER_DATE=date)
                return subprocess.run(["git", "-c", "user.name=Revert fixture", "-c", "user.email=fixture@example.invalid",
                                       "-c", "commit.gpgsign=false", *args], cwd=root, env=env,
                                      text=True, capture_output=True, check=True).stdout.strip()

            before = [f"Clause {i}: prior evidence wording.\n" for i in range(3)]
            after = [f"Clause {i}: corrected evidence wording.\n" for i in range(3)]
            if action == "rewrap":  # 1 つの文の段: commit が語を足して折り返し直し、PR が意味を保ったまま古い折り返しの行へ戻る
                before = ["alpha bravo charlie\n", "delta echo foxtrot\n", "golf hotel india\n", "juliet kilo lima.\n"]
                after = ["alpha NEWWORD bravo\n", "charlie delta echo\n", "foxtrot golf hotel\n", "india juliet kilo\n", "lima.\n"]
            source = root / "evidence.txt"
            git("init", "-q")
            source.write_text("".join(before), encoding="utf-8")
            git("add", "evidence.txt")
            git("commit", "-qm", "baseline", age=30)
            source.write_text("".join(after), encoding="utf-8")
            git("add", "evidence.txt")
            git("commit", "-qm", "docs: correct evidence")
            base = git("rev-parse", "HEAD")
            if action == "revert":
                source.write_text("".join(before), encoding="utf-8")
            elif action == "forward":
                source.write_text("".join(after).replace("corrected", "further verified"), encoding="utf-8")
            elif action == "rewrap":
                source.write_text("alpha NEWWORD\nbravo charlie\n" + "".join(before[1:]), encoding="utf-8")
            elif action == "one-line":
                source.write_text(before[0] + "".join(after[1:]), encoding="utf-8")
            elif action == "move":
                source.rename(root / "moved.txt")
            elif action == "unrelated":
                (root / "unrelated.txt").write_text("An independent addition.\n", encoding="utf-8")
            for name in ("evidence.txt", "moved.txt", "unrelated.txt"):
                if (root / name).exists() or name == "evidence.txt":
                    git("add", "--", name)
            git("commit", "--allow-empty", "-qm", title)
            head = git("rev-parse", "HEAD")

            def local_run(cmd, cwd=root, check=True):
                return original_run(cmd, cwd=cwd, check=check)

            with patch.dict(revert_check.__globals__, {"run": local_run}):
                actual = bool(revert_check(head, base))
            if actual != expected:
                errors.append(f"revert identity {label}: expected {expected}, got {actual}")
    return errors


def command_mode_errors():
    """Exercise actual main with isolated GitHub/Git calls and temporary conflict files."""
    import contextlib
    import io
    from unittest.mock import patch
    import _lib_git_guard
    # args, overlay result, pipeline present, rc, effects, local file changed, no operations
    cases = (
        (["123", "--dryrun"], True, True, 2, [], False, True),
        (["123", "--dry-r"], True, True, 2, [], False, True),
        (["123", "--relandd"], True, True, 2, [], False, True),
        (["123", "--allow-revertx"], True, True, 2, [], False, True),
        (["123", "--dry-run", "--reland"], False, True, 2, [], False, True),
        (["123", "--dry-run", "--reland"], True, False, 2, [], False, True),
        (["--resolve", "FILE", "--dry-run"], True, True, 2, [], False, True),
        (["--resolve", "FILE", "--reland"], True, True, 2, [], False, True),
        (["--resolve", "FILE", "--allow-revert"], True, True, 2, [], False, True),
        (["0"], True, True, 2, [], False, True),
        (["123", "456"], True, True, 2, [], False, True),
        ([], True, True, 2, [], False, True),
        (["--resolve"], True, True, 2, [], False, True),
        (["--help"], True, True, 0, [], False, True),
        (["123", "--dry-run"], True, True, 0, [], False, False),
        (["123", "--dry-run", "--allow-revert"], True, True, 0, [], False, False),
        (["123"], True, True, 0, ["merge"], False, False),
        (["123", "--reland"], False, True, 3, ["reland"], False, False),
        (["123", "--reland"], True, False, 3, ["reland"], False, False),
        (["123", "--reland"], "rehearsal", True, 1, [], False, False),  # 確定の予行の赤では載せ直さない (2026-12-14・#8861)
        (["--resolve", "FILE"], True, True, 0, [], True, False),
    )
    bad = []
    # 予算表の数だけの衝突は予算表の path でしか解かない (2026-12-03 の束 3)。一時 file でも解ける「両側の独立した追加」を使う
    original = "<<<<<<< HEAD\n| `x.py` | 10 | 900 |\n||||||| base\n=======\n| `y.py` | 11 | 900 |\n>>>>>>> branch\n"
    for args, overlay_ok, ci_present, expected_rc, expected_effects, changed, no_ops in cases:
        calls, effects = [], []
        head, base = "a" * 40, "b" * 40
        info = {"state": "OPEN", "headRefName": "fixture", "headRefOid": head,
                "statusCheckRollup": [{"name": "validate-level-constraints", "conclusion": "SUCCESS"}] if ci_present else []}

        def fake_run(cmd, **kwargs):
            calls.append(cmd)
            output, code = "", 0
            if cmd[:3] == ["gh", "pr", "view"]:
                output = json.dumps({"state": "MERGED"} if cmd[-1] == "state" else info)
            elif cmd[:3] == ["gh", "pr", "merge"]:
                effects.append("merge")
            elif cmd[:2] == ["git", "ls-remote"]:
                output = head + "\trefs/heads/fixture\n"
            elif cmd[:2] == ["git", "rev-parse"]:
                output = base + "\n"
            elif cmd[:2] == ["git", "merge-tree"]:
                code, output = 1, "tree\nfixture.md\n"
            return subprocess.CompletedProcess(cmd, code, output, "")

        def fake_overlay(*unused, overlay_ok=overlay_ok):
            calls.append(["overlay"])
            if overlay_ok == "rehearsal":
                return False, f"STOP: #123 をいまの main に重ねると、{REHEARSAL_STOP} (fixture)"
            return overlay_ok, "fixture overlay"

        def fake_reland(*unused):
            effects.append("reland")
            return 3

        with tempfile.TemporaryDirectory(prefix="acd-merge-mode-") as directory:
            path = Path(directory) / "conflict.md"
            path.write_text(original, encoding="utf-8")
            actual_args = [str(path) if arg == "FILE" else arg for arg in args]
            with patch.dict(globals(), run=fake_run, overlay_check=fake_overlay,
                            reland=fake_reland, revert_check=lambda *unused: []), \
                    patch.object(_lib_git_guard, "require_unambiguous_origin", side_effect=lambda: calls.append(["guard"])), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                try:
                    rc = main(actual_args)
                except SystemExit as exc:
                    rc = exc.code
            file_changed = path.read_text(encoding="utf-8") != original
            if (rc, effects, file_changed) != (expected_rc, expected_effects, changed) or (no_ops and calls):
                bad.append(f"{args}: rc={rc}, effects={effects}, file_changed={file_changed}, calls={len(calls)}")
    return bad


def parse_options(argv: list[str]):
    """Resolve the requested mode before any repository access or write."""
    import argparse
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0], allow_abbrev=False)
    parser.add_argument("targets", nargs="*", metavar="PR-or-file")
    parser.add_argument("--resolve", action="store_true", help="resolve local conflict files only")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--dry-run", action="store_true", help="check without merging or publishing")
    modes.add_argument("--reland", action="store_true", help="publish a replacement PR if necessary")
    parser.add_argument("--allow-revert", action="store_true", help="permit an intentional revert")
    options = parser.parse_args(argv)
    if options.resolve:
        if options.dry_run or options.reland or options.allow_revert:
            parser.error("--resolve cannot be combined with PR options")
        if not options.targets:
            parser.error("--resolve requires one or more conflict files")
    elif len(options.targets) != 1 or not re.fullmatch(r"[1-9][0-9]*", options.targets[0]):
        parser.error("exactly one positive PR number is required")
    return options


def main(argv: list[str]) -> int:
    options = parse_options(argv)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_git_guard import require_unambiguous_origin
    require_unambiguous_origin()  # origin/main が古い作業 branch に解決されないこと (2026-11-23)
    if options.resolve:
        files = options.targets
        rc = 0
        for fn in files:
            p = Path(fn)
            text = p.read_text(encoding="utf-8")
            if not _HUNK.search(text):
                print(f"skip: {fn} に衝突の塊が無い")
                continue
            try:
                relative = p.resolve().relative_to(ROOT).as_posix()
            except ValueError:
                relative = None
            fixed, bad = resolve_numbers_only(text, path=relative)
            if fixed is None:
                rc = 1
                print(f"STOP: {fn} は解けない塊を持つ (file は変えていない): " + " / ".join(b[:80] for b in bad[:3]))
                continue
            p.write_text(fixed, encoding="utf-8")
            print(f"解いた: {fn} (片側の変更を保持・予算表の実測行数は main 側・独立した追加は両方を保持) —— 読んでから git add する")
        if MOVED_RECENT:
            print("注意: AS-OF の「直近の 1 件」で main 側を採った。自分の側の 1 件は LOG へ移す: " + " / ".join(MOVED_RECENT))
        return rc
    pr, dry = options.targets[0], options.dry_run
    info = json.loads(run(["gh", "pr", "view", pr, "--json", "state,headRefName,headRefOid,statusCheckRollup"]).stdout)
    if info["state"] != "OPEN":
        print(f"STOP: #{pr} は {info['state']}")
        return 1
    bad_ci = [f'{c.get("name")}={c.get("conclusion") or c.get("status") or c.get("state")}' for c in info["statusCheckRollup"]
              if (c.get("conclusion") or c.get("state")) not in ("SUCCESS", "SKIPPED", "NEUTRAL")]
    bad_ci += [f'validate-level-constraints={c.get("conclusion") or c.get("state")}' for c in info["statusCheckRollup"]
               if c.get("name") == "validate-level-constraints" and (c.get("conclusion") or c.get("state")) != "SUCCESS"]
    # Architecture のパイプライン (validate-level-constraints) が起動しないことがある (trigger の取りこぼし・2026-11-15 に
    #   4 回)。CodeQL 系だけが緑だと「CI 緑」に見えるので、検査の本体が checks に無ければ止まる (50 の提案)
    if not any(c.get("name") == "validate-level-constraints" for c in info["statusCheckRollup"]):
        # 起動しない理由の多くは衝突 (2026-11-15・50 の診断): base と衝突する PR には GitHub が merge の参照を作れず、
        #   pull_request の workflow を起動しない。push の時点で main が先に動き、数の行で衝突していた (#3230・#3231 ほか・
        #   空の commit が効かなかったのもこれ)。merge-tree で衝突を見て、衝突なら --reland へ回す
        run(["git", "fetch", "-q", "origin", "main", info["headRefName"]])
        mt = run(["git", "merge-tree", "--write-tree", "--name-only", "origin/main", info["headRefOid"]], check=False)
        if mt.returncode == 1:
            files = [ln for ln in mt.stdout.splitlines()[1:] if ln and not ln.startswith(("Auto-merging", "CONFLICT"))]
            print(f"#{pr} は Architecture pipeline が起動していない —— いまの main と衝突している ({', '.join(files[:4])})。"
                  "GitHub は衝突する PR の workflow を起動しない")
            if options.reland:
                return reland(pr, info)
            print("STOP: --reland を付けて回すと、新しい branch へ載せ直す")
            return 1
        print(f"STOP: #{pr} で Architecture pipeline が起動していない (validate-level-constraints が checks に無い・main とは衝突しない)。"
              "空の commit を push するか、新しい branch へ載せ直す")
        return 1
    run(["git", "fetch", "-q", "origin", info["headRefName"]])
    head = info["headRefOid"]
    # PR の head が origin の branch の先頭に追いついているか (2026-11-20 #3735: 9b が 2 つ目の commit を push した後、GitHub の PR の
    #   head が数分古いまま残り、その間に merge が走って 2 つ目の commit が main に入らなかった)。確かめるのは古い head の CI と
    #   consistency なので、追いつくまで merge しない。merge にも --match-head-commit で同じ SHA を渡し、間に push されても止まる
    remote = run(["git", "ls-remote", "origin", f"refs/heads/{info['headRefName']}"]).stdout.split()
    if remote and remote[0] != head:
        print(f"STOP: #{pr} の PR の head ({head[:8]}) が origin の {info['headRefName']} の先頭 ({remote[0][:8]}) に追いついていない —— "
              "push の直後は GitHub の更新を待ってから回す (古い head の CI で merge しない)")
        return 1
    # main は 5 人の merge で数分ごとに動く。確かめている間に動いたら、新しい main に重ね直して回し直す (最大 3 回)
    for attempt in range(1, 4):
        run(["git", "fetch", "-q", "origin", "main"])
        base = run(["git", "rev-parse", "origin/main"]).stdout.strip()
        ok, msg = overlay_check(pr, head, base)
        print(msg)
        if not ok and options.reland and REHEARSAL_STOP in msg:
            print(f"STOP: 確定の予行の赤は載せ直しても残るので --reland を走らせない (#{pr} は開いたまま・PR の branch で直す)")
            return 1
        if not ok and options.reland:
            # 数の行だけの衝突なら、新しい branch へ載せ直して新しい PR を出す (merge はしない・50 の依頼)。
            #   衝突しなくても、重ねた形が数の行で赤のこともある (AS-OF の件数が main 側のまま 498 (h) で赤・#3222・2f の依頼)。
            #   reland は載せ直した後に sync_stated_counts --apply を回し、consistency が赤のままなら止まるので、どちらも渡す
            return reland(pr, info)
        if not ok:
            return 1
        if bad_ci:
            print(f"STOP: #{pr} の CI が緑でない (未完了なら終わってから回す): {bad_ci}")
            return 1
        run(["git", "fetch", "-q", "origin", "main"])
        if run(["git", "rev-parse", "origin/main"]).stdout.strip() == base:
            break
        print(f"main が確かめている間に動いた ({attempt} 回目)。重ね直す")
    else:
        print("STOP: main が 3 回続けて動いた。少し待ってから回す")
        return 1
    reverted = revert_check(head, base)
    if reverted and not options.allow_revert:
        print(f"STOP: #{pr} は main の最近の commit を巻き戻している (古い file の写しを commit した形・2026-11-23 の #3905):\n  "
              + "\n  ".join(reverted[:6]) + "\n意図した revert なら --allow-revert を付けて回す。そうでなければ、その file を "
              "いまの main から取り直して自分の変更だけを当て直す")
        return 1
    if dry:
        print("dry-run: merge はしない")
        return 0
    if "DEFERRED-489:" in msg:
        # 議題 133 の (b)(i): 委ねたことは merge の commit ではなく PR へのコメントに残す (SHA・run id・道具・手元の秒)
        note = "\n".join(ln for ln in msg.splitlines() if ln.startswith(("DEFERRED-489:", "main の最近の 489")) or "を単独で" in ln)
        run(["gh", "pr", "comment", pr, "--body", f"safe_merge (議題 133): head {head} を、いまの main ({base[:8]}) に重ねて確かめた。\n{note}"],
            check=False)
    r = run(["gh", "pr", "merge", pr, "--rebase", "--match-head-commit", head], check=False)
    state = json.loads(run(["gh", "pr", "view", pr, "--json", "state"]).stdout)["state"]
    if state != "MERGED" and "already in progress" in (r.stdout + r.stderr):
        # 別の人が同じ PR を同時に merge している (2026-11-15・#3139 で 50 と重なった)。少し待って状態を読み直す
        time.sleep(15)
        state = json.loads(run(["gh", "pr", "view", pr, "--json", "state"]).stdout)["state"]
    print(f"{'MERGED' if state == 'MERGED' else 'STOP: merge できなかった'}: #{pr}\n{r.stdout}{r.stderr}".rstrip())
    return 0 if state == "MERGED" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
