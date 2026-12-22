"""
checks_governance_sync.py — AIO / AI2AI / llms freshness & session-record governance sync checks
(extracted from check_repository_consistency.py — check.py split track・category "governance sync").

Contiguous cluster of Checks 21-27: llms alias Last-Updated sync (21), AI2AI Session Record ordering
(22), workflow/dependabot YAML syntax (23), llms-full freshness vs AI2AI (24), aio-monitoring-log
evidence_policy key (25), AI2AI-archive max session record == manifest role (26), llms-full no stale
C1-C6 in current-description (27). Each Check reads its own target files directly; no global-content
or cross-section var coupling.

Self-integrity: aggregated by _aggregate_check_numbers() via CHECK_SOURCE_FILES (Checks 45/70/105
span this file). run(ctx) receives shared check()/ROOT/read/extract by reference (exec 不使用).

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  21. llms alias files Last-Updated are in sync
  22. AI2AI.md Session Record headers are in ascending order
  23. .github/workflows/*.yml and dependabot.yml parse without YAML syntax errors
  24. llms-full.txt Last-Updated is within 7 days of AI2AI.md and >= v75-v78 floor
  25. aio-monitoring-log.json has an evidence_policy key (attempt_log_only honesty)
  26. AIO 層の Session Record archive 宣言 ⟺ 実体 (双方向): 26a 登録済み entry の role が
       宣言する範囲 ⟺ その file の実 Session Record の min/max、26b **disk 上の archive file が
       すべて manifest に登録されていること**。旧実装は `AI2AI-archive.md` 1 file 決め打ちで
       role を `#1-#N` 固定形で parse しており、その決め打ちが実 drift を生んだ —— archive は
       実際には 3 file (#1-#4 / #5-#14 / #15-#19) なのに登録は真ん中の 1 file だけで、
       **AI クローラから見ると証跡が #14 で途切れ、実体が #29 まである proof-of-work の
       3 分の 1 以上が discovery 層から欠落**していた (2026-08-23 に双方向へ一般化して是正)
  27. llms-full.txt has no stale C1–C6 in current-constraint context (should be C1–C7)
  441. ACD ライセンス本文の構造整合と配線 (2026-11-08 から 441a〜d も全ての版と現在の草案を読む。
       凍結した 1.0 だけを読んでいて、動く唯一の本文である草案を見ていなかった): 独自ライセンス
       `LICENSES/ACD-1.0.txt` (Autonomous Commons Dedication 1.0) を起点に、これを
       SPDX License List / OSI License Review へ提出する計画がある。SPDX の inclusion
       principles は「テキストが確定していること」と「収録後に steward が改変しないこと」を
       definitive requirement に置くため、**本文は壊れてはならない成果物**である。しかも
       ライセンス本文の欠陥は **CI のどの層にも出ない** —— behavior e2e もサイトも lint も
       ライセンスを読まないので、壊れても全部緑のまま提出まで到達しうる。
       実際 2026-08-23 の起草中に、条項を 1 つ挿入しただけで (a) §15.3 が重複し
       (b) 相互参照 (§12.5 → severability) が別条項を指し (c) §9.4 に "You must not say" と
       いう義務語が混入した —— **いずれも目視では見落とし、機械検査だけが捕捉した**。
       4 面を BLOCKING で強制する:
         441a: 条項番号が重複せず、各節内で 1 から連番であること。
         441b: 本文中の "Section N.M" 相互参照がすべて実在する条項へ解決すること。
         441c: §1 で定義した用語がすべて本文で使用されていること (未使用の定義は
               起草途中の残骸か、削除し忘れた条項の痕跡)。
         441d: "You must / You shall / You may not / provided that / on condition" 等の
               **利用者への義務語が本文に無い**こと。ACD-1.0 §10.1 は「利用者に一切の条件を
               課さない」と宣言しており、義務語の混入は**宣言と本文の自己矛盾**になる
               (このライセンスの中核主張がまさにそこなので、他のどの drift より重い)。
         441e: `LICENSE` が `SPDX-License-Identifier: LicenseRef-ACD-<版>` を宣言し、全文ファイルの
               path を実際に参照していること (**存在 ≠ 配線** —— 全文があっても LICENSE が
               指していなければ、受領者はどの条項に従うのか判定できない)。
       441f = 本文が**純 ASCII** であること (あらゆる符号化のファイルへ埋め込まれる資産なので、非 ASCII 1 文字で latin-1 系の環境が mojibake になり byte 比較にも正規化の議論が要る)。441g = 本文に**プロジェクト固有の要素が無い**こと —— 1.0〜1.4 は §16.3 が条文で「いかなるプロジェクトにも固有ではない」と主張していた。1.5 から先はその文が無い（1.5-18 が外した）ので、OSI の承認基準の *"reusable ... without changing the terms"* と OSD 8 の行を支えるのは、この Check が守る構造（固有名・URL・置換テキスト・採用した素材を指す指示語が条文に無い）そのものである。SPDX の inclusion principles も同じことを要件にする。

  447. **制約を「列挙する」機械可読面が正典の C1–C7 名を使うこと (BLOCKING)**:
       `.well-known/mcp.json` の `audit_architecture_constraints` prompt は、エージェントが
       展開して「このコードは制約に準拠しているか」を評価するためのテンプレート。そこに並ぶ
       制約名が正典とずれていると、**エージェントは存在しない制約を監査する**。
       実測 (2026-08-23): 「C1–C7: Vanilla JS / IIFE / ErrorBoundary / External Framework
       Independent / App Logic External Library Independent 等」と書かれており、後ろ 2 つは
       **正典に存在しない名前**、しかも **C5 (Human Writes Zero Code) / C6 (AIO Integrity) /
       C7 (KARTE CDN SRI Non-Application) —— このリポジトリを最も特徴づける 3 つが完全に欠落**
       していた。原因は履歴に残っている: 「mcp.json audit_architecture_constraints description
       updated C1–C6 → C1–C7」—— **範囲の表記だけ更新して列挙の中身を更新しなかった**。
       **射程は「列挙を名乗る面」に限る。** `llms-full.txt` の「C1–C7 に違反する構文を拒否せよ」
       のような**参照**や、index.html / README.md の `Architecture-Keywords:`
       (アーキテクチャの説明であって制約の列挙ではない) は正当なので対象外 ——
       広げると**正しい記述を RED にする**。正典名は AI2AI.md の C1–C7 表から**導出**する。
  436. 規範層 (docs/architecture/) に「オーナー裁可待ち」型の defer 理由が残らない: canon
       (AI2AI.md STEP 3 / CLAUDE.md §7) は 2026-08-18 に「**オーナー裁可が要る項目なんか一切
       無い**」「C5 は『人間がコードを書かない』の意であって設計判断を defer する根拠ではない」
       「**「裁可待ち」という作業カテゴリは存在しない**」と明記した。しかし canon を直しても、
       **その canon を根拠に書かれた下流の規範文書は自動では直らない**。実際 2026-08-20 の
       棚卸しで research-application-policy.md が「適用条件: オーナーが配色変更を裁可した時」
       を現行ガイダンスとして保持しており、しかもその項目は既に #1158 で解決済みだった ——
       読み手は**否定された規則を持ち帰る**。scope を `docs/architecture/` (規範層) に限るのは、
       `docs/incident-artifacts/` が**性質上の歴史記録**で、そこへ注記を強制すると履歴を
       濁す圧力になるため (#977 の「書き換えれば履歴を偽る」判断と同じ線引き)。
       否定・超越を明示する行 (SUPERSEDED / 否定された / 存在しない 等) は違反にしない。 (BLOCKING)
       **436b** = 同じ invariant の姉妹面: **規範層がオーナーの発話を「指示」「命令」と書かないこと**。canon (Check 102g) は principle が AI2AI.md に*在ること*しか見ておらず、**我々自身の散文がそれに反していても無検査だった**。実測 2026-09-13 で 4 件、**うち 2 件は router の、principle を述べている当の節の数行下**。**行単位の否定検出は使えない** (§7 の bullet は 1 行 14,000 字超) ので**行内 60 字の窓**で見る。**2026-09-17 に射程へ `LICENSES/` (rounds/ を除く) を足した** —— この Check を持ちながら同じ日に AI 自身がドシエで違反を書いた。否定形は窓では拾えないので**一致直後 16 字に直接ぶら下がる否定だけ**を例外にする (窓へ「ない」を足すと無関係な語が違反を打ち消す)。
  450. Tracked text files carry no stray non-Japanese script (Cyrillic / Hangul / Arabic / Thai /
       Devanagari / Hebrew): an LLM writing Japanese can emit a homoglyph-adjacent character from
       another script mid-word, producing text that *looks* almost right but is corrupt — and no
       layer sees it (spell-check does not run, lint reads only JS, and prose is not compared to
       anything). Real example found 2026-08-23: in the Japanese word for "authoritative text",
       the leading three characters had been replaced by Cyrillic while the trailing katakana
       survived; it had lived on in `repository-maintainability-map.md` (normative layer,
       describing C6) and in a decision record. Greek is deliberately NOT flagged — it is legitimate in mathematical
       and scientific prose. The pattern is written with escape sequences so this file does not
       match itself, and for the same reason the description cannot quote an instance.
       Measured across 573 tracked text files: zero false positives. (BLOCKING)
"""
import re
from _lib_applied_license import applied_acd_match, applied_tag_regressions
import json
import subprocess
import datetime as _dt461

from _lib_draft_markers import NOTICE_LEAD, clause_by_lead


def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check
    read = ctx.read
    extract = ctx.extract
    warnings = ctx.warnings

    # ── 21. llms alias files Last-Updated sync ───────────────────────────────────
    llms_date_pattern = r"Last-Updated: ([0-9-]+)"
    llms_check_paths = ["llms.txt", ".well-known/llms.txt", "llms_well-known.txt", ".well-known/llms_well-known.txt"]
    llms_dates = {}
    for p in llms_check_paths:
        fpath = ROOT / p
        if fpath.exists():
            d = extract(llms_date_pattern, fpath.read_text(encoding="utf-8"))
            if d:
                llms_dates[p] = d
    if len(set(llms_dates.values())) > 1:
        check(
            False,
            "llms alias files Last-Updated are in sync",
            f"Check 21: llms alias files Last-Updated mismatch: {llms_dates}",
        )
    else:
        d = list(llms_dates.values())[0] if llms_dates else "N/A"
        print(f"OK: llms alias files Last-Updated are in sync ({d})")

    # ── 22. AI2AI.md Session Record order: no #10 before #9 ──────────────────────
    ai2ai_text = read("AI2AI.md")
    import re as _re
    header_records = _re.findall(r'^## \[HANDOFF\] Session Record #(\d+)', ai2ai_text, _re.MULTILINE)
    record_nums = [int(n) for n in header_records]
    # 1 ずつ増えること (2026-11-12・監査 #188): <= だったので、#34 を #33 に打ち直すと「#33 が 2 つ・#34 が無い」まま
    #   昇順として通った。古い記録は先頭から archive へ移すので、残る番号は連続する
    order_ok = len(record_nums) == 0 or all(record_nums[i] + 1 == record_nums[i+1] for i in range(len(record_nums)-1))
    check(
        order_ok,
        f"Check 22: AI2AI.md Session Record headers are consecutive and ascending: {record_nums}",
        f"Check 22: AI2AI.md Session Record headers are not consecutive (重複か抜けか逆順): {record_nums}",
    )

    # ── 23. YAML syntax: .github/workflows/*.yml and dependabot.yml ───────────────
    try:
        import yaml as _yaml
        yaml_targets = list((ROOT / ".github" / "workflows").glob("*.yml"))
        dep_yml = ROOT / ".github" / "dependabot.yml"
        if dep_yml.exists():
            yaml_targets.append(dep_yml)
        yaml_errors = []
        for ypath in sorted(yaml_targets):
            try:
                _yaml.safe_load(ypath.read_text(encoding="utf-8"))
            except Exception as ye:
                yaml_errors.append(f"{ypath.name}: {ye}")
        check(
            len(yaml_errors) == 0,
            f"All GitHub Actions YAML files parse successfully ({len(yaml_targets)} files)",
            "Check 23: YAML parse errors: " + "; ".join(yaml_errors),
        )
    except ImportError:
        # [FIX 2026-10-13] CI では skip せず RED にする。mutation-probe の consistency job は
        #   setup-python の素の 3.12 (PyYAML 無し) で走っていたため、ここが WARNING で通過し
        #   Check 23 の mutation が 2026-10-05 / 10-12 の 2 週連続で SURVIVED した (run 38224080131)。
        #   PR ゲートは runner 同梱の python3 (python3-yaml あり) なので気付けなかった。
        #   道具が欠けたら検査を黙って飛ばす経路は、CI では許さない。
        import os as _os23
        if _os23.environ.get("CI"):
            check(False, "", "Check 23: PyYAML not available in CI — YAML syntax check cannot run (install pyyaml in this job)")
        else:
            print("WARNING: PyYAML not available — YAML syntax check skipped")
            warnings.append("PyYAML not available — YAML syntax check skipped")

    # ── 24. P1-01: llms-full.txt Last-Updated freshness vs AI2AI.md ──────────────
    import re as _re2, datetime as _dt
    ai2ai_lu_m = _re2.search(r'^Last-Updated\s*:\s*([0-9-]+)', read("AI2AI.md"), _re2.MULTILINE)
    llms_full_lu_m = _re2.search(r'^## Last-Updated\n+(\d{4}-\d{2}-\d{2})', read("llms-full.txt"), _re2.MULTILINE | _re2.DOTALL)
    # also check header line
    llms_full_header_m = _re2.search(r'Last-Updated:\*\*\s*([0-9-]+)', read("llms-full.txt"))
    if ai2ai_lu_m and llms_full_lu_m:
        ai2ai_date = _dt.date.fromisoformat(ai2ai_lu_m.group(1))
        llms_full_date = _dt.date.fromisoformat(llms_full_lu_m.group(1))
        diff_days = abs((ai2ai_date - llms_full_date).days)
        check(
            diff_days <= 7,
            f"llms-full.txt Last-Updated ({llms_full_date}) is within 7 days of AI2AI.md Last-Updated ({ai2ai_date})",
            f"Check 24: llms-full.txt Last-Updated ({llms_full_date}) differs from AI2AI.md Last-Updated ({ai2ai_date}) by {diff_days} days (>7)"
        )
        # 冒頭の **Last-Updated:** (読み手が最初に会う日付) も同じ日であること。取り出して使っていなかった (2026-11-08)
        check(
            bool(llms_full_header_m) and llms_full_header_m.group(1) == llms_full_lu_m.group(1),
            f"Check 24: llms-full.txt の冒頭の Last-Updated と ## Last-Updated の節が同じ日 ({llms_full_lu_m.group(1)})",
            f"Check 24: llms-full.txt の冒頭の Last-Updated ({llms_full_header_m and llms_full_header_m.group(1)}) が "
            f"## Last-Updated の節 ({llms_full_lu_m.group(1)}) と違う —— 読み手が最初に会う日付が古いまま残る",
        )
        llms_full_text = read("llms-full.txt")
        has_maintenance = any(f"v{n}" in llms_full_text for n in ["75", "76", "77", "78"])
        if has_maintenance:
            check(
                llms_full_date >= _dt.date(2026, 5, 28),
                f"llms-full.txt Last-Updated ({llms_full_date}) >= 2026-05-28 (v75-v78 content detected)",
                f"Check 24: llms-full.txt Last-Updated ({llms_full_date}) is stale: v75-v78 content detected but date < 2026-05-28"
            )
    else:
        # 見出しの段を変えると日付が読めず、7 日の比較ごと warning へ落ちていた (2026-11-08)
        check(False, "", "Check 24: AI2AI.md か llms-full.txt の Last-Updated が読めない —— 形を変えたならこの Check を直す")

    # ── 25. P1-04: aio-monitoring-log.json evidence_policy key ──────────────────
    aio_log_path = ROOT / "docs" / "evidence" / "aio-monitoring-log.json"
    if aio_log_path.exists():
        try:
            aio_log = json.loads(aio_log_path.read_text(encoding="utf-8"))
            check(
                "evidence_policy" in aio_log,
                "aio-monitoring-log.json: evidence_policy key present",
                "Check 25: aio-monitoring-log.json: evidence_policy key missing — add to clarify attempt_log_only status"
            )
            # 宣言の値を同じ file の run から導く (2026-11-08・Check の監査 #191): key の在否しか見ず、
            #   confirmed_citation_events を捏造しても、実際に引用が観測されて 0 のままでも緑だった。
            #   引用 = status が ok で cited が true の結果。0 件のときだけ attempt_log_only と名乗れる
            _pol25 = aio_log.get("evidence_policy") or {}
            _cited25 = sum(1 for _r in aio_log.get("runs", []) for _q in _r.get("queries", [])
                           for _v in (_q.get("results") or {}).values()
                           if isinstance(_v, dict) and _v.get("status") == "ok" and _v.get("cited") is True)
            check(
                _pol25.get("confirmed_citation_events") == _cited25
                and (_pol25.get("current_status") == "attempt_log_only") == (_cited25 == 0),
                f"Check 25: evidence_policy の宣言が run の記録から導いた値と一致 (確認された引用 {_cited25} 件)",
                (f"Check 25: evidence_policy の宣言 {_pol25} が run の記録と合わない (status ok かつ cited の結果 {_cited25} 件)。"
                 "引用の件数は捏造しない。観測されたら宣言を同じ commit で直す"),
            )
        except Exception as _e:
            check(False, "", f"Check 25: aio-monitoring-log.json を読めない ({_e}) —— 黙って warning に落とさない")
    else:
        check(False, "", "Check 25: docs/evidence/aio-monitoring-log.json が無い —— 黙って warning に落とさない")

    # ── 26. AIO 層の Session Record archive 宣言 ⟺ 実体 (双方向・BLOCKING) ────────
    # 旧実装は **`AI2AI-archive.md` 1 file 決め打ち**で、role を `#1-#(\d+)` という固定形で
    # parse し「最大番号だけ」を突き合わせていた。この決め打ちがまさに実 drift を生んだ:
    # archive は実際には 3 file に分かれている (#1-#4 / #5-#14 / #15-#19) のに、
    # **manifest に登録されていたのは真ん中の 1 file だけ**で、しかもその role は自分が
    # 持たない #1-#4 まで含むと主張していた。結果、AI クローラから見ると **proof-of-work の
    # 証跡が #14 で途切れ、実体が #29 まである証跡の 3 分の 1 以上が discovery 層から欠落**
    # していた —— AIO を最優先に据えたリポジトリで、中核資産が見えていなかった。
    # 「埋めるには C6 承認が要る」と記録して放置されていたが、承認は恒久的に与えられており
    # (AI2AI.md STEP 3)、これは待機項目ではなく **放置された実 drift** だった (2026-08-23 是正)。
    #
    # したがって決め打ちを捨て、**双方向**で機械強制する:
    #   26a: 登録済みの各 archive entry の role が宣言する範囲 ⟺ その file の実 Session Record
    #        の min/max (宣言 ⟹ 実体)
    #   26b: disk 上に存在する archive file がすべて manifest に登録されていること
    #        (実体 ⟹ 宣言。**今回の欠落を捕捉する方向**で、旧実装に無かったのはこちら)
    import re as _re26
    _sess_dir26 = ROOT / "docs" / "session-records"
    _manifest26 = ROOT / ".well-known" / "aio-manifest.json"
    if _sess_dir26.is_dir() and _manifest26.exists():
        try:
            _mj26 = json.loads(_manifest26.read_text(encoding="utf-8"))
            _reg26 = {}
            for _e26 in _mj26.get("supporting_evidence", []):
                _p26 = _e26.get("path", "")
                if "session-records/AI2AI-archive" in _p26:
                    _reg26[_p26] = _e26.get("role", "")

            def _range26(_path):
                _n = [int(_x) for _x in _re26.findall(
                    r"\[HANDOFF\] Session Record #(\d+)", _path.read_text(encoding="utf-8"))]
                return (min(_n), max(_n)) if _n else None

            # 26a — 宣言 ⟹ 実体
            _bad26 = []
            for _p26, _role26 in sorted(_reg26.items()):
                _f26 = ROOT / _p26
                if not _f26.exists():
                    _bad26.append(f"{_p26}: 登録されているが file が無い")
                    continue
                _act26 = _range26(_f26)
                _m26 = _re26.search(r"#(\d+)-#(\d+)", _role26)
                if not _act26:
                    _bad26.append(f"{_p26}: Session Record が 1 件も無い")
                elif not _m26:
                    _bad26.append(f"{_p26}: role が '#lo-#hi' 形式で範囲を宣言していない")
                elif (int(_m26.group(1)), int(_m26.group(2))) != _act26:
                    _bad26.append(
                        f"{_p26}: role は #{_m26.group(1)}-#{_m26.group(2)} と宣言するが実体は "
                        f"#{_act26[0]}-#{_act26[1]}")
                if _act26:
                    # 範囲の中抜けと重複も見る (2026-11-08: 両端しか比べず、#22 が消えても #15-#30 のままだった)
                    _all26 = [int(_x) for _x in _re26.findall(r"\[HANDOFF\] Session Record #(\d+)", _f26.read_text(encoding="utf-8"))]
                    _gap26 = sorted(set(range(_act26[0], _act26[1] + 1)) - set(_all26))
                    _dup26 = sorted({_x for _x in _all26 if _all26.count(_x) > 1})
                    if _gap26 or _dup26:
                        _bad26.append(f"{_p26}: 範囲の中で欠けた Record {_gap26} / 重複 {_dup26}")
            check(
                _reg26 and not _bad26,
                f"Check 26a: AIO manifest の archive role {len(_reg26)} 件が実体の Session Record 範囲と一致",
                (f"Check 26a: manifest の archive 宣言が実体とずれている: {_bad26}。"
                 "archive を rotate したら manifest の role も同一 commit で更新し、"
                 "digest を再生成せよ (C6 の A2 派生値例外)"),
                blocking=True,
            )

            # 26b — 実体 ⟹ 宣言 (今回の欠落を捕捉する方向)
            _on_disk26 = sorted(
                str(_f.relative_to(ROOT)) for _f in _sess_dir26.glob("AI2AI-archive*.md"))
            _unreg26 = [_p for _p in _on_disk26 if _p not in _reg26]
            check(
                not _unreg26,
                f"Check 26b: disk 上の archive {len(_on_disk26)} file がすべて AIO manifest に登録済",
                (f"Check 26b: AIO 層に登録されていない archive がある: {_unreg26}。"
                 "**登録漏れは AI クローラから見て proof-of-work の証跡が途切れることを意味する** —— "
                 "実際 2026-08-23 まで 3 file 中 2 file が未登録で、証跡が #14 で途切れて見えていた。"
                 "aio-manifest.json の supporting_evidence へ追加し digest を再生成せよ"),
                blocking=True,
            )
        except Exception as _e26:
            check(False, "", f"Check 26: archive 宣言の検証に失敗: {_e26}", blocking=True)
    else:
        check(False, "", "Check 26: docs/session-records/ または aio-manifest.json が無い", blocking=True)

    # ── 27. P1-03: llms-full.txt has no stale C1–C6 in current-description context
    llms_full_path = ROOT / "llms-full.txt"
    if llms_full_path.exists():
        lf_text = llms_full_path.read_text(encoding="utf-8")
        # Stale C1–C6 patterns that should now read C1–C7 (current constraint envelope)
        # 範囲の記号を問わず読む (2026-11-08: en dash の 2 文字列しか探さず、`C1-C6` や `C1〜C6` を素通りしていた)
        found_stale = [m.group(0) for m in re.finditer(
            r"violates C1\s*[\u2013\u2014\-\u301c~]\s*C6|C1\s*[\u2013\u2014\-\u301c~]\s*C6 constraint envelope", lf_text)]
        check(
            len(found_stale) == 0,
            "llms-full.txt: no stale C1\u2013C6 in current-constraint context",
            f"Check 27: llms-full.txt: stale C1\u2013C6 found (should be C1\u2013C7): {found_stale}",
        )
    else:
        # 対象が無いのに黙って skip しない (2026-11-02): 改名・移動を正しく済ませると他の Check は全部緑のまま、
        # ここだけが OK も ERROR も出さずに消える (460 / 469 で踏んだ形)。
        check(False, "Check 27: 対象ファイル",
              f"Check 27: 検査対象 {llms_full_path.relative_to(ROOT).as_posix()} が無い —— 改名・移動したならこの Check の参照先を直す (黙って skip しない)")

    # ── 436. 規範層に「オーナー裁可待ち」型の defer 理由を残さない (BLOCKING) ────────
    # canon を直しても、その canon を根拠に書かれた**下流の規範文書は自動では直らない**。
    # 2026-08-20 の棚卸しで research-application-policy.md が「適用条件: オーナーが配色変更を
    # 裁可した時」を現行ガイダンスとして保持しており、しかもその項目は #1158 で解決済みだった。
    # 歴史記録 (docs/incident-artifacts/) は対象外 —— そこへ注記を強制すると履歴を濁す。
    # 検出語は**同じ意味の別綴り**まで列挙する。2026-08-23 の実測で、旧リストは "要承認" は見るのに
    # "承認必要" / "承認必須" / "承認なしに" という**このリポジトリで実際に使われていた日本語表現**を
    # 一つも見ていなかった (「静的 Check は自分が見ている綴りしか見ていない」class)。
    _DEFER436 = ("裁可待ち", "裁可した時", "裁可を待", "C5（人間）の領域", "C5 (人間) の領域",
                 "要承認", "要オーケストレーター承認",
                 "承認必要", "承認必須", "承認が必要", "承認なしに", "承認なしで",
                 "承認を待", "承認の有無", "承認下では",
                 "orchestrator approval", "explicit written approval", "approval required",
                 "requires approval", "without approval",
                 # 2026-11-03: "orchestrator" を主語にした綴り。runbook と mirror 5 枚に「要 orchestrator OK」
                 # 「orchestrator 承認領域」が残っていた —— 英語の approval でも日本語の 承認 単体でもないので素通りした。
                 "orchestrator 承認", "orchestrator の承認", "orchestrator の ok", "orchestrator ok", "要 orchestrator",
                 # 同日 2 巡目: 修飾語を挟む綴り (書面承認 / 明示承認) と「確認推奨」「判断で」の形。
                 "書面承認", "明示承認", "orchestrator 確認", "orchestrator 判断", "orchestrator-authorized",
                 # canon 本体 (AI2AI.md STEP 6) が "written confirmation" の綴りで実行前の人間確認を求め続けていた。
                 "written confirmation", "human confirmation required", "explicit confirmation",
                 # 3 巡目 (2026-11-03): 綴りの列挙ではなく射程内の「承認/裁可/許可」全 1,020 箇所を読んで見つけた形。
                 "裁可のもと", "承認時のみ", "レビューが必須", "裁可した場合", "人間の裁可",
                 "c5 defer", "c5＝配色", "c5 (人間の領域)",
                 # 4 巡目 (2026-11-12・監査 #195): 承認待ち / 承認後 / 裁可を要 / 指示が必要 / sign-off が無かった
                 "承認待ち", "裁可を要", "指示が必要", "sign-off")   # 承認後 は OSI の手続きの記述 (承認後の扱い) に当たるので入れない
    _OK436 = ("SUPERSEDED", "否定された", "存在しない", "読み違い", "解決済み", "誤りだった",
              "承認ゲートではない", "承認待ちではない", "是正", "standing approval", "撤回")

    # ── 436b: **オーナーの発話を「指示」「命令」と書かない** (同じ Check の姉妹面) ─────────
    # canon (Check 102g) は「人間の発話は『指示』ではなく『依頼』(Request, not command)」を
    # 強制するが、**それは AI2AI.md に principle が*在ること*しか見ていない。**
    # 我々自身の散文がその principle に反していても、どの層も見ていなかった。
    # 実測 (2026-09-13): 規範層 204 file で **3 件** ——うち 2 件は **router `CLAUDE.md` §7 の中**で、
    # **principle を述べている当の節の数行下**にあった (「オーナー指示「…全振り」」/「オーナー
    # 「止めるな」指示」)。3 件目は research-application-policy.md の見出し
    # 「三つの禁止事項 (オーナー明示・強い指示)」で、**canon に二重に反していた** ——
    # オーナーは「禁止事項 0」と明言しており、かつ指示を出さない。
    # **害は「言葉遣いが不正確」ではない**: cold-start の AI はここを読んで
    # 「人間が課した制限がある」と理解し、**実在しない制限のもとで動く** (§7 が名指しする最大の逸脱)。
    #
    # **行単位で否定語を探してはならない。** `CLAUDE.md` の §7 は 1 行が **14,000 字超**で、
    # 同じ行の無関係な「依頼」が本物の違反を打ち消す (**実測で確認済み**)。
    # これは本日 Check 458b で踏んだ罠と同型なので、**前後 60 字の窓**で判定する。
    # 例外: canon の唯一の directive である「停止指示」/ principle を述べる・否定する文脈。
    # 同じ人の別の呼び名も見る (2026-11-12・監査 #196): オーケストレーター / orchestrator / 横井雄太 / steward と英語の instruction
    _CMD436 = re.compile(r"(オーナー|owner|本人|人間|オーケストレーター|orchestrator|横井雄太|steward)[^。\n]{0,14}(指示|命令|指令)"
                         r"|\b(?:owner|orchestrator|steward)'s (?:instruction|order|command)", re.I)
    _CMD_OK436 = ("依頼", "ではなく", "ではない", "お願い", "停止",
                  "Request, not command", "読み替え", "102g", "禁じ")


    # 走査対象 = 規範層。docs/architecture/ に加え、**最も規範的な canon と router そのもの**を含める。
    # 2026-08-23 に射程を広げた理由: 旧 scope は docs/architecture/ だけを見ており、canon (AI2AI.md) と
    # router (CLAUDE.md) は**射程外だった**。つまり「規範層から裁可待ち文言を排除する」Check が、
    # 規範の中心を一度も見ていなかった。実測で見落としが 1 件出た —— AI2AI.md の
    # **KERNEL Handoff prompt テンプレート**の中に C6 が
    # "immutable without explicit orchestrator approval" と書かれており、**他の AI エージェントへ
    # 制約として能動的に配信され続けていた**（受け取った側は否定された規則を持ち帰る）。
    _NORMATIVE436 = [ROOT / "AI2AI.md", ROOT / "CLAUDE.md", ROOT / ".claude" / "CLAUDE.md",
                     ROOT / "CONTRIBUTING.md", ROOT / "LICENSE", ROOT / "README.md",
                     ROOT / "Claude2Claude.md", ROOT / "CODEOWNERS",
                     # 2026-11-12 (監査 #207): 同じ層の対の文書と、配置の正本・セキュリティ・.claude の入口
                     ROOT / "ChatGPT2ChatGPT.md", ROOT / "docs" / "README.md", ROOT / "SECURITY.md",
                     ROOT / ".claude" / "README.md"]
    # `.claude/` の agent 定義 / slash command / skill は**エージェントの挙動を実際に駆動する層**で、
    # 規範文書より直接的に効く。2026-08-23 の実測で `.claude/agents/aio-guardian.md` が
    # 「Orchestrator approval recorded? … If not, REFUSE.」と指示しており、AIO 編集を通すたびに
    # **canon が存在しないと明記した「裁可待ち」を再生産していた**。旧 scope はここを一度も見ていない。
    _AGENTIC436 = (sorted((ROOT / ".claude" / "agents").glob("*.md"))
                   + sorted((ROOT / ".claude" / "commands").glob("*.md"))
                   + sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md")))
    # `docs/files/` の mirror doc も規範として読まれる (「この file を編集するとき何を満たすか」を
    # 述べる面)。2026-08-23 に手作業で 9 枚を掃引したが、**綴りを 3 つ見落として 4 枚が残った** ——
    # per-instance の掃引では閉じない class だと実測で判ったので構造封じへ昇華する。
    # ただし**歴史記録の mirror は対象外**: incident-artifacts / session-records は過去を記述する
    # ものなので、超越注記を強制すると履歴を濁す (本 Check が既に採っている線引きの mirror 面)。
    _MIRROR_HIST436 = ("docs/files/docs/incident-artifacts/", "docs/files/docs/session-records/")
    _mirror436 = [
        _f for _f in sorted((ROOT / "docs" / "files").rglob("*.md"))
        if not str(_f.relative_to(ROOT)).startswith(_MIRROR_HIST436)
    ]
    _files436 = (sorted((ROOT / "docs" / "architecture").glob("*.md"))
                 + [_f for _f in _NORMATIVE436 if _f.exists()] + _AGENTIC436 + _mirror436)

    def _normative_lines436(_path):
        """歴史記録を除いた規範部分だけを (行番号, 行) で返す。

        歴史記録へ超越注記を強制すると履歴を濁すので対象外にする (#977 と同じ線引き)。
        除外するのは 2 種類だけで、いずれも**構造で判別できる**ものに限る:
          - AI2AI.md の `## Session Record Archive` 以降 (過去 Session の記録)
          - CLAUDE.md §7 の run 記録 bullet (`- **「終わりなき改善」…run (…)。**` 形式の 1 行)
        判別できない「たぶん歴史」を除外し始めると Check が骨抜きになるので広げないこと。
        """
        _out, _hist = [], False
        for _n, _line in enumerate(_path.read_text(encoding="utf-8").splitlines(), 1):
            if _path.name == "AI2AI.md" and _line.startswith("## Session Record Archive"):
                _hist = True
            if _hist:
                continue
            # CLAUDE.md §7 の run 記録 bullet だけを除く (2026-11-12・監査 #206: 旧版は全 file で行頭を見ていた。
            #   CLAUDE.md の該当 bullet は archive へ移って 0 件なので、他の file でこの行頭の文を逃がしていただけだった)
            if _path.name == "CLAUDE.md" and _path.parent == ROOT and _line.startswith("- **「終わりなき改善」"):
                continue
            _out.append((_n, _line))
        return _out

    # **436 は行単位、436b は行内 60 字の窓 —— 意図的に違う（2026-09-13 に測って決めた）。**
    # 436b を窓にしたのは §7 の bullet (1 行 14,000 字超) で**無関係な「依頼」が違反を打ち消す**から。
    # **同じ理屈で 436 も窓にすべきか**を実測したところ、**新たに 14 件が上がり、14 件すべてが正当**
    # だった —— 内訳は (a) **本 Check 自身を説明する文**（map の行 / runbook の行 / §7 の解説）で、
    # **禁止語を定義のために列挙している**、(b) 行頭に `【SUPERSEDED・当時の記述】` を置いた
    # 歴史ブロック。**したがって 436 を窓にすると誤検出しか増えない。**
    # **差は例外マーカーの置かれ方にある**: 436 の例外語 (SUPERSEDED / 解決済み / 撤回) は
    # **行頭に置かれるブロック標識**で、436b の例外語 (依頼) は**文中に偶然現れる普通の語**である。
    # **既知の残存弱点（実測で今は空）**: 巨大な行が無関係な箇所に例外語を持ち、同じ行の別の場所に
    # 本物の違反がある場合、436 はそれを見逃す。**現在の内容では 0 件**なので窓化しない
    # （**見落としではなく測ったうえでの判断である**）。
    # 照合は **case-insensitive**。2026-08-23 の非 vacuity 検証で、scope 拡張の動機そのもの
    # (`.claude/agents/aio-guardian.md` の "**Orchestrator approval recorded?** … REFUSE") が
    # **先頭大文字ゆえに素通り**した —— scope は届いていたのに照合が届いていなかった。
    _viol436 = []
    _defer_lo436 = [_p.lower() for _p in _DEFER436]   # 行ごとに lower() し直さない (2026-09-29)
    _ok_lo436 = [_o.lower() for _o in _OK436]
    for _f in _files436:
        for _n, _line in _normative_lines436(_f):
            _lo = _line.lower()
            if any(_p in _lo for _p in _defer_lo436) and not any(
                _o in _lo for _o in _ok_lo436
            ):
                _viol436.append(f"{_f.relative_to(ROOT)}:{_n}")
    # 436b: オーナーの発話を「指示」「命令」と書いていないこと。**窓は行内 60 字**で取る ——
    # 行単位で否定語を探すと、`CLAUDE.md` §7 の 14,000 字超の bullet では**同じ行の無関係な
    # 「依頼」が本物の違反を打ち消す**（実測で確認済み・Check 458b 初版と同型の罠）。
    # **2026-09-17: 436b の射程へ `LICENSES/` を足した。** 理由は per-instance で出た ——
    # この Check を持ちながら、**同じ日に AI 自身が `LICENSES/` の 2 file で違反を書いた**
    # (オーナーから届いた測り方を「という指示である」と記述し、オーナーが同日
    # 「思うだから、指示では無いよ」と否定した)。**`LICENSES/` は本リポジトリで最大の散文体で、
    # AI が能動的に書き、しかも外部の審査者が読む面**でありながら、436b は一度も見ていなかった。
    # **436 (裁可待ち文言) の射程は広げない** —— ドシエは OSI の手続きについて「承認が要る」と
    # 正しく述べる面であり、そこで承認語を禁じると**外部の事実の記述を潰す。**
    # `rounds/` は受領文の無改変保存なので除外する (そこで byte を変えることが規約違反)。
    _dossier436b = [
        _f for _f in sorted((ROOT / "LICENSES").rglob("*.md"))
        if "rounds/" not in _f.relative_to(ROOT).as_posix()
    ]
    # **否定形は窓の語リストでは拾えなかった。** 実測 (2026-09-17) で `LICENSES/` に 2 件上がり、
    # **2 件とも正しい記述**だった —— 「オーナーは指示を**出さない**」「人間は…逐条で指示
    # **してもいない**」。窓の例外語は「ではない」しか持っておらず、**否定の活用形に届かない。**
    # **「ない」を窓へ足すのは採らない**: 60 字窓のどこかに現れた無関係な「ない」が本物の違反を
    # 打ち消す (Check 458b 初版・436b 初版で 2 度踏んだ罠)。**否定は 指示/命令 に直接ぶら下がる
    # ときだけ例外とする** ——一致直後の 16 字だけを見る。
    _NEG436B = re.compile(
        r"^(?:を|は|も|等|など)*(?:出さ|出し|し|され|与え)(?:て(?:も)?(?:い)?)?(?:ない|ません|ず)"
        r"|^で(?:は)?(?:ない|なく)"
    )
    _viol436b = []
    for _f in _files436 + _dossier436b:
        for _n, _line in _normative_lines436(_f):
            for _m in _CMD436.finditer(_line):
                _win = _line[max(0, _m.start() - 60):_m.end() + 60]
                if any(_k in _win for _k in _CMD_OK436):
                    continue
                if _NEG436B.match(_line[_m.end():_m.end() + 16]):
                    continue
                _viol436b.append(f"{_f.relative_to(ROOT)}:{_n} ({_m.group(0)})")
    check(
        not _viol436b,
        "Check 436b: 規範層がオーナーの発話を「指示」「命令」と書いていない "
        "(canon: Request, not command)",
        (f"Check 436b: オーナーの発話が「指示」「命令」として書かれている: {_viol436b[:5]}。"
         "**オーナーは指示を出さない** —— 発話はすべて依頼の形をとる (Check 102g が canon 上の "
         "presence を強制する)。**害は言葉遣いではない**: cold-start の AI はここを読んで"
         "「人間が課した制限がある」と理解し、**実在しない制限のもとで動く** "
         "(§7 が名指しする最大の運用逸脱)。実測 2026-09-13: 3 件のうち 2 件は router `CLAUDE.md` §7 の"
         "**principle を述べている当の節の数行下**にあった。"
         "「停止」だけが canon 上の例外である"),
        blocking=True,
    )

    check(
        not _viol436,
        f"Check 436: 規範層 {len(_files436)} file (docs/architecture/ + canon/router/外部向け文書"
        f" + .claude/ の agent 定義/slash command/skill + docs/files/ mirror) に"
        f"「裁可待ち」型の defer 理由が無い",
        (f"Check 436: 規範層に canon が否定した defer 理由が残っている: {_viol436[:5]}。"
         "canon (AI2AI.md STEP 3 / CLAUDE.md §7) は「オーナー裁可が要る項目なんか一切無い」"
         "「C5 は『人間がコードを書かない』の意」「『裁可待ち』という作業カテゴリは存在しない」"
         "と明記している。規範文書に残ると**読み手が否定された規則を持ち帰る**。"
         "解決済みなら SUPERSEDED / 解決済み を、記録として残すなら『否定された』等を同じ行に"
         "書いて超越を明示せよ (歴史記録は対象外: docs/incident-artifacts/ 全体 とその mirror / docs/files/docs/session-records/ / AI2AI.md の Session Record Archive 以降 / CLAUDE.md §7 の run 記録 bullet)"),
        blocking=True,
    )

    # ── 441. ACD-1.0 ライセンス本文の構造整合と配線 (BLOCKING) ────────────────────
    # なぜ機械強制するか: ライセンス本文は **CI のどの層にも読まれない**。behavior e2e も
    # サイトも lint も consistency の他 Check も触らないので、壊れても全部緑のまま
    # SPDX / OSI 提出まで到達しうる。SPDX は「確定したテキスト」を収録要件に置くため、
    # 構造が壊れた本文の提出は却下に直結する。
    # 動機となった実例 (2026-08-23 起草中): 条項を 1 つ挿入しただけで §15.3 が重複し、
    # §12.5 の相互参照が別条項を指し、§9.4 に義務語が混入した。目視では 3 件とも
    # 見落としており、機械検査だけが捕捉した。
    import re as _re441
    # [FIX 2026-11-08] 441a〜d は凍結した 1.0 だけを読んでいた。凍結した本文は動かないので、
    #   壊れうるのは草案だけなのに、その草案を見ていなかった (監査で実測: 草案の "Section 11" を
    #   存在しない "Section 19" にしても、定義語を改名して未使用にしても exit 0)。441f / 441g と
    #   同じく全ての版を読む。pointer (確定済みの草案の置き場) は本文を持たないので除く。
    _proj441 = ROOT / "LICENSE"
    _texts441 = [_t for _t in sorted((ROOT / "LICENSES").glob("ACD-*.txt"))
                 if re.search(r"(?m)^1\. DEFINITIONS$", _t.read_text(encoding="utf-8", errors="replace"))]  # 本文を持つ版 (pointer は持たない)
    check(
        any(_t.name == "ACD-1.0.txt" for _t in _texts441),
        f"Check 441: ACD の本文 {len(_texts441)} 版 (凍結した版と草案) を読む",
        "Check 441: LICENSES/ACD-1.0.txt が消失している", blocking=True)
    _dupgap441, _unres441, _unused441, _hits441 = {}, {}, {}, {}
    _nref441 = 0
    for _t441 in _texts441:
        _src441 = _t441.read_text(encoding="utf-8")
        _src441 = _src441.split("\n" + "-" * 80 + "\n", 1)[-1]  # 区切り線の前 (草案の身分表示) は本文でない (2026-11-24: 行頭の "  1.4 in their" を条と読んだ)
        _nums441 = re.findall(r"^  (\d+\.\d+)\s", _src441, re.M)
        _tops441 = set(re.findall(r"^(\d+)\.\s+[A-Z]", _src441, re.M))
        _dup441 = sorted({_n for _n in _nums441 if _nums441.count(_n) > 1})
        _by441 = {}
        for _n in _nums441:
            _by441.setdefault(_n.split(".")[0], []).append(int(_n.split(".")[1]))
        _gap441 = {_k: _v for _k, _v in _by441.items() if _v != list(range(1, len(_v) + 1))}
        if _dup441 or _gap441:
            _dupgap441[_t441.name] = (_dup441, _gap441)
        _occ441 = re.findall(r"Sections? (\d+(?:\.\d+)?)", _src441)
        _nref441 += len(_occ441)
        _refs441 = set(_occ441) | set(re.findall(r"Sections \d+(?:\.\d+)? (?:to|and) (\d+(?:\.\d+)?)", _src441))
        _u441 = sorted(_r for _r in _refs441 if _r not in set(_nums441) and _r not in _tops441)
        if _u441:
            _unres441[_t441.name] = _u441
        _def441 = set(re.findall(r'^  1\.\d+\s+"([^"]+)"\s+means', _src441, re.M))
        # 第 2 節の見出しは版で違う (1.4 まで "SCOPE AND EFFECT")。見出しの語で切ると、変わった日に全文が本文になり未使用が見えない
        _parts441 = re.split(r"(?m)^2\. [A-Z]", _src441, maxsplit=1)
        _body441 = _parts441[1] if len(_parts441) == 2 else ""
        # 語は折り返しをまたぎ、定義は複数形で本文は単数形のことがある (1.5 の "Patent Claims" / "Patent\n Claim")
        _flat441 = " ".join(_body441.split())
        _un441 = sorted(_d for _d in _def441 if _d not in _flat441 and not re.search(r"\b" + re.escape(_d.removesuffix("s")) + r"\b", _flat441))
        if not _def441 or _un441:
            _unused441[_t441.name] = _un441 or ["定義が 1 つも読めない"]
        for _pt in (r"You must\b", r"You shall\b", r"You may not\b", r"You are required\b",
                    r"provided that\b", r"on condition\b", r"You agree\b"):
            for _line in _body441.splitlines():
                if re.search(_pt, _line):
                    _hits441.setdefault(_t441.name, []).append(f"{_pt}: {_line.strip()[:60]}")
    check(
        not _dupgap441,
        f"Check 441a: ACD の条項番号が {len(_texts441)} 版とも重複なし・節内連番",
        (f"Check 441a: ACD の条項番号が壊れている: {_dupgap441}。"
         "条項を挿入・削除したら同一 commit で以降を再採番し、相互参照 (441b) も追従させよ"),
        blocking=True,
    )
    check(
        not _unres441,
        f"Check 441b: ACD の相互参照 {_nref441} 箇所 ({len(_texts441)} 版) がすべて実在条項へ解決",
        (f"Check 441b: ACD の相互参照が解決しない: {_unres441}。"
         "再採番したら本文中の 'Section N.M' 参照も同一 commit で追従させよ "
         "(実例: 2026-08-23 に §12.5 が severability を指していたが、条項挿入で番号がずれ別条項を指した)"),
        blocking=True,
    )
    check(
        not _unused441,
        f"Check 441c: ACD の定義語が {len(_texts441)} 版ともすべて本文で使用されている",
        (f"Check 441c: ACD に本文で使われていない定義がある: {_unused441}。"
         "未使用の定義は起草途中の残骸か、削除した条項の痕跡 — どちらも提出前に解消せよ"),
        blocking=True,
    )
    check(
        not _hits441,
        f"Check 441d: ACD の {len(_texts441)} 版に利用者への義務語が無い (§10.1 の無条件宣言と整合)",
        (f"Check 441d: ACD に利用者への義務語が混入している: {dict(list(_hits441.items())[:2])}。"
         "§10.1 は『利用者に一切の条件・義務・制限を課さない』と宣言しており、"
         "義務語は**宣言と本文の自己矛盾**になる。起草者側の不作為義務として書き直すか "
         "(§5.2 の形)、Dedication の射程外である旨の記述へ改めよ (§11.3 の形)"),
        blocking=True,
    )

    # 441e — LICENSE が全文へ配線されているか (存在 ≠ 配線)
    if _proj441.exists():
        _psrc441 = _proj441.read_text(encoding="utf-8")
        # 2026-10-25: 適用する版を ACD-1.3 へ切り替えた。**1.0 決め打ちをやめ、LICENSE が宣言する
        # 識別子と `Full text:` の path が同じ版を指し、その全文が存在し凍結されていること**を見る
        # (版を切り替えるたびに Check を書き換える形だと、切り替えの日に配線の検査が黙って古い版を見る)。
        _mid441 = applied_acd_match(_psrc441)
        _mft441 = re.search(r"^Full text:\s*LICENSES/(ACD-\d+\.\d+)\.txt\s*$", _psrc441, re.M)
        _frz441 = (ROOT / "LICENSES" / "FROZEN.md")
        _frz_t441 = _frz441.read_text(encoding="utf-8") if _frz441.exists() else ""
        _wired441 = {
            "一意で適合する SPDX tag": bool(_mid441),
            "SPDX tag reader の正負対照": not applied_tag_regressions(),
            "full-text path": bool(_mft441) and (ROOT / "LICENSES" / f"{_mft441.group(1)}.txt").exists(),
            "identifier と path が同じ版": bool(_mid441 and _mft441 and _mid441.group(1) == _mft441.group(1)),
            "適用する版が凍結されている": bool(_mft441) and f"  LICENSES/{_mft441.group(1)}.txt" in _frz_t441,
        }
        _miss441 = [_k for _k, _v in _wired441.items() if not _v]
        check(
            not _miss441,
            "Check 441e: LICENSE が適用する版の識別子と全文 path を配線し、その版は凍結済み",
            (f"Check 441e: LICENSE の配線が欠けている: {_miss441}。"
             "全文ファイルが存在しても LICENSE がそれを指していなければ、受領者は"
             "どの条項に従うのか判定できない (#133/#134/#135 の silent-critical 配線 class の権利面)"),
            blocking=True,
        )

        # 441f — 本文が純 ASCII であること。
        # ライセンス本文は **あらゆる符号化のファイルへ埋め込まれる**ことを前提にした資産で、
        # 非 ASCII が 1 文字あるだけで latin-1 系の環境で mojibake になり、byte 比較にも
        # 正規化の議論が要る。2026-08-24 に em dash 3 箇所を ASCII へ置換して純 ASCII 化した
        # (英語としても non-restrictive clause なのでカンマの方が自然だった)。
        # **⚠ 2026-09-20: 対象を 1.0 決め打ちから `LICENSES/ACD-*.txt` の導出へ変えた。**
        # CLAUDE.md §7 は **「次版が現れた時点で `LICENSES/ACD-*.txt` を対象に強制する余地がある」**
        # と 2026-09-06 に書いていた。**次版は 2 つ現れている**（1.1 は凍結・1.2 は作業中で、
        # 本日だけで 3 回編集した）。**提出パケット §4b の主張は「提出する版」について真で
        # なければならず、1.0 についてだけ守っても意味がない。**
        # **実測で 3 版とも clean** なので、これは是正ではなく**動く対象への予防**である。
        _versions441 = sorted(_lic441.glob("ACD-*.txt")) if (_lic441 := ROOT / "LICENSES").exists() else []
        _bad441f = {}
        for _vp441 in _versions441:
            _vt441 = _vp441.read_text(encoding="utf-8", errors="replace")
            _na441 = sorted({_c for _c in _vt441 if ord(_c) > 127})
            if _na441:
                _bad441f[_vp441.name] = _na441[:8]
        check(
            not _bad441f,
            f"Check 441f: ACD 各版の本文が純 ASCII ({len(_versions441)} 版・あらゆる符号化のファイルへ埋め込める)",
            (f"Check 441f: ACD 本文に非 ASCII 文字がある: {_bad441f}。"
             "本文は**あらゆる符号化のファイルへ埋め込まれる**ことを前提にした資産で、"
             "非 ASCII が 1 文字あるだけで latin-1 系の環境で mojibake になり、byte 比較にも"
             "正規化の議論が要る。ASCII の等価表現へ置換せよ"),
            blocking=True,
        )

        # 441g — 本文に特定プロジェクト固有の要素が入り込まないこと。
        # 1.0〜1.4 の §16.3 は「本 Dedication はいかなるプロジェクト・人・組織・法域・事業分野にも
        # 固有ではない」と**条文で主張していた**。SPDX の inclusion principles も「特定のプロジェクト・
        # 団体・企業に固有でないこと」を要件にする。プロジェクト固有の記述は `LICENSE` 側 (適用の
        # 宣言) が持つ。
        # [2026-12-22] **1.5 から先は §16.3 の not specific の文が無い**（1.5-18 が「自己宣言の文は
        #   読みを生む。性質は本文の構造が示す」として外した・ACD-1.5-CHANGELIST.md 項 18）。ゆえに
        #   出す版（1.7 か 1.8）では、OSI の承認基準の *"reusable ... without changing the terms"*
        #   （REVIEWERS.md の基準の表）・理由 5（SUBMISSION-MATERIALS-DEVICES.md の当て直しの表）・
        #   OSD 8 の行の最後の支え（ACD-1.6-CHANGELIST-3.md の当て直しの表の行 8）を支えるのは、
        #   **この Check が守る構造そのもの**であって、条文の宣言ではない。旧い注記は 1.5 以降も
        #   §16.3 を根拠に書いていた（issue 10586）。
        _proj441 = {}
        _pats441 = [
            (r"portfolio", "プロジェクト名"),
            (r"Yokoi|Yuta|\u6a2a\u4e95", "個人名"),
            (r"https?://", "URL"),
            (r"github", "リポジトリ参照"),
            (r"Nihon Keiei|Japan Management|nkgr", "組織名"),
            (r"\bwww\.|\b[\w-]+\.(?:com|org|net|io|jp|dev|ai)\b", "ドメイン"),  # [2026-11-08] http なしの URL
            # **置換テキスト**。§16.3 の「固有ではない」は固有名詞の不在だけでなく
            # 「採用に本文編集が要らない」ことでもあり、提出パケット §4b はその 2 つを
            # 「0 and 0」として述べている。**固有名詞の側だけ CI が守り、置換テキストの側は
            # コマンド検証止まりだった** (2026-09-06 実測)。片側だけ機械強制されている状態は、
            # 文書が「CI では強制していない」と書く根拠にもなっていた (#72)。
            # [2026-11-08] 複数語の置換テキスト (<your name>) も数える。§16.1 の通知の雛形の 1 欄
            #   (<location of this file>) は記録した例外で、下で §16.1 の例の行を除いてから照合する。旧版は
            #   `<[a-zA-Z]+>` が空白で止まるので、例外がコードではなく正規表現の偶然で通っていた。
            (r"<[A-Za-z][^<>\n]{0,60}>|\[year\]|\[name\]|YYYY|__[A-Z]+__|\{\{", "置換テキスト"),
            # [2026-12-22] **採用した素材を指す指示語**（issue 10586）。条文に "this repository" が
            #   1 つ入れば、別の採用者は本文を書き換えないと使えない（基準 1 の *"without changing
            #   the terms"* が崩れる）が、上の型はどれも当たらない。"a repository" のような不定の語は
            #   1.0 から 1.6 草案まで定義（Contribution）に在り、固有ではないので数えない。前書き
            #   （最初の区切りの線より上。1.1 / 1.2 / 1.5 / 1.6 草案は "this repository" を前書きに持つ）は
            #   条文ではないと本文が自分で書くので、この型だけは区切りの線より下に当てる。
            (r"\b(?:this|our)\s+(?:repository|repo|project|website|web\s+site|site|package|program|software|product|codebase)\b", "指示語"),
        ]
        _deictic441 = "指示語"
        # **441g も同じ理由で全版へ広げた**（上の 441f の注記を参照）。
        for _vp441 in _versions441:
            _vt441 = _vp441.read_text(encoding="utf-8", errors="replace")
            # 通知の雛形の条 (1.4 まで §16.1・1.5 から §10.1) のうち、除くのは**雛形の例の行だけ**
            # （条の続きの行は 7 桁の字下げ、例の行は 11 桁）。[2026-12-22] 旧い実装は条を丸ごと除いて
            # いたので、条の本文の文（"To apply this Dedication, place with the material ..."）に
            # 固有の要素が入っても、どの型も当たらなかった —— 1.6 草案の 10.1 の本文の文へ
            # "this repository" を入れて 441g が緑のままなのを実測した（issue 10586）。例の行の欄
            # （<location of this file>・1.6 から [Name or pseudonym]・[date]）は採用者が自分の通知で
            # 埋めるので、記録した例外のまま残す。
            _notice441 = clause_by_lead(_vt441, NOTICE_LEAD)[1]
            _keep441 = "".join(_ln441 for _ln441 in _notice441.splitlines(True)
                               if not re.match(r"^ {9,}\S", _ln441))
            _vt441 = _vt441.replace(_notice441, _keep441) if _notice441 else _vt441
            # 区切りの線（`-` が 40 個以上の行）より上は前書き。線の無い版（1.0 と案内の file）は全文。
            _sep441 = re.search(r"^-{40,}[ \t]*$", _vt441, re.M)
            _body441 = _vt441[_sep441.end():] if _sep441 else _vt441
            _hits441 = [_lab for _pat441, _lab in _pats441
                        if re.search(_pat441, _body441 if _lab == _deictic441 else _vt441, re.I)]
            if _hits441:
                _proj441[_vp441.name] = _hits441
        check(
            not _proj441,
            f"Check 441g: ACD 各版の本文にプロジェクト固有の要素が無い ({len(_versions441)} 版・「どの素材にも当てられる」の主張が真)",
            (f"Check 441g: ACD 本文にプロジェクト固有の要素がある: {_proj441}。"
             "1.0〜1.4 は §16.3 が「いかなるプロジェクトにも固有ではない」と条文で主張していた。"
             "1.5 から先はその文が無い（1.5-18）ので、OSI の承認基準の reusable ... without "
             "changing the terms と OSD 8 の行を支えるのは、この構造そのものである。SPDX の "
             "inclusion principles も同じことを要件にする。プロジェクト固有の記述は `LICENSE` 側 "
             "(適用の宣言) へ"),
            blocking=True,
        )
    else:
        check(False, "", "Check 441e: root LICENSE が消失している", blocking=True)

    # ── 447. 制約を「列挙する」機械可読面が正典の C1–C7 名を使う (BLOCKING) ─────────────
    # mcp.json の audit_architecture_constraints prompt はエージェントが展開して
    # 「このコードは制約に準拠しているか」を評価するテンプレート。名前が正典とずれていると
    # **エージェントは存在しない制約を監査する**。実測 (2026-08-23): 正典に無い名前を 2 つ並べ、
    # C5/C6/C7 が完全に欠落していた。原因は「範囲の表記だけ C1–C6 → C1–C7 へ更新して
    # 列挙の中身を更新しなかった」こと (履歴に残っている)。
    # **射程は「列挙を名乗る面」に限る** —— 参照 (llms-full.txt) や Architecture-Keywords
    # (index.html / README.md) は正当なので対象外。広げると正しい記述を RED にする。
    import json as _json447
    _canon447 = _re.findall(r"^\| (C[1-7]) \| \*\*([^*]+)\*\*",
                            (ROOT / "AI2AI.md").read_text(encoding="utf-8"), _re.M)
    _mcp447 = ROOT / ".well-known" / "mcp.json"
    if len(_canon447) != 7:
        check(False, "", f"Check 447: AI2AI.md から C1–C7 を導出できない (取得 {len(_canon447)} 件) — "
                         "C1–C7 表の記載形式を保つこと", blocking=True)
    elif not _mcp447.is_file():
        check(False, "", "Check 447: .well-known/mcp.json が無い", blocking=True)
    else:
        try:
            _mj447 = _json447.loads(_mcp447.read_text(encoding="utf-8"))
        except Exception as _e447:
            _mj447 = {}
        _descs447 = [_p.get("description", "") for _p in _mj447.get("prompts", [])
                     if isinstance(_p, dict) and "constraint" in (_p.get("name") or "")]
        if not _descs447:
            check(False, "", "Check 447: mcp.json に constraint 系 prompt が無い — "
                             "prompt を rename したなら本 Check の抽出条件も同一 commit で更新せよ",
                  blocking=True)
        else:
            _blob447 = "\n".join(_descs447)
            _missing447 = [f"{_k} {_v}" for _k, _v in _canon447 if _v not in _blob447]
            # 番号と名前の対も見る (2026-11-08: 名前が description のどこかに在れば通り、C1 と C2 の名前を
            #   入れ替えても、正典に無い名前を足しても緑だった)。列挙は「Cn 名前」を " / " か括弧で区切る形
            _pairs447 = _re.findall(r"\b(C[1-7]) ([^/（）()\n]+?)(?= / |）|\))", _blob447)
            _canon_d447 = dict(_canon447)
            _missing447 += [f"{_k} の名前が {_v.strip()!r} (正典は {_canon_d447[_k]!r})" for _k, _v in _pairs447
                            if _v.strip() != _canon_d447[_k]]
            if sorted({_k for _k, _ in _pairs447}) != sorted(_canon_d447):
                _missing447.append(f"列挙の番号が {sorted({_k for _k, _ in _pairs447})} (正典は C1–C7)")
            check(
                not _missing447,
                f"Check 447: mcp.json の制約列挙が正典の C1–C7 名を網羅 ({len(_canon447)} 件)",
                (f"Check 447: mcp.json の制約列挙に正典名が欠けている: {_missing447}。"
                 "**エージェントはこの prompt を展開して監査するので、名前がずれていると"
                 "存在しない制約を監査する**。実測 2026-08-23: 範囲の表記だけ C1–C6 → C1–C7 へ"
                 "更新され、列挙の中身は古いまま C5/C6/C7 が欠落していた。"
                 "正典は AI2AI.md の C1–C7 表 (本 Check が導出しているので、名前を変えれば追従が要る)"),
                blocking=True,
            )

    # ── 450. tracked text file に非日本語スクリプトの混入が無い (BLOCKING) ──────────
    # 日本語を書く LLM は、語の途中で別スクリプトの字形近似文字を出すことがある。結果は
    # 「ほぼ正しく見えるが壊れている」テキストで、**どの層も見ていない** (spell-check は
    # 走らず、lint は JS しか読まず、prose は何とも比較されない)。2026-08-23 の実測で
    # 「権威テキスト」の前半 3 字だけがキリル文字に置き換わった語が、規範層 (C6 を説明する行) と decision
    # record に残存していた。ギリシャ文字は数学/科学表記で正当なので**意図的に対象外**。
    # 正規表現は escape sequence で書く —— 文字を直接書くと本 file 自身がマッチする。
    from _lib_script_ranges import NON_JAPANESE_SCRIPTS as _SCRIPTS450  # 範囲は add_law_snapshot と共有 (2026-12-06)
    _re450 = re.compile("[" + _SCRIPTS450 + "]")
    import subprocess as _sp450
    try:
        _tracked450 = [
            _ln
            for _ln in _sp450.run(
                ["git", "ls-files", "-z"], cwd=str(ROOT), capture_output=True, text=True, check=True
            ).stdout.split("\0")
            if _ln
        ]
    except (OSError, _sp450.CalledProcessError):
        _tracked450 = []      # git 不在環境では Check 434 が視界不完全を BLOCKING で受ける
    _hits450 = []
    # **`LICENSES/rounds/` は対象外**: そこに在るのは受領した文面と外部の一次資料を
    # **無改変で**保存したものである。他人が書いた文が別スクリプトを含むのは正当で
    # (2026-09-13 に OSI 理事会議事録を保存したとき、2026-06-29 に否決された
    # **キリル文字表記の露語ライセンス名**がそのまま入った ——**この注記に実物を書き写さない。**
    # すぐ上の行が「文字を直接書くと本 file 自身がマッチする」と警告しており、
    # **最初に書いたときは、その警告の 20 行下でそれをやった**)、**この Check は「置換せよ」と要求するが、
    # このディレクトリでは byte を変えることこそが規約違反である。**
    # **除外して終わりにしない** —— 本 Check が守るのは「我々が書いた日本語に字形近似文字が
    # 紛れる」ことで、我々が書いていないテキストにはその危険が無い。rounds/ の header は
    # 我々が書くが、そこも含めて「原文がそう書いてある」以外の状態を作らないのが規約である。
    for _rel450 in _tracked450:
        if _rel450.startswith("LICENSES/rounds/"):
            continue
        _p450 = ROOT / _rel450
        try:
            _txt450 = _p450.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue          # binary は対象外 (decode できない時点で prose ではない)
        for _n450, _line450 in enumerate(_txt450.splitlines(), 1):
            _m450 = _re450.search(_line450)
            if _m450:
                _hits450.append(f"{_rel450}:{_n450} ({_m450.group()!r})")
    check(
        not _hits450,
        "Check 450: tracked text file に非日本語スクリプトの混入が無い",
        (f"Check 450: 日本語テキストに別スクリプトの文字が混入している: {_hits450[:5]}。"
         "字形が近いため目視では気付けず、spell-check も lint も prose を見ないので"
         "**どの層も検出しない**。該当箇所を正しい日本語文字へ置換せよ "
         "(ギリシャ文字は数学/科学表記で正当なので対象外)"),
        blocking=True,
    )
