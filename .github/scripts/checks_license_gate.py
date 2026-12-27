"""
checks_license_gate.py — 出す版を替える前の最後の門 (LICENSES/ACD-<版>-GATE.md) の固定が保たれていることを守る Check

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES

  504. **出す版を替える前の門の固定が、いまの草案・変更の一覧・門の文・読み手へ渡す指示文と一致すること** (BLOCKING・2026-11-25・議題 31):
       議題 29 の丁 = 「門を次の読みの前に固定し、一覧の漏れを埋めて 7 日置き、未使用の読み手 2 体で 1 回だけ読む。落ちたら 1.4 のまま」。
       本文・一覧・指示文・門の文のどれかを動かしたのに日数を数え直していない形、結果を見た後に固定し直す形 (2 回目の読み)、
       門の文を薄めた形を RED にする。数え直しは `moved_clauses.py --pin` が印を書き直すので差分に必ず出る。
       GATE.md の無い版では何も見ない (門を置いたときだけ働く)。落ちた門 (HIGH か PARTLY LISTED の HIGH が 1 以上) の後は、草案は次の版の
       ために動いてよいので sha は照らさず、確定の道具 (`_lib_gate_pin.gate_problems`) が確定を止め続ける。
       504b は、EFFECT-DIFF の印の high が通る条件と、現行の門に反する再読・印の更新を診断が勧めないことを作り物で当てる。
       **逆側**: 誤字 1 つの直しでも日数が数え直しになる (丁の趣旨)。印の since だけを昔へ書き換える形は、浅い履歴の CI からは見えず、
       確定の道具が git の履歴で見る。
  509. **本文に語を足す試作の節が「詰め直し」の段を持つこと** (ADVISORY・2026-12-13・オーナーの戒め「杜撰な改善の結果やん」・
       材料は Claude Duet の #8858 —— BLOCKING へ上げるのは議題 116 の決定の後):
       1.5 → 1.6 草案の +2,157 語の約 9 割は、議題 87〜113 で法の隙を閉じるたびに既存の文へ語を継ぎ足し、詰め直さなかった分である
       (issue 8859・段の規則は議題 116 で REVISION-PROTOCOL へ入る)。作業中の版の試作の冊 (`ACD-<版>-*CLARITY-TRIAL.md`) の節 `## N. T<番号>` のうち、
       T356 以降の節に `**詰め直し` で始まる段 (`**詰め直し（本文）**:` のような書き方も) が無いものを名指す (段は、足す語が既存の文の書き直しで済まないか・同じ条の
       要らなくなった語を消したか・正味の語数を書く)。509b は作り物の冊で、段の無い新しい節を見つけること・在る節と T355 以前の節を
       通すことを当てる。
       **逆側**: 段が在るかを見るだけで、書いた中身が正しいか (本当に詰め直したか) は見ない —— **中身が空の段でも通る**。
       中身は反例の担当と合議が読む。
       T355 以前の節は遡って求めない (書いた時に規則が無かった)。
  510. **確定の日の開示の一覧 `ACD-<版>.known-limits.md` が台帳の「残る」行と LH の番号で 1 対 1 であること** (ADVISORY・2026-12-14・
       議題 115 の決定 A): 確定の日に、台帳の残る行 (政策で残す・語で閉じない) を全部、英語の一覧に 1 行ずつ載せる。載せ漏れは行の数に出ない
       ので番号で照らす (載っていない残る行・残る行でない番号・2 度の名指し)。一覧の下書きは repo の外に在るので、**必須にするのは確定の
       道具** (`prepare_version_freeze.py` が、無いか 1 対 1 でなければ止める・予行は知らせるだけ)。この Check は、一覧が無い間は OK の文で
       「まだ無い・確定で止まる・残る行 N」と名指し (無いと黙る gate にしない)、在れば外れを ADVISORY で出す。本体は `_lib_known_limits`。
       **逆側**: 一覧の各行の中身 (効果・逆側・2 文以内) は見ない —— ドシエと合議が読む。
  511. **「写しは (rounds/ に) 無い」と書いた句のうち、その法源の写しが `LICENSES/rounds/` に在るものの候補が 0 であること**
       (ADVISORY・2026-12-20・機械層と統合の合意。BLOCKING へ上げるのは議題): 本体は `find_stale_absence.py` (`run`)。
       2026-12-19 の 1 日に 4 人が 5 巡して手で直した古い句のうち、16 件は「訂正」の型 (写しが先に在り、句は書いた時に既に外れていた)
       で、写しを置く PR の時点で照らす物が無い (補いの型は add_law_snapshot が置く時に知らせる)。候補 0 の main から始めた
       (#9279・#9280・#9292 の後)。鳴ったら道具を回し、写しの該当の行を開いてから、句の直後に訂正か補いの印を付ける (型の基準は道具の docstring)。
       **逆側**: 候補は句の鍵と写しの名・見出しが合っただけで、確かめたことを意味しない。鍵の形に無い書き方 (法の名の無い条番号・
       判決の通称・国の名の無い記録の札にだけ在る法) は拾わないので、**0 は古い句が無いことの証明ではない**。項までは照らさない (道具は「項が違う」を
       添えるだけ)。
"""


def freeze_date_selftest_errors() -> list[str]:
    """実 main の入力を対照する。版の確定・読み手の起動・正式記録の変更は行わない。"""
    import contextlib
    import io
    import sys
    from unittest.mock import patch
    import _lib_git_guard
    import prepare_version_freeze as freeze

    class ReachedRepository(Exception):
        pass

    failures = []
    cases = [(day, False) for day in ("2026-02-30", "2025-02-29", "2026-13-01", "0000-01-01",
                                      "20260228", "2026-W01-1", "2026-2-1", "tomorrow")]
    cases += [(day, True) for day in ("2026-02-28", "2024-02-29", "2026-12-01")]
    for day, valid in cases:
        argv = ["prepare_version_freeze.py", "--date", day, "--not-for-submission", "--rehearsal"]
        with patch.object(sys, "argv", argv), contextlib.redirect_stderr(io.StringIO()), \
                patch.object(_lib_git_guard, "require_unambiguous_origin", side_effect=ReachedRepository):
            try:
                freeze.main()
            except ReachedRepository:
                if not valid:
                    failures.append(f"不正な確定日 {day} で repository の処理へ進んだ")
            except SystemExit as exc:
                if valid or exc.code != 2:
                    failures.append(f"確定日 {day}: 期待しない終了 {exc.code}")
            else:
                failures.append(f"確定日 {day}: 入力検査の到達先を確認できない")
    return failures


def effect_diff_guidance_failures():
    """504b: 読後の本文移動を、旧い門の当て直しで通せると案内しない。実物の門には書かない。"""
    from pathlib import Path
    import tempfile
    import moved_clauses as moved
    import _lib_gate_pin as gate

    before = "1. TERMS\n\n" + "".join(f"  1.{i}  Alpha.\n\n" for i in range(1, 12)) + "END OF TERMS\n"
    old_sha = moved.body_sha(before)
    bad = []
    roots, loader = (moved.ROOT, gate.ROOT), moved.load
    with tempfile.TemporaryDirectory() as scratch:
        root = Path(scratch)
        licenses = root / "LICENSES"
        licenses.mkdir()
        gate_path = licenses / "ACD-1.5-GATE.md"
        try:
            moved.ROOT = gate.ROOT = root
            moved.load = lambda _spec: before
            for state in ("none", "pending", "result"):
                if state == "none":
                    gate_path.unlink(missing_ok=True)
                else:
                    gate_path.write_text("<!-- GATE-RESULT: " + ("none" if state == "pending" else
                        "date=2026-11-30 unlisted-high=0 partly-high=0 listed-high=0 listed-high-agreed=0 models=a,b reports=fixture") + " -->\n")
                for count, reapplied in ((0, False), (1, False), (11, False), (11, True)):
                    candidate = before.replace("Alpha", "Beta", count)
                    current_sha = moved.body_sha(candidate)
                    stamp_sha = current_sha if reapplied else old_sha
                    moved.load = lambda _spec: candidate if reapplied else before  # 記録した候補commitの本文を返す (5459 の照合に合わせる)
                    redo = ",".join(f"1.{i}" for i in range(1, 12)) if reapplied else "none"
                    (licenses / "ACD-1.5-EFFECT-DIFF.md").write_text(
                        f"<!-- EFFECT-DIFF: base=ACD-1.4 commit=abcdef123 body-sha256={stamp_sha} readers=2 "
                        f"read-sha256={old_sha} reapplied={redo} high=0 unsorted=0 -->\n")
                    problems = moved.effect_diff_gate("1.5", "1.4", candidate)
                    text = " ".join(problems)
                    expected = ("門の結果が在る" if state == "result" else "現行 GATE" if state == "pending"
                                else "読み手に読み直させる" if count > 10 else "動いた条だけを当て直し、印を書き直す")
                    old_advice = any(x in text for x in ("読み手に読み直させる", "当て直し、印を書き直す"))
                    if (not count and problems) or (count and (not problems or expected not in text
                            or (state != "none" and old_advice))):
                        bad.append(f"{state}/changed={count}/reapplied={reapplied}: {problems}")
        finally:
            moved.ROOT, gate.ROOT = roots
            moved.load = loader
    return bad


REWRITE_FLOOR = 356  # T356 から「詰め直し」の段を求める (2026-12-13・issue 8859・議題 116)


def rewrite_note_problems(text: str, floor: int = REWRITE_FLOOR) -> list[int]:
    """509: 試作の冊の節 `## N. T<番号>` のうち、floor 以降で `**詰め直し**` の段が無い節の T の番号。"""
    import re
    missing = []
    parts = re.split(r"(?m)^(?=## )", text)
    for part in parts:
        m = re.match(r"## \d+\.\s+T(\d+)", part)
        if m and int(m.group(1)) >= floor and not re.search(r"(?m)^\*\*詰め直し", part):  # 前方一致 (「**詰め直し（本文）**:」も)
            missing.append(int(m.group(1)))
    return missing


def rewrite_note_selftest_errors() -> list[str]:
    """509b: 作り物の冊で、段の無い新しい節だけを見つけることを当てる。"""
    sample = ("# 冊\n\n## 1. T355 —— 古い節\n\n**形**: x\n\n"
              "## 2. T356 —— 段が在る\n\n**詰め直し**: 正味 −9\n\n"
              "## 2b. T358 —— 書き方の違う段\n\n**詰め直し（本文）**: 正味 0\n\n"
              "## 3. T357 —— 段が無い\n\n**形**: y\n**逆側**: 詰め直し は本文の中の語\n\n"
              "## 4. 表 —— 試作でない節\n\nz\n")
    got = rewrite_note_problems(sample)
    return [] if got == [357] else [f"509b: 作り物の冊で {got} を返した (期待は [357])"]


def run(ctx):
    check = ctx.check

    # ── 504. 出す版を替える前の門の固定が、いまの草案・一覧・文と一致すること (BLOCKING) ─────────
    from _lib_gate_pin import RESULT, gate_file, high_problem, pin_problems
    from moved_clauses import working_draft
    _v504 = working_draft().name.split("-")[1]
    _bad504 = pin_problems(_v504)
    _pend504 = _bad504 is not None and "<!-- GATE-PIN: pending -->" in gate_file(_v504).read_text(encoding="utf-8")
    check(
        not _bad504,
        (f"Check 504: ACD-{_v504} の門 (GATE.md) は置かれていない" if _bad504 is None
         else f"Check 504: ACD-{_v504} の門は置かれているが、固定の印はまだ打たれていない (日数を数えていない)" if _pend504
         else f"Check 504: ACD-{_v504} の門の固定が、草案の本文・変更の一覧・門の文・指示文と一致する"),
        (f"Check 504: ACD-{_v504}-GATE.md の固定が破れている: {_bad504}。動かすなら `python3 .github/scripts/moved_clauses.py --pin` で"
         "日数を数え直し、同じ commit に入れよ (結果が在れば数え直せない —— 読みは 1 回だけ)"),
        blocking=True,
    )
    # 504b: EFFECT-DIFF の印の high の条件を、作り物の結果で当てる (確定の道具だけが呼ぶ関数は、壊れてもふだんの run では黙る)
    _r504 = {k: RESULT.search("<!-- GATE-RESULT: date=2026-01-09 unlisted-high=%d partly-high=%d listed-high=%d listed-high-agreed=%d "
                              "models=a,b reports=x -->" % n) for k, n in
             {"合格": (0, 0, 3, 3), "一覧に無い": (1, 0, 3, 3), "PARTLY": (0, 1, 3, 3), "反対あり": (0, 0, 3, 2)}.items()}
    _tab504 = [(0, None, True), (1, None, False), (3, "合格", True), (0, "合格", False), (2, "合格", False),
               (3, "一覧に無い", False), (3, "PARTLY", False), (3, "反対あり", False), (0, "一覧に無い", False)]
    _bad504b = [(h, k) for h, k, ok in _tab504 if (high_problem(h, _r504[k] if k else None) is None) != ok]
    from _lib_gate_pin import history_selftest_errors
    _bad504b += history_selftest_errors()
    from rehearse_version_freeze import freeze_process_selftest_errors
    _bad504b += freeze_process_selftest_errors()
    _bad504b += freeze_date_selftest_errors()
    from _lib_gate_pin import report_selftest_errors
    _bad504b += report_selftest_errors()
    from _lib_gate_pin import marker_selftest_errors
    _bad504b += marker_selftest_errors()  # 区切りと印の数え方 (2026-12-03・PR 5206 の書き直し)
    import doctest as _dt504p
    from _lib_gate_pin import pin_blockers as _pb504
    from pathlib import Path as _P504p
    _r504p = _dt504p.DocTestRunner(verbose=False)
    for _t504p in _dt504p.DocTestFinder().find(_pb504, "pin_blockers", globs={"pin_blockers": _pb504, "Path": _P504p}):
        _r504p.run(_t504p, out=lambda _s: None)
    if _r504p.failures:
        _bad504b.append("GATE-PIN を打たない理由 (台帳の開いている行・議題 120) の自己検査が外れた")
    from _lib_gate_pin import pin_day_problem as _pd504
    _r504d = _dt504p.DocTestRunner(verbose=False)
    for _t504d in _dt504p.DocTestFinder().find(_pd504, "pin_day_problem", globs={"pin_day_problem": _pd504}):
        _r504d.run(_t504d, out=lambda _s: None)
    if _r504d.failures or not _r504d.tries:
        _bad504b.append("印の日と main に入れる日の照らし (2026-12-27・safe_merge の止め) の自己検査が外れた")
    from _lib_gate_pin import must_say_selftest_errors
    _bad504b += must_say_selftest_errors()  # 門の文の必須の句を版によらない形で (2026-12-04・1.6 の門の文)
    import doctest
    import rehearse_version_freeze
    _bad504b += rehearse_version_freeze.rehearsal_clock_selftest_errors()
    if doctest.testmod(rehearse_version_freeze).failed:
        _bad504b.append("consistency の予行完了・途中終了・逐語の付録の対照が失敗")
    from moved_clauses import effect_diff_source_selftest_errors
    _bad504b += effect_diff_source_selftest_errors()
    _guidance504b = effect_diff_guidance_failures()
    from prepare_gate_reading import previous_selftest_errors
    _bad504b += previous_selftest_errors()
    from prepare_gate_reading import reading_history_selftest_errors
    _bad504b += reading_history_selftest_errors()
    _bad504b += rehearse_version_freeze.rehearsal_tree_selftest_errors()
    from _lib_gate_output_probe import output_location_selftest
    _bad504b += output_location_selftest()[0]
    # 束 L の台帳 (法的な隙と矛盾・議題 81) の状態の語と閉じ方の条件 (ADVISORY・本体と逆側は _lib_legal_holes)
    from _lib_legal_holes import advisory as _lh504, selftest_errors as _lh504_self
    _bad504b += _lh504_self()
    _ok504l, _msg504l = _lh504(ctx.ROOT)
    check(_ok504l, f"Check 504 (束 L の台帳・ADVISORY): {_msg504l}", f"Check 504 (束 L の台帳・ADVISORY): {_msg504l}", blocking=False)
    # 入口の 3 冊が書く台帳の数 (議題 82 の条件・2026-12-05): 数は台帳の実測と同じ・N = M + K + O・台帳を名指す冊は数の文を持つ (日付は形だけ)
    from _lib_legal_holes import entrance_sites as _ent504
    _es504, _ep504 = _ent504(ctx.ROOT)
    _ed504 = [f"{s['what']}: {s['old']} → {s['new']}" for s in _es504 if s["old"] != s["new"] and not s["what"].endswith("日付")] + _ep504
    check(not _ed504, f"Check 504 (入口の台帳の数): 入口の冊の台帳の数の文 {len(_es504) // 5} か所が台帳の実測と同じ",
          f"Check 504 (入口の台帳の数): 入口の冊の台帳の数が実測と違う: {_ed504[:6]}。`python3 .github/scripts/sync_stated_counts.py --apply` で直す", blocking=True)
    check(
        not _bad504b and not _guidance504b,
        f"Check 504b: EFFECT-DIFF の high は門の条件に従い ({len(_tab504)} 例)、本文移動の診断は現行の門を回し直させない (12 例)・候補commitの本文照合 (8 対照)",
        f"Check 504b: EFFECT-DIFF の high の条件の不整合 {_bad504b}、本文移動の誤った案内 {_guidance504b}",
        blocking=True,
    )

    # ── 509. 本文に語を足す試作の節が「詰め直し」の段を持つこと (ADVISORY) ─────────
    _v509 = working_draft().name.split("-")[1]
    _miss509 = {}
    for _f509 in sorted((ctx.ROOT / "LICENSES").glob(f"ACD-{_v509}-*CLARITY-TRIAL.md")):
        _m = rewrite_note_problems(_f509.read_text(encoding="utf-8"))
        if _m:
            _miss509[_f509.name] = _m
    _self509 = rewrite_note_selftest_errors()
    check(
        not _miss509 and not _self509,
        f"Check 509: ACD-{_v509} の試作の節 (T{REWRITE_FLOOR} 以降) はすべて「詰め直し」の段を持つ (509b の作り物 1 冊も通る)",
        f"Check 509 (ADVISORY): 「詰め直し」の段の無い試作の節 {_miss509} {_self509}。語を足すなら、既存の文の書き直しで済まないか・"
        "同じ条の要らなくなった語を消したか・正味の語数を `**詰め直し**:` の段に書く (issue 8859・議題 116)",
        blocking=False,
    )

    # ── 510. 確定の日の開示の一覧が台帳の「残る」行と 1 対 1 であること (ADVISORY) ─────────
    from _lib_known_limits import problems as _kl510
    import doctest as _dt510
    import _lib_known_limits as _klm510
    _bad510, _state510 = _kl510(ctx.ROOT / "LICENSES", _v509, required=False)
    import contextlib as _cl510, io as _io510
    with _cl510.redirect_stdout(_io510.StringIO()):  # doctest の失敗の報告を consistency の出力へ混ぜない (498 (m) の CRASHED と同じ型)
        _fail510 = _dt510.testmod(_klm510, verbose=False).failed
    if _fail510:
        _bad510 = _bad510 + ["_lib_known_limits の doctest が外れた"]
    check(
        not _bad510,
        f"Check 510: {_state510}",
        f"Check 510 (ADVISORY): 確定の日の開示の一覧の外れ: {_bad510} —— 台帳の残る行を 1 行ずつ載せる (議題 115 の A)",
        blocking=False,
    )

    # ── 511. 「写しは無い」と書いた句のうち、写しが rounds/ に在るものの候補が 0 であること (ADVISORY) ─────────
    import find_stale_absence as _fsa511
    _found511, _why511, _wins511, _books511, _names511 = _fsa511.run(ctx.ROOT)
    _at511 = [f"{x[1]} {x[0]}「{x[2]}」→ {x[3]}" for x in _found511]
    check(
        not _found511,
        f"Check 511: 「写しは無い」と書いた句で、写しが rounds/ に在るものの候補は 0 (冊 {len(_books511)}・写し {len(_names511)} 本)。"
        "限り: 鍵の形に無い書き方 (法の名の無い条番号・判決の通称・国の名の無い記録の札にだけ在る法) は拾わないので、0 は古い句が無いことの証明ではない",
        f"Check 511 (ADVISORY): 写しが rounds/ に在るのに「写しは無い」と書いた句の候補 {len(_found511)} 件: {_at511[:6]}。"
        "候補は句の鍵と写しの名・見出しが合っただけで、確かめたことを意味しない —— `python3 .github/scripts/find_stale_absence.py` で"
        "当たった鍵と写しの行を見て、写しの該当の行を開いてから、句の直後に訂正か補いの印を付ける (型の基準は find_stale_absence.py の docstring の末)。"
        "古い文は消さずに残し、印だけを足す",
        blocking=False,
    )

