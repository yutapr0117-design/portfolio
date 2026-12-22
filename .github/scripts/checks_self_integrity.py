"""
checks_self_integrity.py — Check の集まりそのものの自己整合 (docstring の一覧 ⟺ section 見出し・runbook §9 の総数・
module の登録 ⟺ 実行 ⟺ 実在) を見る Check 群 (extracted from check_repository_consistency.py — check.py split track・
category "self-integrity")。

**なぜ切り出したか (2026-12-23・機械層)**: 本体 check_repository_consistency.py が advisory (950) の手前 (942 行) で、
module を 1 本切り出すたびに登録 1 行と呼び出しの節 (~7 行) で伸びる —— あと 1 本で予算を越える。本体に残っていた
Check の本文はこの 3 つ (45・70・431) だけで、どれも静的な照合 (file を読んで比べる) なので位置に依らない。
本文は無改変で移した (行の中身は byte で同じ・`def run(ctx):` の中へ 4 桁字下げしただけ)。本体の `_aggregate_check_numbers`
と `CHECK_SOURCE_FILES` は本体に残し、ctx で受け取る (105 と同じ形)。本文の "this file" は、移す前の本体を指す。
probe_scope は本 module を ALWAYS に置き、どの CHECK_ONLY_MODULE でも走らせる (本体に在った頃と同じ被覆 —— 他の module の
scoped run でも 45 / 70 / 431 が鳴る)。

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES (Checks 45/70/105 span this file)

Checks performed (moved verbatim from check_repository_consistency.py):
  431. Check モジュールの **登録 ⟺ 実行 ⟺ 実在** 3 集合一致。`checks_*.py` は
       (a) ディスク上に存在し、(b) `CHECK_SOURCE_FILES` に登録され、(c) `<module>.run(_ctx)` で
       実行される、の 3 つが揃って初めて機能する。各 module の docstring は
       "Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES" と
       **宣言している**が、その宣言を検証する層は存在しなかった (実測 2026-08-18 時点では
       54=54=54 で偶然そろっていただけ)。ずれると 2 方向に壊れる: **(b) だけ欠ける**と、
       その module の Check は実行されるのに Check 45 (docstring↔section) / 70 (総数) /
       105 (map bijection) の集約対象から外れ、自己整合の層が silent に穴を持つ。
       **(c) だけ欠ける**方が重く、Check は runbook §9 の「総数」に数えられ Check 45 にも
       検証されるのに **一度も実行されない** —— 「N 個の Check が守っている」という記述が
       嘘になる。check.py の分割は sustained track で module が継続的に増えるため、
       手で 3 箇所を同期し続ける前提そのものが drift 源。#1141 (mutation を登録したのに
       probe に乗っていなかった) と同じ「登録した ≠ 実行される」class の Check 層面。(BLOCKING)

  45. This check file's self-documentation matches its implementation: the numbered "N. ..."
      inventory entries in the module docstrings and the "# ── N." section headers in the code
      describe the same set of checks, contiguous 1..N with no gaps or duplicates on either side.
      They are two hand-maintained descriptions of the same checks; nothing else stops them
      drifting apart (a check added in the body but not the inventory, or renumbered on one side),
      which would make the documentation lie about what it enforces. It is self-referential: true
      because anyone adding a check updates BOTH — the discipline it exists to keep. It asserts
      structural agreement of the documentation, not the behaviour of any check. (BLOCKING)
  70. total-check-runbook.md §9 check-count cross-reference: docs/architecture/total-check-
      runbook.md §9 の「consistency Check 総数」行に記述された Check 件数 (`**N**`) が
      check_repository_consistency.py の実装上の Check 番号最大値と一致することを機械強制する。
      Check 45 が docstring inventory ↔ section header の bijection を見るのに対し、本 Check
      は「実装ファイル ↔ runbook §9」の cross-document 整合性を担う。新 Check 追加時に runbook
      を更新し忘れる drift を pre-commit で構造的に閉じる。(BLOCKING)
"""
import re


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check
    warnings = ctx.warnings
    CHECK_SOURCE_FILES = ctx.CHECK_SOURCE_FILES
    _aggregate_check_numbers = ctx.aggregate_check_numbers

    # ── 45. This file's self-documentation matches its implementation (BLOCKING) ──
    # Two hand-maintained descriptions of the check set live in this file: the numbered
    # inventory inside the module docstring ("N. ...") and the numbered section-header
    # comments in the code body ("# ── N."). They are currently in agreement, but nothing
    # stops them from drifting — e.g. a future check added to the body whose inventory line
    # is forgotten, or a renumber applied on one side only. If they drift, this file's own
    # documentation starts lying about what it enforces, and no other check notices. This
    # meta-check makes their agreement an invariant.
    #
    # Why this is not circular reasoning: we deliberately parse the docstring and the body
    # SEPARATELY and compare them to EACH OTHER. The check passes only when the two
    # independent descriptions coincide; it cannot pass by "describing itself", because
    # Check 45 must appear as a line in BOTH the docstring inventory AND as a body section
    # header to be counted on both sides. The assertion is about structural agreement of the
    # documentation, never about the behaviour of any individual check.
    #
    # We read the check source files from disk (not via introspection) so the check sees exactly
    # the committed bytes a reviewer would read. CHECK_SOURCE_FILES lets the inventory/section
    # bijection span multiple modules once check.py is split into cohesive files.
    _inv45, _sec45 = _aggregate_check_numbers()
    if _inv45 or _sec45:
        def _contiguous(seq):
            # True when seq is exactly [1, 2, ..., max] with no gaps and no duplicates.
            return bool(seq) and seq == list(range(1, seq[-1] + 1))

        # 45a — the docstring inventory is a clean contiguous 1..N with no gaps/dupes.
        check(_contiguous(_inv45),
              f"Check 45a: docstring check inventory is contiguous 1..{_inv45[-1] if _inv45 else 0} "
              "(no gaps or duplicate numbers)",
              f"Check 45a: docstring check inventory is not a clean 1..N sequence ({_inv45}) — "
              "a check number is missing, duplicated, or out of order in the module docstring",
              blocking=True)
        # 45b — the body section headers are a clean contiguous 1..N with no gaps/dupes.
        check(_contiguous(_sec45),
              f"Check 45b: code section headers are contiguous 1..{_sec45[-1] if _sec45 else 0} "
              "(no gaps or duplicate numbers)",
              f"Check 45b: code section headers are not a clean 1..N sequence ({_sec45}) — "
              "a '# ── N.' header is missing, duplicated, or out of order in the code body",
              blocking=True)
        # 45c — the two descriptions agree: same set of check numbers on both sides.
        check(set(_inv45) == set(_sec45),
              f"Check 45c: docstring inventory and code section headers describe the same "
              f"{len(_sec45)} checks (self-documentation matches implementation)",
              "Check 45c: docstring inventory and code section headers have drifted apart — "
              f"only in docstring: {sorted(set(_inv45) - set(_sec45))}; "
              f"only in code body: {sorted(set(_sec45) - set(_inv45))}",
              blocking=True)
    else:
        check(False, "",
              "Check 45: could not locate this file's module docstring to self-verify "
              "documentation/implementation agreement",
              blocking=True)

    # ── 70. total-check-runbook.md §9 check-count cross-reference (BLOCKING) ──────
    # docs/architecture/total-check-runbook.md §9 の「consistency Check 総数」行に記述された
    # Check 件数 (`**N**`) が、check_repository_consistency.py の実際の Check 番号最大値と
    # 一致することを機械強制する。Check 45 が docstring inventory ↔ section header の bijection
    # を見るのに対し、本 Check は「実装ファイル ↔ runbook §9」の cross-document 整合性を担う。
    # 新 Check 追加時に runbook を更新し忘れる drift を pre-commit で構造的に閉じる。
    _runbook70 = ROOT / "docs" / "architecture" / "total-check-runbook.md"
    if _runbook70.exists() and CHECK_SOURCE_FILES:
        _, _section_nums70 = _aggregate_check_numbers()
        _actual_max70 = max(_section_nums70) if _section_nums70 else 0
        _runbook_src70 = _runbook70.read_text(encoding="utf-8")
        _runbook_match70 = re.search(r"consistency Check 総数\s*\|\s*\*\*(\d+)\*\*(?:（最大番号 (\d+)。)?", _runbook_src70)
        _runbook_n70 = int(_runbook_match70.group(1)) if _runbook_match70 else 0
        _runbook_m70 = int(_runbook_match70.group(2) or 0) if _runbook_match70 else 0  # 同じ行の最大番号 (2026-11-11・監査 #15)
        check(
            _runbook_n70 == _actual_max70 == _runbook_m70 and _actual_max70 > 0,
            f"Check 70: total-check-runbook.md §9 records {_runbook_n70} checks (最大番号 {_runbook_m70}) == implementation max {_actual_max70}",
            f"Check 70: total-check-runbook.md §9 records {_runbook_n70} (最大番号 {_runbook_m70 or '読めない'}) but implementation has {_actual_max70}. "
            f"runbook §9 の「consistency Check 総数」を `**{_actual_max70}**（最大番号 {_actual_max70}。` に同期せよ",
        )
    else:
        warnings.append("Check 70: runbook or check script not found — count cross-reference skipped")

    # ── 431. Check モジュールの 登録 ⟺ 実行 ⟺ 実在 3 集合一致 (BLOCKING) ──────────────
    # `checks_*.py` は (a) 実在し (b) CHECK_SOURCE_FILES に登録され (c) run(_ctx) で実行される、
    # の 3 つが揃って初めて機能する。各 module の docstring は「CHECK_SOURCE_FILES 経由で集約される」
    # と宣言しているが、それを検証する層は無かった。(b) が欠けると自己整合 Check 45/70/105 の
    # 集約から外れ、(c) が欠けると **総数に数えられるのに一度も実行されない** Check ができる。
    # #1141 (登録したのに probe に乗らない mutation) と同じ「登録した ≠ 実行される」class。
    _self431 = (ROOT / ".github" / "scripts" / "check_repository_consistency.py").read_text(encoding="utf-8")
    _onfs431 = {p.name for p in (ROOT / ".github" / "scripts").glob("checks_*.py")}
    _listed431 = {p.name for p in CHECK_SOURCE_FILES if p.name.startswith("checks_")}
    # 実際の呼び出しは `import checks_X as _checks_X` → `_checks_X.run(_ctx)` の **先頭アンダースコア
    # 別名**。`\b(checks_\w+)` だと `_` が単語文字ゆえ `_checks_X` の先頭に境界が無く 54 件中 1 件しか
    # 拾えない (本 Check の初版で実際に踏んだ)。行頭からの形で拾い、綴りの揺れを想定に入れる。
    _called431 = {n + ".py" for n in re.findall(r"^\s*_?(checks_\w+)\.run\(_ctx\)", _self431, re.M)}
    _diff431 = []
    if _onfs431 - _listed431:
        _diff431.append(f"実在するが CHECK_SOURCE_FILES 未登録 (自己整合 45/70/105 の集約対象外): {sorted(_onfs431 - _listed431)}")
    if _listed431 - _called431:
        _diff431.append(f"登録済みだが run(_ctx) されない (総数に数えられるのに一度も実行されない): {sorted(_listed431 - _called431)}")
    if _called431 - _listed431:
        _diff431.append(f"run(_ctx) されるが未登録: {sorted(_called431 - _listed431)}")
    if _listed431 - _onfs431:
        _diff431.append(f"登録済みだがファイルが無い: {sorted(_listed431 - _onfs431)}")
    check(
        bool(_onfs431) and not _diff431,
        f"Check 431: check module registration bijection ({len(_onfs431)} on disk = "
        f"{len(_listed431)} registered = {len(_called431)} invoked)",
        ("Check 431: Check モジュールの 実在/登録/実行 がずれている: " + " / ".join(_diff431) + " — "
         "新 module を切り出したら 3 箇所すべて (ファイル作成 / CHECK_SOURCE_FILES 追加 / "
         "`import checks_X as _checks_X` + `_checks_X.run(_ctx)`) を同じ commit で揃えよ"
         if _diff431 else
         "Check 431: checks_*.py が 1 件も見つからない (配置の変更を確認せよ)"),
        blocking=True,
    )
