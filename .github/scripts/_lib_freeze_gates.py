#!/usr/bin/env python3
"""_lib_freeze_gates.py — 版を確定する日の門（gate_6b・gate_6c）と、公開アーカイブの写しの鮮度（archive_cache_staleness・
_month_404_recently・month404_history_selftest_errors）を prepare_version_freeze.py から分けた module (2026-12-01・ec91d6)。

**なぜ在るか**: 別の AI の PR 8 本（#5208・#5292・#5324・#5349・#5761・#5937・#5768・#5410）が prepare_version_freeze.py に
確定日の記録・待期の数え方・入力の検査を足し、880 → 1,012 行になって Check 365（1,000 行 BLOCKING）に当たった。
門（提出できるかの判定）と確定の手続き（本文の凍結・記述子・CHANGELIST）は変わる理由が違うので、門をここへ移す。
関数の中身は 1 字も変えていない（git log -S で元の PR に辿れる）。prepare_version_freeze は末尾でこの module の名を
再 export するので、`from prepare_version_freeze import gate_6c`（submission_gate.py）や
`freeze.archive_cache_staleness(...)`（_lib_archive_clock_probe.py）はそのまま動く。

循環: この module は prepare_version_freeze の名（定数と補助関数）を import し、prepare_version_freeze は定義を全部終えた
末尾でこの module を import する。どちらを先に import しても、prepare_version_freeze の名は再 export の時点で定義済み。
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

# 本体の名 (L・RULE・working_draft) を取る。本体を `python3 prepare_version_freeze.py` として直接回すと module の名が
# __main__ になり、`import prepare_version_freeze` は同じ file を 2 度読んで循環する (12-01 に --help で実測) ——
# __main__ が本体の file なら、その module をそのまま使う。
_main = sys.modules.get("__main__")
if getattr(_main, "__file__", None) and str(_main.__file__).endswith("prepare_version_freeze.py"):
    _host = _main
else:
    import prepare_version_freeze as _host
L, RULE, working_draft = _host.L, _host.RULE, _host.working_draft

def _month_404_recently(lst: str, d, today) -> bool:
    """日次の取得 (fetch_osi_watch.py・~/osi-fetch/watch/<日付>/summary.json) が 3 日以内に、そのリストの今月を HTTP 404 と
    記録したか。pipermail は月の最初の投稿が来るまで月のページを作らない (2026-11-16: 両リストとも 11 月は 16 日間 404)。"""
    return _recent_month_observation(lst, d, today) == "HTTP 404"


def _watch_value(path: Path, key: str):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    if not isinstance(data, dict):
        raise ValueError(path)
    return data.get(key)


def _recent_month_observation(lst: str, d, today) -> str | None:
    """直近の 404 と取得成功を区別する。通信失敗はどちらの証拠にもならない。"""
    import datetime
    key = f"license-{lst}_{d.strftime('%Y-%B')}.txt"
    root = Path.home() / "osi-fetch" / "watch"
    for k in range(4):
        s = root / (today - datetime.timedelta(days=k)).isoformat() / "summary.json"
        observed = _watch_value(s, key)
        if observed == "HTTP 404":
            return observed
        if isinstance(observed, str) and re.fullmatch(r"[0-9a-f]{8}", observed):
            return "取得済み"
    return None


def _missing_month_allowed(lst: str, today) -> bool:
    # 日次取得と --to-cache は別。成功後の再取得に失敗すると同日の summary は上書きされるが、
    # fetch_osi_watch は baseline に成功した対象を残す。別の月・別のリストの成功は使わない。
    key = f"license-{lst}_{today.strftime('%Y-%B')}.txt"
    previous = _watch_value(Path.home() / "osi-fetch" / "watch" / "baseline.json", key)
    if previous is not None:
        return False
    observed = _recent_month_observation(lst, today, today)
    return observed == "HTTP 404" or (today.day <= 3 and observed is None)


def month404_history_selftest_errors() -> list[str]:
    """新しい取得成功が古い404を失効させること。取得自体は行わない。"""
    import datetime
    import tempfile
    from unittest.mock import patch
    today = datetime.date(2026, 11, 30)
    cases = (("missing", [], False), ("recent-404", [(0, "HTTP 404")], True),
             ("success-after-404", [(0, "a1b2c3d4"), (1, "HTTP 404")], False),
             ("404-after-success", [(0, "HTTP 404"), (1, "a1b2c3d4")], True),
             ("unknown-after-404", [(0, "取得失敗 OSError"), (1, "HTTP 404")], True),
             ("expired-404", [(4, "HTTP 404")], False))
    bad = []
    for name, observations, expected in cases:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for days_ago, value in observations:
                summary = root / "osi-fetch/watch" / (today - datetime.timedelta(days=days_ago)).isoformat() / "summary.json"
                summary.parent.mkdir(parents=True)
                summary.write_text(json.dumps({"license-review_2026-November.txt": value,
                                               "license-discuss_2026-November.txt": "HTTP 404"}), encoding="utf-8")
            with patch.object(Path, "home", return_value=root):
                got = _month_404_recently("review", today, today)
            if got != expected:
                bad.append(f"month404 history self-test {name}: {got} != {expected}")
    return bad


def archive_cache_staleness(today: "datetime.date | None" = None) -> list[str]:
    """census の写しが提出の日に新しいか (6c の逆側「未読 0 は写しの上の数」を手順でなく止めにする・2026-11-16)。

    先月の両リストは月が終わった後に取ったもの、今月の両リストは 3 日以内に取ったものが写しに在ること。今月の初め 3 日は、
    投稿が無いと月の file が無いので、未観測でも今月の欠落を許す。その後も直近 3 日以内の 404 なら許す。
    ただし日次取得で今月の本文を取得済みなら、月初でも写しを要する。写しが無い機械では「写しが無い」と止まる。
    取得日が判定日より未来なら、期限内の取得の証拠として使わず止める。
    """
    import datetime
    import os
    from fetch_osi_watch import JST
    # 取得側が月と summary.json の日別 dir を JST で作る。同じ暦で取得日も照らす。
    today = today or datetime.datetime.now(JST).date()
    cache = Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", Path.home() / "osi-archive-cache"))
    if not cache.is_dir():
        return [f"census の写し {cache} が無い (未読 0 を確かめられない)"]
    first = today.replace(day=1)
    prev = first - datetime.timedelta(days=1)
    out = []
    for lst in ("review", "discuss"):
        for d, need_after in ((prev, first), (today, today - datetime.timedelta(days=3))):
            f = cache / f"license-{lst}-{d.strftime('%Y-%B')}.txt"
            got = datetime.datetime.fromtimestamp(f.stat().st_mtime, JST).date() if f.exists() else None
            if got is not None and got > today:
                # 取得日が判定日より未来なら、期限内の取得の証拠として使わず止める (#5688)
                out.append(f"写しの {f.name} の取得日 {got} が判定日 {today} より未来 —— "
                           "取得環境の時計を確認し、fetch_osi_watch.py --to-cache で取り直す")
                continue
            if got is None and d is today:
                try:
                    if _missing_month_allowed(lst, today):
                        continue
                except (OSError, ValueError):
                    out.append(f"写しの {f.name} が無く、日次の取得記録が読めない —— baseline.json と summary.json を確認する")
                    continue
            if got is None or got < need_after:
                out.append(f"写しの {f.name} が{'無い' if got is None else f' {got} の取得で古い'} —— "
                           "fetch_osi_watch.py --to-cache で取り直し、census を --pin で回し直して未読を確かめる")
    return out


def gate_6b(today: "datetime.date | None" = None) -> list[str]:
    """段 6b (OSI-APPROVAL-PLAN.md §4・SUBMISSION-MATERIALS §0 の 0b): 出す版を license-discuss に少なくとも 30 日置いてから確定する。

    投稿の日は、草案の冒頭の節 "Changes since the version posted on <YYYY-MM-DD>" が記録する (50 と 1c の合意・2026-11-15)。
    日付は公開アーカイブに届いた日で、同じ節にその通の URL (license-discuss の pipermail・日付と同じ月) が要る (2026-11-16)。
    拒否の道: 同じ節に "Posting rejected by moderation on <日付>" と rounds/ の stub の path が在れば、stub の実在と在庫、
    FROZEN.md の <!-- STAGE-6B-DECISION: <日付> proceed … --> (拒否より後) を見て通す (段 6b の (3)・50 の提案)。
    その節が無ければ、窓はまだ始まっていない。根拠は Chestek 氏 2026-01-23 の "at least 30 days for feedback on
    license-discuss before submitting to license-review"。**逆側** (段 6b の行と同じ): 規則ではなく 1 人の助言で、30 日置いても
    議論が来る保証は無い。届いたかは公開アーカイブで確かめる (ゲート 10) —— この関数は日付しか見ない。
    """
    import datetime
    # 提出の gate (submission_gate.gate) と Check 453c の投稿日検査と同じ UTC。JST の日境界で待期や未来の決定を先に通さない。
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    from _lib_draft_counts import with_changes
    head = with_changes(working_draft()).split(RULE, 1)[0]
    anchor = "Changes since the version posted on "
    records = list(re.finditer(re.escape(anchor) + r"(\d{4}-\d{2}-\d{2})(?=:|\s|$)", head))
    if head.count(anchor) != len(records):
        return ["段 6b: 投稿の記録に YYYY-MM-DD の日付が無いものがある —— 古い記録で代用しない"]
    if not records:
        return ["段 6b: 出す版を license-discuss に出した記録が草案の冒頭に無い (\"Changes since the version posted on <日付>\")"
                " —— 30 日の窓が始まっていない。投稿はオーナーが自分の言葉で書く (B14)"]
    for record in records:
        try:
            datetime.date.fromisoformat(record.group(1))
        except ValueError:
            return [f"段 6b: 投稿の日 {record.group(1)} が実在しない —— 古い記録で代用しない"]
    latest = max(record.group(1) for record in records)
    selected = [record for record in records if record.group(1) == latest]
    if len(selected) != 1:
        return [f"段 6b: 最新の投稿の日 {latest} の記録が複数あり、根拠の節を一意に選べない"]
    m = selected[0]
    # 日付は投稿が公開アーカイブに届いた日で、同じ節にその通の URL を置く (50 の提案・2026-11-16): moderation で拒否された投稿は
    #   届いていないので、日付だけでは窓を数えられない。照らすのは URL の形と月の一致だけで、届いたことはゲート 10 で人が確かめる
    end = min((record.start() for record in records if record.start() > m.start()), default=len(head))
    sec = head[m.start():end]  # 後ろの別の投稿の URL や拒否記録を借りない
    nxt = re.search(r"\n\s*\n\s*[*-] |\n\S", sec[1:])
    sec = sec[: nxt.start() + 1] if nxt else sec
    d = datetime.date.fromisoformat(m.group(1))
    rej = re.search(r"Posting rejected by moderation on (\d{4}-\d{2}-\d{2})", sec)
    if rej:
        # 拒否の道 (段 6b の (3)・50 の提案・2026-11-16): 拒否された投稿は届いていないので 30 日は数えない。拒否の stub
        #   (B14 の off-list の stub と同じ形・本文を置かない) が rounds/ に実在して在庫に載り、FROZEN.md の
        #   STAGE-6B-DECISION marker が拒否の日より後に「proceed」と決めていれば通す。判断が記録に残ることが条件
        from submission_gate import rejection_problems
        stub = re.search(r"(LICENSES/rounds/[\w.\-]+\.txt)", sec)
        bad = rejection_problems(rej.group(1), stub.group(1) if stub else None,
                                 (L / "FROZEN.md").read_text(encoding="utf-8"), today)
        return [f"段 6b (拒否の道): {x}" for x in bad]
    u = re.search(r"https://lists\.opensource\.org/pipermail/license-discuss_lists\.opensource\.org/(\d{4}-[A-Z][a-z]+)/\d+\.html", sec)
    if not u:
        return [f"段 6b: {m.group(1)} の投稿の公開アーカイブの URL が同じ節に無い (届いた記録が無い・ゲート 10) —— 窓は始まらない"]
    if u.group(1) != d.strftime("%Y-%B"):
        return [f"段 6b: 投稿の日 {m.group(1)} と公開アーカイブの URL の月 {u.group(1)} が合わない"]
    left = (d + datetime.timedelta(days=30) - today).days
    return [f"段 6b: {m.group(1)} に届いた版の 30 日の窓が、あと {left} 日残っている"] if left > 0 else []


def gate_6c() -> list[str]:
    """提出のゲート 6c (REVISION-PROTOCOL.md §3.6・SUBMISSION-MATERIALS §0 の 0a): 未読が 0 で、読んだ節がすべて反映されている。

    オーナーの前提 (2026-11-15)「OSI スレッドに未読が有り、未反映で本申請なんて出せないでしょ。全て読んで反映してこそ、
    出せるクオリティになるはずです。」。確定 (この道具) は提出する版を作る手順なので、満たさなければ止まる。数え方は
    Check 498 (h) と Check 501 / 501b と同じ関数。**逆側** (6c の行と同じ): census の候補の外は未読 0 に入らない。
    2 通以下の会話は、決定の形の未読だけで止める (議題 152)。決定の形の判じを誤った会話は門の外へ落ちる。
    """
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from _lib_dossier import BACKFILL_PENDING, backfill_table_misses, reflect_field_misses
    from census_decision_statements import candidate_input_problems, candidate_rows, read_rows, reading_inventory_problems
    out = reading_inventory_problems(L)
    if out:
        return [f"ゲート 6c の一覧を検証できない: {problem}" for problem in out]
    import os
    cache = Path(os.environ.get("DOSSIER_ARCHIVE_CACHE", Path.home() / "osi-archive-cache"))
    out = candidate_input_problems(L, cache)
    if out:
        return [f"ゲート 6c の候補入力を検証できない: {problem}" for problem in out]
    cand = {(k, d) for k, d, _t in candidate_rows(L)}
    read = {(k, d) for k, d, _t in read_rows(L)} & cand
    if len(cand) - len(read):
        out.append(f"未読のスレッドが {len(cand) - len(read)} 本ある (候補 {len(cand)} 本のうち {len(read)} 本を読んだ)")
    # 2 通以下の会話 (議題 152・2026-12-23): 母数は決める側の通を含む会話の全部。門で止めるのは決定の形の会話まで ——
    #   残りは Check 498 (h) の ADVISORY が読み切るまで数えて出す (読む価値の低い通の残りで提出を止めない・本文の条件 (d))
    from _lib_census_small import gate_problems as _small_gate
    out += _small_gate(L)
    # 読了の後に届いた通 (2026-12-07): 読んだ会話に、READ-THREADS の 3 列目 (どの通まで読んだか) より後の通が在れば未読と同じに止める
    import census_decision_statements as _cds
    from census_decision_statements import conversations, late_after_read
    from _lib_census_rows import read_throughs
    # census の写しの既定は cwd 相対の "archive-cache"、このゲートの既定は ~/osi-archive-cache で、2 つが食い違っていた (2026-12-10・
    #   統合の #8371): 写しの在る機械で候補入力の照らしを通ると、conversations() が別の場所を見て SystemExit で止まり、
    #   list_open_items (Check 489 の本体の行) が赤になった。上で確かめた同じ写しを census にも見せる
    _cds.CACHE = cache
    late, _undated = late_after_read(conversations(), read_rows(L), read_throughs(L))
    if late:
        out.append(f"読了の後に届いた通のある会話が {len(late)} 本ある: " + "; ".join(f"{d} {t[:40]}" for d, t, _a, _b in late[:5]))
    _n, bad, pending = reflect_field_misses(L)
    if bad or pending:
        out.append(f"§1.242 以降の節の反映の欄が欠けるか未定: {len(bad)} 件・未定 {len(pending)} 件")
    out += archive_cache_staleness()
    _n, bad_b, missing = backfill_table_misses(L)
    if bad_b or missing or BACKFILL_PENDING:
        out.append(f"古い節の反映: 表・欄の誤り {len(bad_b)} 件・反映の無い節 {len(missing)} 件・未定の反映 {len(BACKFILL_PENDING)} 件")
    return out
