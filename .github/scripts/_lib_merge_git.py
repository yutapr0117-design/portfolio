"""_lib_merge_git.py — safe_merge.py の git の呼び出し (ROOT・run) と、その上の巻き戻しの守り (revert_check)。

**なぜ切り出したか (2026-12-23・機械層)**: safe_merge.py が 893 / 900 行 (advisory) で、統合の列が毎日使い、12 月に 14 commit が入っていた。
巻き戻しの守り (#3915 の後に足した revert_check と、その自己検査 revert_selftest_errors) は ROOT と run だけに依る塊で、
safe_merge の外の名を使わない (依存の閉包を AST で数えた)。run は safe_merge 全体の git の呼び出しなので一緒に移し、
safe_merge.py は ROOT・run・revert_check・revert_selftest_errors を同じ名前で import し直す。本文は無改変で移した
(各文と、その直前の注の行を byte で同じに)。

**差し替えの効き方**: safe_merge の main・overlay_check・reland は、呼ぶたびに safe_merge の globals から run と revert_check を
引く。command_mode_errors (`patch.dict(globals(), run=…, revert_check=…)`) と _selftest_writer_arguments
(`patch.object(merge, "revert_check")`) は safe_merge の名を差し替えるので、今までどおり効く。revert_selftest_errors は
`revert_check.__globals__` (= この module) の run を差し替えるので、ここに一緒に置く必要がある。
"""
from __future__ import annotations

import os
import re
import subprocess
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
