"""LICENSES/ の次版草案についての consistency Check 群.

**このファイルが分かれている理由**: `checks_license_submission.py` が 801 行になり
Check 52 の advisory (800) を越えた。**予算を上げず、テーマで分けた** ——
`checks_license_submission.py` が守るのは**審査者がいま受け取る面**（送る文面・提出対象の
版への引用・入口ページ・来歴の開示）で、ここが守るのは**まだ誰にも渡していない次版の草案**
である。壊れたときの損害も違う: 前者は「審査者が誤った物を読む」、後者は「確定の日に、
誤った状態の草案から版を切る」。

Check inventory (Check 45 enforces sync with the `# ── N.` sections in run()):
  468. **次版の草案が、自分が何であるかを述べ、内部的に健全であること** (BLOCKING): 2026-09-10 に
       オーナーが「現行は保持、次版を作って改善し続けるのは問題ない」と述べたので
       次版の草案 (**どの file かは導出する** —— pointer でない `ACD-*-DRAFT.txt` がちょうど 1 つ・2026-11-01 から) を置いた。**草案は確定版と紛らわしい** —— 同じ書式・同じ節見出しで、
       条番号だけが §1（定義の並べ替え・E13）と §15 以降でずれている。**読み手が取り違えると、凍結中の提出物について
       誤った条番号を引くことになる。** 3 つを強制する: **(a)** 冒頭が **NOT IN FORCE /
       NOT SUBMITTED / NOT APPLIED** を述べること、**(b)** 純 ASCII・節が連番・`Section N.M` の
       参照がすべて実在すること（**1.0 について §4c が測っている性質を、草案でも同じ形で保つ**）、
       **(c)** 冒頭が申告する語数・条数が実測と一致すること。**(c) が要るのは、本日 6 回
       「数えられるものを、数える前に書いた」からである。**
       **468d は別の危険を見る** —— **本文の中で守る条の一覧は §6 / §8.4 / §9**
       であり（register B10）、**次版で「短くする」圧力がかかったとき最初に削られうるのがここである。**
       §6 と §9 は gap の中身を表す marker が残っていること（当初は 1.0 との等価を求めたが、
       記録済み欠陥の正当な修正まで止めたので 2026-09-11 に marker へ変えた）、§8.4 は射程語（model / parameter set / weight /
       embedding / output）が残っていることを求める。**正当な改訂は止めず、静かな喪失だけを止める。**
       **468e は「まだ open な errata」の宣言を errata の現物と照合し、468f は冒頭が主張する
       「1.1 との同一性」をすぐ下の変更一覧と照合する** ——**どちらも「やることリストは項目を
       消化した瞬間に古くなり、消化しているその瞬間こそ一覧を見ていない」class** で、
       468f は **2026-09-22 に外部の AI レビューが見つけた** (`against.md` #207)。
       **468i はその逆側** —— errata が「この草案で閉じた」とする entry がすべて冒頭の変更一覧に載ることを見る
       (2026-09-28 に E34 の記録漏れを実測)。
       **468j は題名行の版数と `Short identifier:` が file 名の版と一致することを見る** ——
       2026-10-24 に、1.2 を複製して作った 1.3 草案の題名が **7 日間 "Version 1.2" のまま**だったのを
       実測した（識別子と §16 の名前だけが置き換わっていた）。
       **468k は LICENSES/*.md の「いまの作業場は `ACD-N-DRAFT.txt`」等の現在形の記述が、
       いまの草案を指すことを見る** —— 2026-10-29 に 7 箇所（英語の入口を含む）が 1.3 草案を
       指したままだったのを実測した。
       **468p は凍結した草案の pointer stub (`ACD-*-DRAFT.txt` で冒頭が HAS BEEN FROZEN) が
       "Work on the next version happens in X" と断定するなら X がいまの草案であることを見る** ——
       1.2 の pointer が 1.3 確定後 8 日間、pointer になった 1.3 草案を作業場と名指していた (portfolio-25 が
       2026-11-02 に発見)。468k は `.md` しか見ないので射程外だった。鎖の環の書き方なら通る。
       **468u は理由の文を外した §2.8 / §12.4 の効果を支える目印 (§2.8 末文 / §15.5 の person) が在ることを見る**
       (B3 / B13 の明瞭化・試作 e・2026-11-04)。
       **468t は frontmatter の canonical-ref が凍結済みの草案 pointer を読み先にしないことを見る** (468p の
       frontmatter 版・25 の提案 2026-11-04)。除外は pointer 自身の mirror と rounds/ 配下。
       **468q は冒頭の箇条が「Sections A, B, C が使う句」として引く句を、各条の本文が実際に含むことを見る** ——
       §16.6 の箇条が "no one in respect of the Work" を 10.1 / 10.4 / 11.4 の句と述べていたが、3 条が使うのは
       "in respect of the Work" だけだった (portfolio-25 が 2026-11-02 に発見・#2238)。
       **468n は冒頭の変更一覧が直前の凍結版との差分のすべてを述べることを見る** —— 本文が変わった条は
       どれかの箇条に名指され、箇条の語数申告の合計が「申告語数 − 前版の語数」に一致する (25 の自己記述レンズ)。
       **468s は CHANGELIST の変更表の「費用（語）」列の合計も同じ差に一致することを見る** —— 表は手で
       足し引きされ、書き忘れると黙ってずれる。読めないセルは 0 扱いにせず RED (25 の提案・2026-11-03)。
       **468m は §16.4 が Steward 例外の中でも「1 識別子 = 1 固定本文」を保つことを見る** ——
       2026-11-01 に外部レビューの指摘で直した保証が、短くする圧力で黙って落ちるのを止める。
       目印の間に置ける例外句は "other than a draft identified as such" か無しに限る
       (2026-11-02・広げる方向だけ RED)。
       **468l は草案の全行が 80 桁以内であることを見る** —— 1.0 は全行 ≤80 だが 1.1〜1.3 は
       語を足した行が 81〜90 桁のまま確定して凍結で直せなくなった (2026-11-01 実測)。
       **468v は草案の冒頭が述べる最新の凍結版・適用中の版・pin された版の一覧が実物と合うことを見る** ——
       版を確定して次の草案を作る日に冒頭の書き換えを 1 つ忘れても無音だった (2026-11-06 の予行)。
       **468o は licence (名詞) / license (動詞) の語形が前の語と合うことを見る** —— 1.1〜1.3 の §8.4 が
       "does not licence a claim" のまま凍結された (2026-11-02 に 25 が発見)。引用符の中と全大文字は除く。
       **468w は errata の各行が「N.M draft」として引く逐語が、その版の本文 (作業中なら草案・凍結済みなら
       凍結した本文) に在ることを見る** —— 草案の文が試作で変わったのに、採った日の文を「1.4 draft」として
       引き続けた行が 10 件あった (portfolio-00 / aa・2026-11-11)。採った日の文は "as adopted on" で書く。
       **468x は草案の CHANGELIST の主表の After (「何を変えるか」の *"…"* へ) が、いまの草案に在るか、
       主表の後の行の Before が同じ文を引くか、同じ行に「再改」を持つことを見る** —— 草案の文が後で変わったのに
       主表に記録が無い行が 7 件あった (portfolio-aa・2026-11-11)。同日、「*"…"* を足す」の引用も同じに扱い、
       「*"…"* を外す」の引用はその行が名指す条の本文から消えていることを見る形に広げた (aa の拡張案)。
       **468y は試作で「変えない」「退けた」とした条 (見出しの §・「変えない理由」の表の 1 列目) の、逐条の下書きの
       行が、その試作の T 番号か節の番号を含むことを見る** —— いままで手で揃えていた (portfolio-aa・2026-11-11)。
       **1.5 からは試作の冊の「逐条が触れる試作の結論（Check 468y が読む）」の表を読む** —— 1.5 の試作の結論は 採らない /
       起こさない / 残す で条は本文に散るので、本文の役が表で宣言し、表の条ごとに逐条の行が T 番号を含むこと・表の条が草案に
       在ること・見出しに結論を持つ T147 以上の節が表に在ることを見る (72 と d7・2026-11-29・それまで 1.5 は 0 組で緑)。
       **468z は CHANGELIST の「記述子の下書き」の表が引く §N.M と note の "Section N.M" が草案に実在することを見る** ——
       確定の日まで記述子は表の中の下書きで、451f の照合の外だった (portfolio-aa・2026-11-11)。
       **468r は作用の条 (第 1 条〜END OF TERMS) に、後で偽になりうる「いまの状態」の語を置かないことを見る** ——
       T54 で外した §8.4 の「法は未決」の文の型 (portfolio-aa の §14.29・2026-11-12)。語の一覧と、句で持つ除外は
       `_lib_draft_markers.py` の `STATE_WORDS_468R` / `STATE_EXEMPT_468R` が権威 (§14.29 は最初の測定の記録)。除外の句が条から消えたら RED。
       **468b は草案の冒頭の変更一覧が引く「新しい文」が本文に在ることを見る** —— 試作で条を変えたあと、一覧の言い換えが
       古くなるのを読みでしか見ていなかった (portfolio-aa・2026-11-12)。旧文を示す引用 (where it said / no longer says /
       instead of など) と、"ACD-N.N" のような識別子の型の例は除く。 (BLOCKING)
       **468ab は、読みが割れる 2 つの型を 0 に保つ** —— 小項の中の "this Section"（節か小項か）と、責任を外す条が
       例外にしていない Dedicator の約束（問い 9 (a)）。T84〜T88 と T83・T88 で 0 にした（2026-11-16・オーナーの依頼）。
       2026-11-20 に 3 つ目の型を足した: 否定の条件が "X or Y" に掛かる句（T126 で §14.2 を 0 にした）。
       免責の条の一般の文（*does not limit an order to perform a covenant or undertaking*・議題 118 の T378）が閉じるのは、否定の約束
       （主張しない・留保しない・課さない）を持たない条だけ —— 一般の文は履行の命令だけを言い、損害の責任は言わないので、否定の約束は
       8.2(c) の列に無ければ違反の責任が免責の内に残る（2026-12-15・週次 probe の MISATTRIBUTED 2 件で、議題 118 の機械層の読みが
       この穴を黙らせていたと分かった）。一般の文だけで閉じる約束は OK の文が別に名指す（main で 7.6・10.4）。 (BLOCKING)
       **468ac は、§19（一意に定める記録・ACD-1.N-UNIQUE-READING.md）の "- §" の行がすべて形に合い、分類ごとの根拠を持つことを見る** ——
       形に合わない行（分類の太字・見出しの括弧）は台帳が数えず、開いている試作が 0 に見えて合格の線が偽に満たされた（2026-11-19・50）。
       一意は辿れる根拠、試作は T 番号、法の側は行き先（問い N・§18・jurisdictions）を持つ。数え方は measure_legal_uncertainty.section19()。 (BLOCKING)
       **468ad は、§19 が「試作 Tnn で入った」と言う T が、作業中の版の CHANGELIST に名指されていることを見る** —— 台帳が「本文に入った」と
       言う試作が変更の記録に無いと、§19 の合格の線（開いている試作 0）が記録の無い変更の上に立つ（2026-11-20）。 (BLOCKING)
       **468ae は、1.0 からの差の一覧（CHANGES-ACD-<版>-FROM-1.0.txt）が「CHANGES のすべての項を覆う」と言うとき、CHANGES の項の番号
       （1.5-N / 1.6-N）がすべて名指されていることを見る** —— 議題 90 の後の採用で FROM-1.0 に足し忘れ、20 項（議題 97 の後は 24 項）が
       名指されないまま「every item」と言っていた（2026-12-08・本文の見つけ・統合の提案）。 (BLOCKING)
       CHANGES が在るのに FROM-1.0 が無いか「every item」と言わないときは ADVISORY で言う（2026-12-22・本文と統合: 1.7 を開いた日から
       本文が採用の後に FROM-1.0 を書くまで、照らす相手が無いまま黙っていた）。
       **468af は、互いを例外として名指す 2 つの条（例外の輪）が無いことを見る** —— 10.4 に *other than as Section 10.2 states* を足すと、
       10.2 の *Except as to a statement that Section 10.4 describes* と輪になり、どちらの例外が先に効くかを本文が決めない（2026-12-10・
       議題 108 の T192 (a′) にドシエが当てた反例）。型は scan_draft_ambiguity.exception_cycles。2026-12-10 に例外の語から条の名指しまでの
       窓を 80 → 200 字に広げた（2.1 の *except … Section 7.2* が約 180 字で、窓の外の辺を数えていなかった）。 (ADVISORY)
       **468ag は、CHANGELIST の主表で「草案へ入れた（議題 N）」の行の T 番号が、作業中の版の逐条リファレンス（CLAUSE-REFERENCE-DRAFT）
       に出ることを見る** —— 冊の頭が「草案の条文を変える commit は、この表の行も直す」と言うのに、議題 94〜108 の 62 件が 1 行も
       入らないまま黙っていた（2026-12-10・本文の見つけ・統合の依頼）。本体は _lib_clause_reference（doctest を自己対照に回す）。 (ADVISORY)
       **468ah は、Dedicator の肯定の約束（will + 動詞）が免責の例外の行為の型に当たるか、Section 8 に服すると言うことを見る** ——
       8.2(c) の例外は主張・行使・授権・助力ほかの行為の責任だけを外すので、列が 2.5 を名指していても、2.5(a) の *will identify*
       の違反（示さない不作為）は免責の内に残った（2026-12-10・5 回目の法域の読みで 4 席）。型は scan_draft_ambiguity.affirmative_gaps。 (ADVISORY)
       **468ai は、作業中の版の UNIQUE-READING の §19 の区域の箇条が、どれも冊の行の形（`- §x.y | 別の読み: … | 根拠: …`）で始まることを見る** ——
       reading_rows は `- §` の行しか数えないので、字下げした子項目に書いた読みは数えられず「形に合わない」とも出なかった（2026-12-11・
       外の AI の 25 本の型・統合の指摘）。本体は _lib_draft_advisory_checks.stray_bullets。 (ADVISORY)
       **468aj は、草案の *that person* がどれも同じ文に先行詞の名詞 *person* を持つことを見る** —— 2.4 の *Everyone … that person* は、
       1.12 の *"person" includes an entity* が *everyone* に掛かるかで読みが割れる（2026-12-12・issue 8640・外の AI の指摘）。 (ADVISORY)
       **468ak は、献呈の目的を言い切る句（*The purpose of this Dedication is* / *is its purpose*）が 1 つの条だけに在ることを見る** ——
       2.2 末文（T273）と 7.1（1.4 §2.5 から）が中身の違う 2 つの目的を言い切っていた（2026-12-13・issue 8789・外の AI の指摘）。 (ADVISORY)
       **468al は、CHANGELIST の主表で「草案へ入れた（議題 N）」の行の T 番号が、作業中の版の UNIQUE-READING に出ることを見る**（468ag と
       同じ照らし方）—— 議題 94〜102 の 6 回の採用で 25 件の行が落ちていた（2026-12-13・ドシエの #8803）。 (ADVISORY)
       **468am は、試作の冊の「見直し」の行の引用が隣の節の試作の語を引いていないことを見る**（節の番号が 1 つずれる型・2026-12-13・
       本文の #8826 で §178〜180 がずれていたのをドシエが見つけた）。 (ADVISORY)
       **468an は、草案の 1 つの句の中に *X and Y or Z*（and と or の混在・まとまりが 2 通りに割れる）が無いことを見る**（scan_draft_ambiguity
       の (u)・議題 125・2026-12-17）—— Codex の短縮 PR 8969 が 10.1 を *name and version or the identifier* へ詰め、識別子だけの通知が
       適用の道から外れる読みが立った（Hermes の issue 8995）。凍結版 1.0〜1.5 と 1.6 草案は 0 件なので、鳴るのは 0 から増えたときだけ。
       1 週の全数を issue 9004 で「割れた / 効果は同じ / 誤検出」に分けてから BLOCKING を決める。 (ADVISORY)
"""
import json
import re
from _lib_applied_license import applied_acd_match

from _lib_descriptor_json import loads_descriptor

from _lib_draft_markers import EFFECT_MARKERS_468U, TEXT_RULE_LEADS, clause_by_lead, state_hits  # 一覧は _lib_draft_markers.py (measure_clause_overlap.py --guard と共有)
from _lib_dossier import (errata_draft_quote_misses, dossier_draft_quote_misses, errata_text,
                          _draft_quote_present, _quote_body, _parts)  # 草案の逐語 (468w / 468a / 468x)
from _lib_errata_closure import closure_matches
from _lib_draft_counts import with_changes, bullet_components, changelist_table_total, clause_map, clause_map_bad, defined_term_uses, errata_list_mismatch, materials_0d_mismatches, draft_has_changes  # 468n / 468s / 定義語 / 468i / §0d
from _lib_clause_map import clause_map_self_test

def run(ctx):
    ROOT = ctx.ROOT
    check = ctx.check

    # ── 468. 次版の草案が自分を述べ、内部的に健全であること (BLOCKING) ─────────────────────
    #   草案は 1.0 と書式が同じで、条番号だけ §15 以降がずれている。**取り違えは実害を生む**
    #   (凍結中の提出物について誤った条番号を引く)。だから「自分が何か」を本文に述べさせる。
    # **草案の path は導出する (2026-11-01)。** 以前は `ACD-1.4-DRAFT.txt` を決め打ちし、版を確定する
    # たびに手で向け直していた (§0.13 の手順)。確定した草案は「HAS BEEN FROZEN」の pointer に置き換わる
    # 運用なので、**pointer でない ACD-*-DRAFT.txt がちょうど 1 つ**のとき、それが作業中の草案である。
    # 0 個 / 2 個以上は下の else で RED (「次版の作業場は常に 1 つ」§0.13)。
    _cands468 = [_p for _p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt"))
                 if "HAS BEEN FROZEN" not in _p.read_text(encoding="utf-8").split("\n", 1)[0]]
    _dr468 = (_cands468[0] if len(_cands468) == 1
              else ROOT / "LICENSES" / "ACD-UNRESOLVED-DRAFT.txt")
    if _dr468.exists():
        _t468 = with_changes(_dr468)  # 外へ出した変更の一覧も冒頭として読む (2026-11-20・案 A の準備)
        _bad468 = clause_map_self_test()[0]
        # 案内の行 (議題 93・107) が名指す冊が無ければ、そのまま名指す (2026-12-09・機械層): merge_from_lists は案内の行を残すだけなので、
        #   冊の名を打ち間違えると 468 は「冒頭に語数の申告が無い」・468i・362 の anchor の外れとして別の言葉で赤くなり、原因を名指さなかった
        from _lib_draft_counts import merged_from_names as _mfn468
        _ch468 = _dr468.with_name("CHANGES-" + _dr468.name.replace("-DRAFT.txt", ".txt"))
        if _ch468.exists():
            _bad468 += [f"{_ch468.name} の案内の行が名指す冊 {_n} が無い (冊の名の打ち間違いか、冊を消した)"
                        for _n in _mfn468(_ch468.read_text(encoding="utf-8")) if not (_ch468.parent / _n).exists()]
            # 案内の行に似ているが形に合わない行 (版の食い違い・冊の名の型の外) は戻されず、黙って残る
            from _lib_draft_counts import FROM_MARKER as _fm468
            _bad468 += [f"{_ch468.name} の案内の行に似た行が形に合わない (戻されない): {_l.strip()[:90]}"
                        for _l in _ch468.read_text(encoding="utf-8").splitlines()
                        if re.match(r"  \((?:The changes from|Items) .*are in LICENSES/CHANGES-ACD-", _l) and not _fm468.match(_l)]
        _comps468nb, _uses468d = [], {}  # 468n (箇条ごと) のまとまりと定義語の使用回数。OK の行に数を出す
        for _phrase in ("NOT IN FORCE", "NOT SUBMITTED", "NOT APPLIED"):
            if _phrase not in _t468:
                _bad468.append(f"冒頭に {_phrase!r} が無い (草案は自分の身分を述べること)")
        _na468 = sum(1 for _b in _dr468.read_bytes() if _b > 127)
        if _na468:
            _bad468.append(f"非 ASCII が {_na468} バイトある (1.0 の §4c が測る性質を草案でも保つ)")
        _sep468 = "-" * 80
        _lic468 = _t468.split(_sep468, 1)[1] if _sep468 in _t468 else _t468
        _secs468 = [int(_m) for _m in re.findall(r"^(\d+)\. [A-Z]", _lic468, re.M)]
        if _secs468 != list(range(1, len(_secs468) + 1)):
            _bad468.append(f"節番号が連番でない: {_secs468}")
        _cl468 = set(re.findall(r"^  (\d+\.\d+) ", _lic468, re.M))
        _refs468 = set(re.findall(r"Sections?\s+(\d+\.\d+)", _lic468))
        _dang468 = sorted(_r for _r in _refs468 if _r not in _cl468)
        if _dang468:
            _bad468.append(f"解決しない参照: {_dang468} (**行をまたぐ参照は素の置換では当たらない**)")

        # ── 468g. 草案の**本文側**に義務語 (`shall` / `must`) が現れないこと ─────────────
        # WHY: 提出パケットは「ACD-1.0 は measurably not proscriptive —— `shall` と `must` は
        #   **0 回**」を #116 への緩和として publish している。
        #   **⚠ 初版のこのコメントは「1.0 は凍結されているのでその性質を検査する Check は
        #   定義により発火しえない」と書いていた。誤りである（#193）** ——**Check 441d が
        #   ACD-1.0 に対して BLOCKING でまさにこれを検査している。** 凍結は byte を守るが、
        #   441d は 1.0 が凍結される前から在り、いまも走っている。
        #   **真なのは草案の側だけだった**: 441d の対象は `ACD-1.0.txt` に限られ、
        #   **次に提出する版を守るものは 1 つも無かった。**
        #   パターンは 441d と同じ 7 つに、`shall` / `must` の裸形を足したものにしてある ——
        #   **草案の被覆が、凍結された 1.0 の被覆より狭くてはならない。**
        # ⚠ **射程を正直に書く（2026-09-22 の vacuity 掃引で実測）**: この face は**綴りで見る**ので、
        #   *"did not **steer** the drafting"* のような**同義語の言い換えは素通りする**（実測で確認）。
        #   **同義語を投機的に足さないのは、開示文が steward 本人の言葉として固定されており、
        #   言い換えが現れる経路が無いからである。** 経路ができたら（例えば要約文を別に置くなら）
        #   そのときに広げる。**「広げなかった」ことと「見ている」ことを混同しない。**
        # ⚠ **ヘッダは対象外**である —— 実測 (2026-09-22) で草案の `must` 2 件はどちらも
        #   「1.0 への引用は 1.0 の本文を使うこと」等の**草案についての注記**で、条文ではない。
        #   `_lic468`（セパレータ以降）で見るのはそのためで、**file 全体で数えると
        #   ヘッダの散文が条文の性質として報告される。**
        # You を主語にした義務・条件の言い回しも見る (2026-11-12・portfolio-9b のレンズ): 1.4 草案で 0 件と測った形を
        #   0 のまま守る (will / should / undertake / are to / need to などは shall と同じく義務に読まれうる)
        _pat468g = (r"\b(shall|must)\b", r"You are required\b", r"provided that\b",
                    r"on condition\b", r"You agree\b", r"You may not\b",
                    r"\bYou (?:will|should|undertake|are to|have to|need to|are obliged|are bound)\b",
                    r"\b(?:unless|only if|provided) You\b", r"\b(?:so|as) long as\b", r"\bin (?:consideration|return) for\b")
        _deon468 = sorted({_m.group(0).lower()
                           for _p in _pat468g
                           for _m in re.finditer(_p, _lic468, re.I)})
        if _deon468:
            _bad468.append(
                f"468g: 本文側に義務語がある: {_deon468} "
                "(#116 の緩和は「shall と must は 0 回」を測った値に依っている。"
                "1.0 は凍結が守るが、草案は誰も守らない)")
        # ── 468b: 冒頭の変更一覧が引く「新しい文」が本文に在る (旧文の引用と識別子の型の例は除く) ─────────
        if "-" * 80 in _t468:
            _h468b = " ".join(_t468.split("-" * 80, 1)[0].split())
            _b468b = " ".join(_lic468.split())
            _q468b = [i for i, ch in enumerate(_h468b) if ch == '"']
            _old468b = re.compile(r"(where it (?:said|began|reached one|restricted)|no longer says(?: that)?(?: it \w+)?"
                                  r"|instead of(?: only)?(?: where)?(?: a \w+)?|in place of|used to say|formerly)\W*$", re.I)
            for _a, _z in zip(_q468b[0::2], _q468b[1::2]):
                _q = _h468b[_a + 1:_z].rstrip(" .,;:")
                # 「X, where it said Y」の X は新しい文なので照合する (旧文は Y の側 = 直前の語で見分ける)
                if re.fullmatch(r"[A-Za-z-]*N(?:\.N)?", _q) or _old468b.search(_h468b[max(0, _a - 45):_a]):
                    continue
                if not all(_p.strip(" .,;:") in _b468b for _p in re.split(r"\.\.\.|…", _q) if len(_p.strip()) > 3):
                    _bad468.append(f"468b: 冒頭の一覧が引く文 {_q[:60]!r} が本文に無い (試作で条を変えたら一覧の言い換えも直す)")
        # ── 468r: 作用の条に「いまの状態」の語を置かない (後で偽になる文を恒久の本文に書かない) ─────────
        _op468r = re.search(r"(?ms)^1\. [A-Z].*?(?=END OF TERMS)", _lic468)
        _cl468r = dict(zip(*[iter(re.split(r"(?m)^  (\d+\.\d+) ", _op468r.group(0) if _op468r else "")[1:])] * 2))
        _hit468r, _miss468r = state_hits(_cl468r)
        _bad468 += [f"468r: 除外の句 {_x!r} が §{_c} に無い (書き換えたなら、その文が状態を述べていないか読み直して一覧を直す)"
                    for _c, _x in _miss468r]
        _bad468 += [f"468r: §{_c} が「いまの状態」の語 {_w!r} を持つ (後で偽になる文を作用の条に書かない・T54)" for _c, _w in _hit468r]
        if not _cl468r:
            _bad468.append("468r: 作用の条 (1. 〜 END OF TERMS) を読めない (読めないまま黙らせない)")
        _mw468 = re.search(r"This draft: ([\d,]+) words, (\d+) clauses", _t468)
        if not _mw468:
            _bad468.append("冒頭に語数/条数の申告が無い (消して黙らせない)")
        else:
            _dw468 = int(_mw468.group(1).replace(",", ""))
            _dc468 = int(_mw468.group(2))
            _aw468 = len(_lic468.split())
            _ac468 = len(_cl468)
            if _dw468 != _aw468:
                _bad468.append(f"語数: 申告 {_dw468} / 実測 {_aw468}")
            if _dc468 != _ac468:
                _bad468.append(f"条数: 申告 {_dc468} / 実測 {_ac468}")
        # ── 468f. 草案ヘッダの箇条書きが壊れていないこと ─────────────────────────────
        #   **468 は区切り線より*後*（ライセンス本文）しか読まない。** 語数も条数も ASCII も
        #   参照の解決も、すべて本文についての検査である。**区切り線より前の編集用ヘッダは、
        #   どの Check も一度も読んでいなかった。**
        #   **2026-09-20 に実害**: 同日の reflow で `* A new Section 15.5 restores …` が
        #   **`* w Section 15.5 restores …` に化けた**（`block[len('    * '):]` が、既に
        #   空白正規化されて `* A new …` で始まる文字列から 6 文字を削り、`* A ne` を落とした）。
        #   **`npm run verify` は緑のまま**で、**その状態の草案が外部レビュー 2 件へ渡った。**
        #   **ヘッダは「この草案が何であるか」を読み手に説明する唯一の面**であり、
        #   本文と同じ重みで壊れてはならない。
        #   **検査は最小の字面規約 1 つに絞る** ——英文の箇条書きは大文字か数字で始まる。
        #   意味は見ない（見ようとすると brittle gate になる・§2.9 の線）。
        _headbad468 = []
        _head468 = _t468.split(_sep468, 1)[0] if _sep468 in _t468 else ""
        for _hm468 in re.finditer(r"^\s*\* (.+)$", _head468, re.M):
            _first468 = _hm468.group(1).strip()
            if not _first468[:1].isupper() and not _first468[:1].isdigit():
                _headbad468.append(_first468[:48])
        if _headbad468:
            _bad468.append(f"ヘッダの箇条書きが大文字/数字で始まっていない: {_headbad468}")

        # ── 468j. 題名行の版数と `Short identifier:` が、file 名の版と一致すること ─────────
        #   **2026-10-24 に実害**: 1.3 草案は 1.2 を複製して作られ、識別子 (`ACD-1.3`) と §16 の
        #   名前は置き換わったが、**題名行だけが "Version 1.2" のまま 7 日間残っていた。**
        #   冒頭は「版数と識別子を除いて 1.2 と同一」と述べていたので、**版数が変わっていない
        #   ことは草案自身の宣言から見ても誤り**だった。468 の他の face は語数・条数・参照・ASCII を
        #   測るが、**題名の版数を見る face は 1 つも無かった** —— 語数は "1.2" と "1.3" で変わらない。
        #   版数は決め打ちしない（468e / 468i と同じ規律）—— file 名から導出する。
        _mv468j = re.match(r"ACD-(\d+\.\d+)-DRAFT\.txt$", _dr468.name)
        if _mv468j:
            _v468j = _mv468j.group(1)
            _tv468j = re.findall(r"^\s+Version (\d+\.\d+)\s*$", _lic468, re.M)
            _sid468j = re.findall(r"^Short identifier: ACD-(\d+\.\d+)\s*$", _lic468, re.M)
            if _tv468j != [_v468j]:
                _bad468.append(f"468j: 題名行の版数が file 名の版 {_v468j} と一致しない: {_tv468j}")
            if _sid468j != [_v468j]:
                _bad468.append(f"468j: `Short identifier:` が file 名の版 {_v468j} と一致しない: {_sid468j}")

        # ── 468d. gap を担う条項が successor でも生き残っていること ──────────────────────
        #   **守る条の一覧は §6 / §8.4 / §9 である** (register B10。§1.134 で §6.1 と §9 は独自性の根拠から外したが、検査は変えない)。
        #   **次版で「短くする」圧力がかかったとき、最初に削られうるのがここである** ——
        #   実際 B3 の測定は「機構部だけを削る」と明記しているが、**明記は強制ではない。**
        #   §6 と §9 は 1.0 と byte 等価 (空白正規化後) であることを求める。
        #   **§8.4 は 2026-09-10 に因果の限定 (E15) を入れたので等価ではない** ——
        #   代わりに **gap の核となる語** (model / parameter set / weight / embedding / output) が
        #   すべて残っていることを見る。**正当な改訂を止めず、静かな喪失だけを止める。**
        _10_468 = ROOT / "LICENSES" / "ACD-1.0.txt"
        if _10_468.exists():
            _t10 = _10_468.read_text(encoding="utf-8")
            _draft_lic = _t468.split(_sep468, 1)[1] if _sep468 in _t468 else _t468

            # 目印と当て方は _lib_draft_markers.gap_losses にある (2026-11-16 に移した・--guard も同じ一覧を試作に当てる)。
            #   byte 等価は E4 の正当な改訂まで止めたので (2026-09-11)、各 gap 条項が担う中身を目印の句で見る
            from _lib_draft_markers import gap_losses
            _lost468 = gap_losses(_draft_lic)
            check(
                not _lost468,
                "Check 468d: gap を担う節 (§1〜§4 の機械学習・特許・機械生成の目印) が successor でも生きている",
                (f"Check 468d: 次版で gap が失われている: {_lost468}。**守る条の一覧は"
                 " §1.8〜§1.10・§2.2〜§2.3・§3・§4.1 であり、短くする圧力がかかったとき最初に削られうるのが"
                 f"ここである。** 意図的に変えるなら `{_dr468.name.replace('-DRAFT.txt', '-CHANGELIST.md')}` に記録し、"
                 "**register B10 の主張も同時に書き換えること**"),
                blocking=True,
            )
        else:
            # 対象が無いのに黙って skip しない (2026-11-02): 改名・移動を正しく済ませると他の Check は全部緑のまま、
            # ここだけが OK も ERROR も出さずに消える (460 / 469 で踏んだ形)。
            check(False, "Check 468d: 対象ファイル",
                  f"Check 468d: 検査対象 {_10_468.relative_to(ROOT).as_posix()} が無い —— 改名・移動したならこの Check の参照先を直す (黙って skip しない)")

        # ── 468ab: 読みが割れる 2 つの型を 0 に保つ (2026-11-16・オーナーの依頼「法的解釈の不確実性を減らし続ける」) ──
        #   (h) 小項 (N.M) の中の "this Section" は節か小項かで割れる (T84〜T88 で 5 → 0)。(k) 責任を外す条が、同じ節のどの条も
        #   例外として名指さない Dedicator の約束を残すと、文字どおりにはその約束の違反まで免責する (問い 9 (a)・T83 と T88 で 13 → 0)。
        #   型の定義は scan_draft_ambiguity.py の this_section_hits / limiter_gaps (道具と Check が同じ関数を使う)
        from measure_clause_overlap import clauses as _cl468ab
        from scan_draft_ambiguity import limiter_gaps, limiter_general_only, negated_condition_hits, this_section_hits
        _flat468ab = {_k: " ".join(_v.split()) for _k, _v in _cl468ab(_t468).items()}
        _h468ab, _k468ab = this_section_hits(_flat468ab), limiter_gaps(_flat468ab)
        # (r) 否定の条件が "X or Y" に掛かる (2026-11-20・1c の 4 巡目・T126 で §14.2 を 0 にした): 「どちらも許さない場合」と
        #   「片方を許さない場合」に割れ、条件の真偽が場面で変わる
        _r468ab = negated_condition_hits(_flat468ab)
        check(
            not _h468ab and not _k468ab and not _r468ab,
            "Check 468ab: 草案に、小項の中の \"this Section\"・約束を例外にしない免責の条・否定の条件が or の並びに掛かる句が無い"
            + (f" (うち免責の条の一般の文 —— does not limit an order to perform a covenant or undertaking —— だけが閉じている約束の条: "
               f"{limiter_general_only(_flat468ab)} —— 後で足した約束もここへ黙って入るので、増えたら読む)" if limiter_general_only(_flat468ab) else ""),
            (f"Check 468ab: 読みが割れる型が戻った —— 小項の中の \"this Section\": {[_k for _k, _c in _h468ab]} / "
             f"免責の条が例外にしていない Dedicator の約束: {[(_lk, _o) for _lk, _p, _o in _k468ab]} / "
             f"否定の条件が or の並びに掛かる句: {[(_k, _c[:60]) for _k, _c in _r468ab]}。"
             "\"this Section\" は \"Section N.M\" と名指し、免責の例外の列に約束の条を足せ (scan_draft_ambiguity.py で確かめる)"),
            blocking=True,
        )

        # ── 468af・468ag・468ah (ADVISORY): 本体は _lib_draft_advisory_checks.run (2026-12-10 に分けた・Check 52 の advisory) ──
        import _lib_draft_advisory_checks as _adv468
        _adv468.run(check, _flat468ab, _dr468)
        _adv468.run_stray(check, _dr468)  # 468ai (ADVISORY・2026-12-12)
        _adv468.run_antecedent(check, _flat468ab)  # 468aj (ADVISORY・2026-12-12・issue 8640)
        _adv468.run_purpose(check, _flat468ab)  # 468ak (ADVISORY・2026-12-13・issue 8789)
        _adv468.run_ur_trials(check, _dr468)  # 468al (ADVISORY・2026-12-13・ドシエの #8803)
        _adv468.run_review_shift(check, _dr468)  # 468am (ADVISORY・2026-12-13・本文の頼み・#8826 の 1 つずれ)
        _adv468.run_mixed_coordination(check, _flat468ab)  # 468an (ADVISORY・2026-12-17・議題 125・issue 9004)

        # ── 468ac: §19 の行がすべて形に合い、分類ごとの根拠を持つ (2026-11-19・50 の指摘「無いと黙る」) ──
        #   section19() は ROW19 に合う行だけを数えるので、形の崩れた行は開いている試作でも数えられない。直すべき行を 0 に保つ
        #   (開いている試作は作業中の状態なので止めない —— 合格の線は台帳が言う)
        import measure_legal_uncertainty as _mlu468ac
        _c468ac, _bad468ac = _mlu468ac.section19()
        check(
            _c468ac["行"] > 0 and not _bad468ac,
            f"Check 468ac: §19 の行 {_c468ac['行']} がすべて形に合い、一意は根拠・試作は T 番号・法の側は行き先を持つ",
            (f"Check 468ac: §19 に直すべき行がある（{len(_bad468ac)}）: {_bad468ac[:4]}。行の形「- §x.y | 別の読み: … | 一意 / 試作 Tnn / 法の側 | "
             "根拠: …」に揃えよ（分類の太字・見出しの括弧は外す）。形の崩れた行は台帳が数えず、合格の線を偽に満たす"
             if _c468ac["行"] else "Check 468ac: §19 の行が 1 つも読めない（UNIQUE-READING の改名・節の見出しの変更なら section19() を直す）"),
            blocking=True,
        )

        # ── 468ae: 1.0 からの差の一覧が「every item」と言うなら、CHANGES の項の番号がすべて名指されている (2026-12-08) ──
        _ch468ae = _dr468.with_name("CHANGES-" + _dr468.name.replace("-DRAFT.txt", ".txt"))
        _f10468ae = _ch468ae.with_name(_ch468ae.name.replace(".txt", "-FROM-1.0.txt"))
        if _ch468ae.exists() and _f10468ae.exists():
            _ft468ae = _f10468ae.read_text(encoding="utf-8")
            if re.search(r"cover\s+every\s+item\s+of\s+LICENSES/" + re.escape(_ch468ae.name), _ft468ae):
                # 項の集合は案内の行が名指す冊 (議題 93 の FROM-<x>・議題 107 の ITEMS-<x>) を元の位置へ戻した文で組む (2026-12-09・機械層):
                #   元の冊だけを読むと、ITEMS の冊へ移した 1.5-N を「無い項」と数え、順向きは項が消えたまま緑になる
                from _lib_draft_counts import merge_from_lists as _mfl468ae
                _ids468ae = re.findall(r"(?m)^ {3}(\d+\.\d+-\d+)\. ", _mfl468ae(_ch468ae))
                _named468ae = set(re.findall(r"\b(\d+\.\d+-\d+)\b", _ft468ae))
                _miss468ae = [_i for _i in _ids468ae if _i not in _named468ae]
                # 逆向き (2026-12-08): FROM-1.0 が名指す番号が CHANGES に無い —— 項を消した・番号を振り直したのに古い番号が残る形
                _stale468ae = sorted(_named468ae - set(_ids468ae), key=lambda _x: tuple(map(int, re.split(r"[.-]", _x))))
                check(
                    not _stale468ae,
                    f"Check 468ae (逆向き): {_f10468ae.name} が名指す項の番号はすべて {_ch468ae.name} に在る",
                    f"Check 468ae (逆向き): {_f10468ae.name} が {_ch468ae.name} に無い項の番号を名指す: {_stale468ae[:12]}。項を消したか番号を振り直したなら、1.0 からの差の一覧の名指しも直す",
                    blocking=True,
                )
                check(
                    bool(_ids468ae) and not _miss468ae,
                    f"Check 468ae: {_f10468ae.name} が名乗る「every item」のとおり、{_ch468ae.name} の項 {len(_ids468ae)} がすべて名指されている",
                    (f"Check 468ae: {_f10468ae.name} は {_ch468ae.name} の「every item」を覆うと言うが、名指していない項が {len(_miss468ae)}: "
                     f"{_miss468ae[:12]}。採用で CHANGES に項を足したら、1.0 からの差の一覧にも同じ項を足すか、まとめる項に番号を書く"
                     if _ids468ae else f"Check 468ae: {_ch468ae.name} の項が 1 つも読めない（項の書き方を変えたなら正規表現を直す）"),
                    blocking=True,
                )
            else:
                check(False, "", f"Check 468ae: {_f10468ae.name} は {_ch468ae.name} の「every item」を覆うと言わない —— 照らさない（宣言の文を変えたなら正規表現を直す）", blocking=False)
        elif _ch468ae.exists():  # 段 6b で添える 1.0 からの差の一覧が作業場の版にまだ無い (本文が採用の後に書く・議題 78・80 の型)
            check(False, "", f"Check 468ae: {_ch468ae.name} は在るが {_f10468ae.name} が無い —— 採用で足した項を 1.0 からの差の一覧で照らせない（段 6b で添える冊）", blocking=False)

        # ── 468ad: §19 が「試作 Tnn で入った」と言う T が CHANGELIST に名指されている (2026-11-20) ──
        _u468ad = sorted((ROOT / "LICENSES").glob("ACD-1.*-UNIQUE-READING.md"))[-1:]
        # §19 の記録と同じ版の CHANGELIST を読む (2026-11-20 の確定の予行: 確定の後は §19 が確定した 1.4 の記録のまま、作業中の草案は
        #   1.5 になり、空の 1.5 の CHANGELIST と照らして T96〜T134 の 34 件を「名の無い T」と出した)
        _cl468ad = (_u468ad[0].with_name(_u468ad[0].name.replace("-UNIQUE-READING.md", "-CHANGELIST.md")) if _u468ad
                    else _dr468.with_name(_dr468.name.replace("-DRAFT.txt", "-CHANGELIST.md")))
        _in468ad = {_m.group(1) for _f in _u468ad for _l in _f.read_text(encoding="utf-8").splitlines() if _l.startswith("- §")
                    for _m in re.finditer(r"試作 (T\d+) で入った", _l)}
        # 台帳の版より後の版の CHANGELIST も読む (2026-11-24・fc): 台帳は確定した 1.4 の名のまま 1.5 の試作 (T135 など) も記録するので、
        #   1.4 の CHANGELIST だけと照らすと、1.5 で入った試作を「名の無い T」と出す (いまは該当 0 で緑だった)
        _v468ad = lambda _p: tuple(map(int, re.search(r"ACD-(\d+)\.(\d+)-", _p.name).groups()))
        _cls468ad = [_c for _c in sorted((ROOT / "LICENSES").glob("ACD-1.*-CHANGELIST.md"))
                     if _cl468ad.exists() and _v468ad(_c) >= _v468ad(_cl468ad)]
        _named468ad = {_x for _c in _cls468ad for _x in re.findall(r"\b(T\d+)\b", _c.read_text(encoding="utf-8"))}
        _miss468ad = sorted(_in468ad - _named468ad, key=lambda _x: int(_x[1:]))
        check(
            bool(_u468ad) and _cl468ad.exists() and not _miss468ad,
            f"Check 468ad: §19 が「本文に入った」と言う試作 {len(_in468ad)} 件が、すべて {' / '.join(_c.name for _c in _cls468ad)} に名指されている",
            (f"Check 468ad: §19 が「試作 Tnn で入った」と言うのに {' / '.join(_c.name for _c in _cls468ad)} に名の無い T: {_miss468ad}" if _u468ad and _cl468ad.exists()
             else "Check 468ad: §19 の記録 (ACD-1.N-UNIQUE-READING.md) か作業中の版の CHANGELIST が無い") +
            "。台帳が本文に入ったと言う試作は、変更の記録 (CHANGELIST の主表) に行を持つ",
            blocking=True,
        )

        # ── 468e: 草案が宣言する「まだ open な errata」が、errata の現物と一致すること ────
        # Check 468 は語数・条数・参照の解決を見るが、**草案が自分の*状態*について述べる文**は
        # 見ていなかった。実測 (2026-09-14): preamble の status block が
        # 「Still open in this draft, deliberately: E11 / E13 / E15 / E16」と述べ、
        # **4 件とも errata では閉じていた** —— E13 は 2026-09-10、E15 は 09-11、E16 は 09-13 から
        # 誤っており、**4 日間、提出される文書が自分の状態について偽の宣言を持っていた**。
        # **しかも「They are not oversights」と*意図的である*ことまで主張していた** ——
        # 直した項目について「わざと残した」と述べるのは、単に古いより悪い。
        # **これは「やることリストは、項目を消化した瞬間に古くなる」class の最も外へ出る面である**
        # (Check 469 が CHANGELIST について守っているのと同じ invariant を、**本文側**で守る)。
        _st468 = re.search(r"Still open in this draft[^:]*:(.*?)(?:cost\.|\n\n)", _t468, re.S)
        if _st468 is None:
            _bad468.append("preamble に「Still open in this draft」の宣言が無い "
                           "(宣言しないなら本 face を外すこと。黙って消さない)")
        else:
            _declared468 = set(re.findall(r"\bE\d+\b", _st468.group(1)))
            _erp468 = ROOT / "LICENSES" / "ACD-1.0.errata.md"
            if _erp468.exists():
                _ert468 = errata_text(ROOT / "LICENSES")
                _openset468 = set()
                for _ln468 in _ert468.splitlines():
                    _m468 = re.match(r"\|\s*\*{0,2}(E\d+)\*{0,2}\s*\|", _ln468)
                    if not _m468:
                        continue
                    # **「確定手順へ回した」は「閉じた」ではない。** E10 は 1.1 の descriptor が
                    # 存在しないので*ここでは*閉じられないだけで、欠陥としては残っている。
                    # 初版はこれを closed 扱いにし、**本 face が導入直後に自分の誤りを指摘した。**
                    # **版番号を決め打ちしない。** 1.1 を確定させた時点で作業場は 1.2 へ移り、
                    # **1.2 で閉じた entry が「まだ open」と読まれた**（2026-09-18 に実際に発火）。
                    if closure_matches(r"\d+\.\d+ 草案で閉じた", _ln468):
                        continue
                    _openset468.add(_m468.group(1))
                if _declared468 != _openset468:
                    _bad468.append(
                        f"preamble の「Still open」が errata と食い違う: "
                        f"宣言のみ {sorted(_declared468 - _openset468)} / "
                        f"errata のみ {sorted(_openset468 - _declared468)}")

        # ── 468i: この草案で閉じた errata が、すべて冒頭の変更一覧に載っていること ────────
        # 冒頭は「a list with entries in it is the whole of the difference」と自分で宣言している。
        # 実測 (2026-09-28): errata E34 は 2026-09-25 に「1.2 草案で閉じた」(§2.5 を +36 語で変更) のに
        # 変更一覧に無く、**3 日間、草案が自分と 1.1 の差について偽の宣言を持っていた**。
        # 468e は「まだ open」の側しか照合せず、閉じた側の記録漏れは見ていなかった (対になる face)。
        # **版番号を決め打ちしない** —— 草案の file 名から導出する (468e と同じ規律)。
        #   本体 (両向き・2026-11-15 に逆向きを足した) は _lib_draft_counts.errata_list_mismatch
        _mv468i = re.match(r"ACD-(\d+\.\d+)-DRAFT\.txt$", _dr468.name)
        if _mv468i:
            _bad468.extend(errata_list_mismatch(_t468.split(_sep468, 1)[0], _mv468i.group(1),
                                                ROOT / "LICENSES" / "ACD-1.0.errata.md"))

        # ── 468h: 版ごとの機械可読 descriptor が、この instrument の*唯一の制限*を述べること ──
        #   **`against.md` #59 / errata E10。** `reservationsAndLimits` は「しないこと」を 6 つ
        #   並べる一方、**この文書が現に持つ 1 つの制限**（改変テキストを名称・識別子の下で
        #   頒布しないこと・§16.4）に key が無かった。**descriptor だけを読む消費者は
        #   「何も制限しない」と結論する** ——著作物については真で、テキストについては偽である。
        #   **§6.5 の理由は両刃**（自動化システムが判定できない制限は、知らずに破られる）。
        #   1.1 では `reservationsAndLimits.textRedistribution` で閉じた。
        #   ⚠ **E10 は「版ごとに閉じ直す」種類**なので、**新しい版の descriptor を作る瞬間が
        #   再発の瞬間である。** そこを機械で押さえる。
        #   ⚠ **`ACD-1.0.machine.json` は対象外** —— **凍結された欠陥そのもの**であり
        #   （Check 453 が byte を pin している）、直すことは凍結の趣旨に反する。
        _desc468h = [p for p in sorted((ROOT / "LICENSES").glob("ACD-*.machine.json"))
                     if p.name != "ACD-1.0.machine.json"]
        _bad468h = []
        for _d in _desc468h:
            try:
                _j = loads_descriptor(_d.read_text(encoding="utf-8"))
            except Exception as _e:
                _bad468h.append(f"{_d.name}: 記述子 JSON を一意に読めない ({_e})")
                continue
            _r = _j.get("reservationsAndLimits")
            if not isinstance(_r, dict):
                _bad468h.append(f"{_d.name}: reservationsAndLimits が無い")
                continue
            _tr = _r.get("textRedistribution")
            if not isinstance(_tr, dict):
                _bad468h.append(f"{_d.name}: textRedistribution が無い "
                                "(§16.4 —— この文書が現に持つ唯一の制限)")
            else:
                _tx468h = _d.parent / _d.name.replace(".machine.json", ".txt")
                _want468h = clause_by_lead(_tx468h.read_text(encoding="utf-8"), TEXT_RULE_LEADS)[0] if _tx468h.exists() else None
                if not _want468h or str(_tr.get("clause", "")) != _want468h:
                    _bad468h.append(f"{_d.name}: textRedistribution.clause が "
                                    f"{_tr.get('clause')!r} (本文の再頒布を定める条は {_want468h!r})")
        if _bad468h:
            _bad468.append(f"descriptor が唯一の制限を述べていない: {_bad468h}")

        # ── 468f: 草案の冒頭が主張する「1.1 との同一性」が、すぐ下の変更一覧と整合すること ──
        # **2026-09-22 に外部の AI レビューが見つけた** (`against.md` #207)。status block が
        # *"It is at present identical to ACD-1.1 apart from the version number and the
        # identifiers that name it"* と述べたまま、**すぐ下に E22〜E30 の 9 件が並び、同じ
        # ヘッダが 5,051→5,207 語・78→80 条と申告していた。**
        # **468c は申告した数を守り、468e は open な errata の一覧を守っていたが、
        # 「自分は前版と同一である」という文だけは、どの face も見ていなかった。**
        # 害は文言ではない ——`ACD-1.1-SELF-AUDIT.md` の同一性監査が **この文を根拠として引いて
        # おり**、偽になった文の上に「§16.2 の変更は宣言済み」という結論が載っていた。
        # **⚠ 片側だけ禁じない。** 変更一覧が空のときに同一性の主張を*消して*黙らせるのも
        # 同じ drift なので、両向きで要求する（空なら述べよ・空でないなら述べるな）。
        _hdr468f = _t468.split(_sep468, 1)[0] if _sep468 in _t468 else _t468
        _blk468f = re.search(r"Changes in this draft[^:]*:(.*?)(?:\n  Still open|\Z)",
                             _hdr468f, re.S)
        if _blk468f is None:
            _bad468.append("冒頭に「Changes in this draft」の一覧が無い "
                           "(空でも見出しは残すこと。消して黙らせない)")
        else:
            # 末尾の語数・条数 bullet は変更ではないので数えない。
            _items468f = [_b for _b in re.findall(r"^    \* (.*)$", _blk468f.group(1), re.M)
                          if not re.search(r"words, \d+ clauses", _b)]
            _claim468f = re.search(r"is (?:at present )?identical to ACD-1\.\d", _hdr468f)
            if _items468f and _claim468f:
                _bad468.append(
                    f"冒頭が「1.1 と同一」と述べているのに変更一覧に {len(_items468f)} 件ある "
                    f"({_claim468f.group(0)!r})。**同一性の主張は一覧が空のときだけ真である。** "
                    "一覧に項目が在るなら「下に列挙した変更と版数識別子を除いて 1.1 の本文である」"
                    "の形にすること (`against.md` #207)")
            if not _items468f and not _claim468f:
                _bad468.append(
                    "変更一覧が空なのに、冒頭が 1.1 との同一性を述べていない。"
                    "**空であることは黙っていてよい理由ではない** ——読み手には "
                    "「まだ変えていない」と「記録が無い」の区別がつかない")

        # ── 468k: 「いまの作業場」を名乗る記述が、いまの草案を指していること ─────────────
        #   **2026-10-29 の内部矛盾の掃引で実測**: 1.3 を 10-25 に確定して作業場を 1.4 へ移したのに、
        #   「いまの作業場は `ACD-1.3-DRAFT.txt`」が 7 箇所に残っていた（英語の入口 `REVIEWERS.md` を
        #   含む）。**版を確定するたびに同じ所が古くなり、追記で直すのは 3 度目だった**（1.1→1.2→1.3）。
        #   現在形の言い回しだけを拾う（「作業場は … へ移した」のような経緯の記述は対象外）。
        #   **行の最後に現れる名前で判定する** —— 歴史を書き換えずに日付つきの追記で直した行
        #   （「いまの作業場は 1.3。2026-10-29 追記: … いまの作業場は 1.4」）を通すため。
        #   **2026-11-01 拡張**: 「いまは `ACD-1.3-DRAFT.txt`」という言い回し (「作業場は」を伴わない) が
        #   CHANGELIST と mirror 2 件に残っていた。語を「いまは」まで広げ、射程を docs/files/LICENSES/ と
        #   check module の mirror にも広げる (mirror は「この file は何か」を答える面で、古い版を指すと
        #   読み手を凍結済みの草案 pointer へ送る)。
        _pat468k = re.compile(
            r"(?:いまの作業場は|次版の草案（いまは|いまは|next version (?:happens|is drafted) in \[?)\s*\[?`(?:LICENSES/)?(ACD-[\d.]+-DRAFT\.txt)`")
        # **2026-11-01 拡張 2 (portfolio-bb の発見)**: 表の形 —— 第 1 セル (ラベル) に「作業場」、
        #   次のセルに草案名 —— を拾っていなかった。faq.md の C 表の「| 次版の草案（作業場） |
        #   `LICENSES/ACD-1.3-DRAFT.txt`」が 1.3 確定から 7 日間古いままで、本 face の docstring が
        #   「権威」と呼ぶ README.md の「| **次版の草案（作業場）** |」行そのものが射程外だった。
        #   ラベルが第 1 セルにある行だけを見る (説明のセルに「作業場」が出る行は対象外)。
        _pat468k_tbl = re.compile(
            r"^\|\s*[^|\n]*作業場[^|\n]*\|\s*\[?`(?:LICENSES/)?(ACD-[\d.]+-DRAFT\.txt)`")
        _stale468k = []
        for _p468k in (sorted((ROOT / "LICENSES").glob("*.md"))
                       + sorted((ROOT / "docs" / "files" / "LICENSES").glob("*.md"))
                       + sorted((ROOT / "docs" / "files" / ".github" / "scripts").glob("checks_license_*.md"))):
            for _n468k, _ln468k in enumerate(_p468k.read_text(encoding="utf-8").splitlines(), 1):
                _hits468k = _pat468k.findall(_ln468k) + _pat468k_tbl.findall(_ln468k)
                if _hits468k and _hits468k[-1] != _dr468.name:
                    _stale468k.append(f"{_p468k.relative_to(ROOT).as_posix()}:{_n468k} → {_hits468k[-1]}")
        if _stale468k:
            _bad468.append(
                f"468k: 「いまの作業場」が現在の草案 {_dr468.name} を指していない: {_stale468k}。"
                "**版を確定したら、現在形で作業場を名指す記述をすべて追従させる**"
                "（歴史の文は書き換えず、日付つきの追記で最後に現在の名前を置く）")

        # ── 468p: 凍結した草案の pointer が「次版の作業場は X」と断定するなら、X がいまの草案であること ──
        #   portfolio-25 が 2026-11-02 に手で見つけた形の機械化。1.2 の pointer は「Work on the next version
        #   happens in LICENSES/ACD-1.3-DRAFT.txt」と述べたまま、10-25 の 1.3 確定でその指し先自体が pointer
        #   になり **8 日間偽だった**。468k は LICENSES/*.md のバッククォート付きの名前しか見ないので、
        #   `.txt` の pointer stub は射程外だった。pointer は鎖の環（「次版は X で起草された。X が確定済み
        #   なら X がいまの作業場を述べる」）で書けば版を確定しても偽にならないので、断定形を禁じるのでは
        #   なく、断定形が残っているならその指し先が作業中の草案であることを求める（1.4 確定の日に新しく
        #   できる pointer が断定形で書かれた場合もここで止まる）。空白を正規化してから読む（80 桁の
        #   折り返しで "happens in" と名前が行をまたぐ）。
        _stale468p = []
        for _p468p in sorted((ROOT / "LICENSES").glob("ACD-*-DRAFT.txt")):
            _tp = _p468p.read_text(encoding="utf-8")
            if "HAS BEEN FROZEN" not in _tp.split("\n", 1)[0]:
                continue
            for _x468p in re.findall(r"Work on the next version happens in (?:LICENSES/)?(ACD-[\d.]+-DRAFT\.txt)",
                                     " ".join(_tp.split())):
                if _x468p != _dr468.name:
                    _stale468p.append(f"{_p468p.name} → {_x468p}")
        if _stale468p:
            _bad468.append(
                f"468p: 凍結した草案の pointer が、作業中の草案 {_dr468.name} ではないものを次版の作業場と断定している: "
                f"{_stale468p}。**pointer は鎖の環で書く**（「次版は X で起草された。X が確定済みなら X がいまの"
                "作業場を述べる」）—— 断定形は次の確定の日に必ず偽になる")

        # ── 468u: 理由の文を外した §2.8 / §12.4 の効果を支える 2 つの目印が在ること ──────────
        #   B3 / B13 の明瞭化 (2026-11-04・CLARITY-TRIAL 試作 e・#2396) で §2.8 と §12.4 の理由の文を対で外した。
        #   効果の保存は 2 つに依拠する: (i) §5.3 と §12.4 が人を §2.8 から借り (*"the persons Section 2.8 names"*)、
        #   限度を §2.8 と同じ語 (*"to the fullest extent the law permits"*) で持つこと (§5.3 / §12.4 からの反対解釈を封じる・
        #   理由の文が担っていた働き。2026-11-16 の T74〜T76 で、§2.8 の末文「Neither Section 5.3 nor Section 12.4 narrows
        #   this Section.」から、列挙と限度を 1 つにする形へ移した) / (ii) §15.5 の
        #   "\"person\" includes an entity" (E58・§12.4 の公的機関と §2.8 の会社の譲受人を person に含める)。
        #   短くする圧力でどちらかが黙って落ちると、外した理由の文の働きが本文から消える (468d / 468m と同じ marker 検査)。
        #   **2026-11-04 追加 (portfolio-25 の提案)**: B10 の立証 (gap-measurements.md §1.133・#2403) は
        #   「§8.4 の範囲 + 条件なし + 終了なし」の 3 つが同時に在ることに依拠する。承認済み 141 本のうち
        #   作品を超える対象への特許許諾と条件の不在を同時に持つものは 0 本で、これが唯一の立証済みの効果である。
        #   短くする圧力で次の 3 句のどれかが落ちると、その効果が ERROR 無しで消える:
        #   §8.4 "resulting from Computational Use of the Work" (結果に届く) / §8.4 "deliberately absent" (内容限定を外す) /
        #   §8.2 "not terminable by the Dedicator on any ground" (終了なし)。
        _lack468u = []
        for _sec468u, _mk468u in EFFECT_MARKERS_468U:
            _m468u = re.search(r"^  " + re.escape(_sec468u) + r"\s.*?(?=^  \d+\.\d+\s|^\d+\.\s)", _t468, re.M | re.S)
            if not _m468u or _mk468u not in " ".join(_m468u.group(0).split()):
                _lack468u.append(f"§{_sec468u}: {_mk468u!r}")
        if _lack468u:
            _bad468.append(f"468u: 明瞭化・短縮で効果の根拠が落ちた: {_lack468u} "
                           "(§2.8 / §15.5 は CLARITY-TRIAL 試作 e の効果の保存、§8.4 / §8.2 は B10 の立証 "
                           "gap-measurements.md §1.133 が依拠する句)")

        # ── 468t: frontmatter の canonical-ref が、凍結済みの草案 pointer を「読み先」として指さない ──
        #   468p の frontmatter 版 (portfolio-25 の提案・2026-11-04)。bb の #2374 で SELF-AUDIT の mirror が
        #   pointer になった ACD-1.3-DRAFT.txt を指しており、#2377 で同形の 3 か所が直った。468k は本文の
        #   言い回ししか見ず、frontmatter は射程外だった (本文だけを読む人には見えない場所)。
        #   除外は 2 つ: mirror の `file:` 自身が pointer の草案 (鎖の次の環を指すのは正当) / rounds/ 配下
        #   (当時レビューされた草案の記録で、書き換えれば履歴を偽る)。
        _frozen468t = {_p.name for _p in (ROOT / "LICENSES").glob("ACD-*-DRAFT.txt")
                       if "HAS BEEN FROZEN" in _p.read_text(encoding="utf-8").split("\n", 1)[0]}
        _stale468t = []
        for _f468t in sorted((ROOT / "LICENSES").glob("*.md")) + sorted(
                (ROOT / "docs" / "files" / "LICENSES").rglob("*.md")):
            _rel468t = _f468t.relative_to(ROOT).as_posix()
            if "/rounds/" in _rel468t:
                continue
            _t468t = _f468t.read_text(encoding="utf-8")
            if not _t468t.startswith("---"):
                continue
            _fm468t = _t468t.split("---", 2)[1]
            _own468t = re.search(r"^file:\s*(\S+)", _fm468t, re.M)
            if _own468t and re.search(r"ACD-\d+\.\d+-DRAFT\.txt$", _own468t.group(1)):
                continue
            _cr468t = re.search(r"^canonical-ref:(.*)$", _fm468t, re.M)
            for _d468t in sorted(set(re.findall(r"ACD-\d+\.\d+-DRAFT\.txt", _cr468t.group(1) if _cr468t else ""))):
                if _d468t in _frozen468t:
                    _stale468t.append(f"{_rel468t} → {_d468t}")
        if _stale468t:
            _bad468.append(
                f"468t: frontmatter の canonical-ref が、凍結済みの草案 pointer を読み先として指している: {_stale468t}。"
                "pointer は本文を持たない —— 読み先は確定版 (ACD-X.Y.txt) か、いまの草案へ")

        # ── 468q: 冒頭の箇条が「Sections A, B, C が使う句」として引く句を、各条が実際に含むこと ──
        #   portfolio-25 が 2026-11-02 に手で見つけた形の機械化 (#2238)。§16.6 の箇条は
        #   "no one in respect of the Work" を 10.1 / 10.4 / 11.4 が使う句と述べていたが、3 条が使うのは
        #   限定句 "in respect of the Work" だけだった。変更の理由を「既存の条と語を揃えた」と説明する
        #   箇条は、その主張自体が誤っていても語数申告 (468n) にも名指し (468n (a)) にも引っかからない。
        #   空白を正規化した冒頭で、"Sections? <列挙> uses?" の直前 60 字以内にある**最も近い**引用句を
        #   拾う (引用符をまたがないので最寄り)。「the phrase Sections …」型だけに絞ると、#2238 後の
        #   「the limit "…" that Sections … use」が射程外になり黙って緑になるので、この広さにした。
        _hdr468q = " ".join(_t468.split(_sep468, 1)[0].split())
        _body468q = _t468.split(_sep468, 1)[1] if _sep468 in _t468 else _t468
        _cl468q = {k: " ".join(v.split()) for k, v in re.findall(
            r"^  (\d+\.\d+)\s+(.*?)(?=^  \d+\.\d+\s|^\d+\.\s|\Z)", _body468q, re.M | re.S)}
        _miss468q = []
        for _m468q in re.finditer(r"\"([^\"]+)\"[^\"]{0,60}?\bSections? ((?:\d+\.\d+(?:,? and |, )?)+) uses?\b",
                                  _hdr468q):
            for _s468q in re.findall(r"\d+\.\d+", _m468q.group(2)):
                if _m468q.group(1) not in _cl468q.get(_s468q, ""):
                    _miss468q.append(f"§{_s468q} に {_m468q.group(1)!r} が無い")
        if _miss468q:
            _bad468.append(
                f"468q: 冒頭の箇条が「その条が使う句」として引く句を、条の本文が含まない: {_miss468q}。"
                "**語を揃えたという説明は、揃えた先の条を開いて確かめる**")

        # ── 468n / 468s / 468 (定義語) / 468 (§0d): 本体は _lib_draft_468n.changes_faces (2026-12-04 に無改変で移した・予算 900)
        from _lib_draft_468n import changes_faces as _faces468n
        _b468n, _comps468nb, _uses468d = _faces468n(ROOT, _dr468, _t468, _sep468)
        _bad468 += _b468n

        # ── 468m: §16.4 が「1 識別子 = 1 固定本文」を Steward 例外の中でも保つこと ─────────────
        #   2026-11-01、外部 AI の敵対的レビュー (against.md #279) が、§16.4 の Steward 例外は版番号の
        #   変更を求めておらず、Steward なら同じ識別子で別本文を出せる —— 同じ文が述べる目的
        #   (each name and identifier ... one fixed text) と矛盾する、と指摘し、25 が
        #   "only as a new version under a version number and identifier that no earlier text has borne"
        #   を足して直した。凍結 (Check 453) と SPDX の stable text はこの保証に依拠するので、
        #   短くする圧力で**黙って落ちる**のを止める (468d と同じく文言は縛らず、marker の存在だけを見る)。
        #   2026-11-24 (1.5 の書き直し・議題 15): 目的の句 "so that each name … one fixed text" は外れ、文が
        #   "under a version number that no earlier text published by a Steward, other than a draft identified as such, has borne." で
        #   終わる。終わりの "." まで固定し、後ろに例外を足せないようにする。
        _n468m, _b468m = clause_by_lead(_t468, TEXT_RULE_LEADS)
        _s468m = " ".join(_b468m.split())
        _lack468m = [_k for _k in ("a new version that the Steward publishes under a version number and identifier that no earlier text", "has borne.")
                     if _k not in _s468m]
        if _lack468m:
            _bad468.append(f"468m: §{_n468m} から「1 識別子 = 1 固定本文」の保証が欠けている: {_lack468m} "
                           "(Steward 例外が同じ識別子で別本文を出せる形に戻っていないか)")
        #   **例外句の形も固定する (2026-11-02)。** 1.4 草案は 25 が自分の後継を作る手順に当てて
        #   草案の例外を足した (PR #2205・後継の公開草案が同じ識別子を名乗るため)。2026-11-06 に
        #   修飾語の付き先を直し、"no earlier text" と "has borne" の間へ移した。目印の存在だけを見る形では、
        #   この例外が後から広げられても (「a draft or a corrected text」等) 黙って通る。目印の間に
        #   置けるのは、この 1 句か何も無いかのどちらかに限る (例外を消して厳しくするのは通す)。
        #   "has borne" の後ろも見る (5a の相互検証・2026-11-06): 間の区間だけでは、例外を後ろへ戻して広げても
        #   正しい句の後ろに足しても通った。文の形が読めないときも黙って通さない。
        _mx468m = re.search(r"no earlier text(.*?)has borne(.*?)\.", _s468m)
        if not _mx468m:
            _bad468.append(f"468m: §{_n468m} の 'no earlier text … has borne.' の形が読めない")
        #   2026-11-09 (T47): 数える「先の本文」を Steward が公表したものに限った。違反者が先に
        #   同じ識別子で配った改変版が Steward の番号を塞がないようにするためで、Steward 自身が同じ
        #   識別子で別本文を出せないことは変わらない (1 識別子 = 1 固定本文は Steward の本文の間で保つ)。
        #   2026-11-09 (T49): 譲渡のあと (§16.5・T45) の Steward が前の Steward の公表した番号を使えないよう、
        #   "the Steward or a former Steward has published" の形も許す。
        #   "published by a Steward" は冠詞が不定なので、前の Steward の本文も数える (2026-11-24・T49 と同じ射程)。
        elif (_mx468m.group(1).strip(" ,") not in ("published by the Steward or a former Steward",
                                                    "published by the Steward or a former Steward, other than a draft identified as such")
              or _mx468m.group(2).strip(" ,")):
            _bad468.append(f"468m: 例外句が変わった: {(_mx468m.group(1) + '|' + _mx468m.group(2)).strip(' ,|')!r} "
                           "(許すのは 'published by the Steward or a former Steward' と、その後の 'other than a draft identified as such' だけ。広げると 1 識別子 = 1 固定本文が崩れる)")

        # ── 468l: 草案の全行が 80 桁以内であること ─────────────────────────────────────
        #   1.0 は全行 ≤80 で、本文は `-` × 80 の区切り線と同じ幅で組まれている。1.1 / 1.2 / 1.3 は
        #   語を足した行が 81〜90 桁のまま確定し、凍結で直せなくなった (2026-11-01 実測・1.4 草案にも
        #   §4.2 の 119 桁を含む 3 行があり、portfolio-25 が語を変えずに折り返した・PR #2048)。
        #   **語を足すたびに起きる class** なので、確定前の草案でだけ止める (凍結版は対象外)。
        _wide468l = [f"L{_i}({len(_l)})" for _i, _l in enumerate(_t468.splitlines(), 1) if len(_l) > 80]
        if _wide468l:
            _bad468.append(f"468l: 80 桁を超える行がある: {_wide468l}。語を変えずに折り返せ "
                           "(確定すると凍結で直せなくなる)")

        # ── 468o: licence (名詞) / license (動詞) の語形が前の語と合っていること ──────────────
        #   本文は名詞を licence、動詞を license と書き分けている。1.1 の E15 修正で §8.4 に
        #   "it does not licence a claim" (動詞の位置に名詞形) が入り、1.1〜1.3 は凍結で直せない
        #   まま確定した (2026-11-02 に 25 が全版の語形を前の語ごとに数えて発見・PR #2197)。
        #   差分のレンズ (468n) も語数照合も**同じ語数の綴り違い**は原理的に拾わない。
        #   誤検出は実測した: 規則をそのまま当てると 1.4 草案の OSAID の逐語引用 "a license" に
        #   当たるので、**二重引用符の中**と**全大文字の語** (`LICENSE` という file 名・見出し) は除く。
        #   除外後、全 7 版 (凍結 4 + 草案 3) で当たるのは凍結版の 1.1〜1.3 の §8.4 だけで、それが
        #   凍結版を対象にしない理由である (確定前の草案でだけ止める)。
        _f468o = re.sub(r'"[^"]*"', " ", " ".join(_t468.split()))
        _bad468o = (
            [_m.group(0) for _m in re.finditer(
                r"\b(?:not|to|may|can|cannot|shall|will|does|do|must|could|would|should|might) licence\b",
                _f468o, re.I)]
            + [_m.group(0) for _m in re.finditer(
                r"\b(?:the|a|an|this|that|any|every|each|its|their|such|no) license\b", _f468o, re.I)
               if not _m.group(0).split()[-1].isupper()]
        )
        if _bad468o:
            _bad468.append(f"468o: licence (名詞) / license (動詞) の語形が前の語と合わない: {_bad468o}")

        # ── 468y / 468z の本体は _lib_draft_faces.faces_468yz (2026-11-23 に移した・checks_license_draft.py が 933 行で advisory を越えた)
        #   468y: 試作で「変えない」「退けた」とした条の、逐条の下書きの行がその試作に触れていること (portfolio-aa の依頼・2026-11-11)
        #   468z: CHANGELIST の記述子の下書き (と 1.5 からの「## 記述子の候補」) が引く条と逐語が、草案に実在すること (aa の問い・2026-11-11)
        from _lib_draft_faces import faces_468yz, selftest_468y
        _b468yz, _pairs468y, _n468z, _u468z = faces_468yz(ROOT, _dr468, _cl468, _t468)
        _bad468 += _b468yz
        _bad468 += selftest_468y()[0]  # 対象版・行の一意性・照合対象 0 組の対照 (一時 LICENSES のみ)
        _cltxt468z = _dr468.with_name(_dr468.name.replace("-DRAFT.txt", "-CHANGELIST.md"))  # 468x も読む

        # ── 468v: 草案の冒頭が述べる最新の凍結版・適用中の版・pin された版の一覧が実物と合う ─────────
        #   版を確定して次の草案を作る日に、この 1 段落の書き換えを忘れても無音だった (2026-11-06 の予行で
        #   「最新の凍結版は前の版」と述べる草案を入れても全部緑)。冒頭は確定の日にしか動かない。
        _h468v = " ".join(_t468.split(_sep468, 1)[0].split())
        _fz468v = sorted(((int(_m.group(1)), int(_m.group(2))) for _m in
                          (re.match(r"ACD-(\d+)\.(\d+)\.txt$", _p.name) for _p in (ROOT / "LICENSES").glob("ACD-*.txt")) if _m))
        _fzs468v = [f"ACD-{_a}.{_b}" for _a, _b in _fz468v]
        _ml468v = applied_acd_match((ROOT / "LICENSE").read_text(encoding="utf-8"))
        _ms468v = re.search(r"The latest frozen text is (ACD-\d+\.\d+) \(LICENSES/(ACD-\d+\.\d+)\.txt\), "
                            r"and the licence that covers this repository is (ACD-\d+\.\d+)\.", _h468v)
        _mp468v = re.search(r"((?:ACD-\d+\.\d+(?:, | and ))+ACD-\d+\.\d+) are pinned", _h468v)
        if not _ms468v or not _mp468v:
            _bad468.append("468v: 冒頭に最新の凍結版・適用中の版・pin された版の文が無い (消して黙らせない)")
        else:
            if {_ms468v.group(1), _ms468v.group(2)} != {_fzs468v[-1]}:
                _bad468.append(f"468v: 冒頭の最新の凍結版 {_ms468v.group(1)} が実物 {_fzs468v[-1]} と違う")
            if not _ml468v or _ms468v.group(3) != _ml468v.group(1):
                _bad468.append(f"468v: 冒頭の適用中の版 {_ms468v.group(3)} が LICENSE と違う")
            if re.findall(r"ACD-\d+\.\d+", _mp468v.group(1)) != _fzs468v:
                _bad468.append(f"468v: 冒頭の pin された版の一覧が実物 {_fzs468v} と違う")

        # ── 468w: errata の各行が「N.M draft」として引く逐語が、その版の本文に在ること ─────────────
        #   portfolio-00 / aa の依頼 (2026-11-11)。草案の文が試作 (T34〜T52) で変わったのに、errata の修正の列は
        #   採った日の文を「1.4 draft」として引き続け、10 件がいまの草案に無かった (PR 2801 / 2804 / 2806 で
        #   "as adopted on YYYY-MM-DD" へ直した)。照合先は、その版の草案が作業中ならその草案、凍結済みなら凍結した
        #   本文 (確定の日に向け直す作業が無い)。"draft" の後 200 字以内の最初の *"…"* を取り、"…" で切った
        #   全断片が本文に同じ順序・単語境界で在ること。"as adopted"・行番号 ("line 280")・"earlier version" の説明は除く
        _n468w, _miss468w = errata_draft_quote_misses(ROOT / "LICENSES", _dr468)   # 照合は _lib_dossier.py (468a と共有)
        if not _n468w:
            _bad468.append("468w: errata から「N.M draft」の後の逐語を 1 件も読めない (読めないまま黙らせない)")
        elif _miss468w:
            _bad468.append(f"468w: errata が「N.M draft」として引く逐語が、その版の本文 (作業中の草案か凍結した本文) に無い: "
                           f"{_miss468w}。草案の文が後で変わったなら、採った日の文は \"N.M draft as adopted on YYYY-MM-DD:\" と書き、"
                           "いまの文を足す")

        # ── 468a: ドシエ (作業記録と errata を除く) が「N.M 草案 / draft」として引く逐語が、いまの草案に在ること ──
        #   portfolio-00 の提案 (2026-11-12): 日付つきの注記が後の試作で古くなる型 (11-12 に register で 3 か所・入口で 3 か所)
        _n468a, _miss468a = dossier_draft_quote_misses(ROOT / "LICENSES", _dr468.name.split("-")[1], _t468)
        if _miss468a:
            _bad468.append(f"468a: ドシエが草案として引く逐語が、いまの草案に無い: {_miss468a}。採った日の文なら \"as adopted on "
                           "YYYY-MM-DD\" と書くか、いまの語を並べる")

        # ── 468x: 草案の CHANGELIST の主表の After が、いまの草案に在るか、後の書き換えの記録を持つこと ────────
        #   portfolio-aa の依頼 (2026-11-11)。「何を変えるか」の列の *"…"* のうち直後が「へ」のものを After、
        #   「を」のものを Before とし、** と \" を外して空白を正規化する。After は (1) いまの草案に在る、
        #   (2) 主表の後の行の Before が同じ文を引く (後で書き換えた記録が主表に在る)、(3) 同じ行に「再改」、
        #   のどれかを満たすこと。連鎖を主表の外 (試作の表) まで広げると「主表に書かずに草案を変えた」を見逃す
        _cl468x = _cltxt468z
        _rows468x = []
        if _cl468x.exists():
            _ls468x = _cl468x.read_text(encoding="utf-8").split("\n")
            _h468x = next((_k for _k, _x in enumerate(_ls468x) if _x.startswith("|") and "何を変えるか" in _x), None)
            for _x in (_ls468x[_h468x + 2:] if _h468x is not None else []):
                if not _x.startswith("|"):
                    break
                _rows468x.append(_x)
        _nm468x = lambda _q: " ".join(_q.replace("**", "").replace('\\"', '"').split()).strip(" ,;.")
        # 2026-11-11 (aa の拡張案): 「*"…"* を足す」の引用も After と同じに扱い、「*"…"* を外す」の引用は
        #   その行の「対象」の条 (§N.M) の本文から消えていることを見る (外した語句は他の条に正当に残りうる:
        #   "in whole or in part" は §1.3 から外したが §8.4 と §12.6 に在る)。条を名指さない行は外す側を見ない。
        #   印の語は aa が使う「後の行で再改」「次の行で再改」「後の行で外した」
        _mk468x = ("再改", "後の行で外した")
        _cls468x = dict(zip(*[iter(re.split(r"(?m)^  (\d+\.\d+) ", _t468)[1:])] * 2))
        _parsed468x = []
        for _x in _rows468x:
            _c = re.split(r"(?<!\\)\|", _x)
            _w = _c[2] if len(_c) > 2 else ""
            _sp = [(_m.end(), _m.group(1)) for _m in re.finditer(r'\*"(.+?)"\*(?!\*)', _w)]
            _parsed468x.append((_c[1].strip() if len(_c) > 1 else "", _x,
                                [_nm468x(_q) for _e, _q in _sp if re.match(r"\s*を", _w[_e:])],
                                [_q for _e, _q in _sp if re.match(r"\s*へ|\s*を(?:[^。|]{0,12})?足", _w[_e:])],
                                [_q for _e, _q in _sp if re.match(r"\s*を(?:[^。|]{0,12})?(?:外|削|消|落と)", _w[_e:])]))
        # 本文 (区切り線の後) だけで照らす (2026-11-23・fc): _t468 は冒頭の変更の一覧 (CHANGES-ACD-N.M.txt) も含み、一覧は After を
        #   逐語で引くので、本文から After が消えても一覧の引用で「在る」になり、468x は鳴らなかった (1.5 の T135 の mutation で実測)
        _flat468x = _quote_body(_t468)
        _n468x, _miss468x = 0, []
        for _k, (_key, _row, _bef, _aft, _rem) in enumerate(_parsed468x):
            _later = " ".join(" ".join(_p[2]) for _p in _parsed468x[_k + 1:])
            _laterpos = " ".join(_nm468x(_q) for _p in _parsed468x[_k + 1:] for _q in _p[3])
            _marked = any(_m in _row for _m in _mk468x)
            for _a in _aft:
                _n468x += 1
                _a = _nm468x(_a)
                _lack = [_y for _y in _parts(_a) if not _draft_quote_present(_y, _flat468x)]
                _chained = bool(_lack) and all(_draft_quote_present(_y, _later) for _y in _lack)
                if not _draft_quote_present(_a, _flat468x) and not _chained and not _marked:
                    _miss468x.append(f"{_key[:30]}: {(_lack[0] if _lack else _a)[:50]!r}")
            _nums = re.findall(r"§(\d+\.\d+)", _key)
            for _r in _rem:
                _q = _nm468x(_r)
                _body = " ".join(" ".join(_cls468x.get(_n, "").split()) for _n in _nums)
                if _nums and len(_q) > 15 and _q in _body and _q not in _laterpos and not _marked:
                    _miss468x.append(f"{_key[:30]}: 外したはずの {_q[:50]!r} が §{'/§'.join(_nums)} に残る")
        if not _n468x and draft_has_changes(_t468):  # 確定の直後 (変更 0 件) は主表が空で正しい (2026-11-15 の試走)
            _bad468.append(f"468x: {_cl468x.name} の主表から After (*\"…\"* へ) を 1 件も読めない (読めないまま黙らせない)")
        elif _miss468x:
            _bad468.append(f"468x: {_cl468x.name} の主表の After が、いまの草案に無く、後の行の Before にも「再改」の印にも無い: "
                           f"{_miss468x}。草案の文を後で変えたなら、主表に行を足すか、元の行に「後の行で再改」と書く")

        check(
            not _bad468,
            # 面ごとの件数も出す (2026-11-12・portfolio-aa の依頼): 草案を動かした人が、自分の数 (After の数・
            #   試作と逐条の組・記述子の下書きの参照) と照合できるように。0 件の面は上で RED にしてある
            (f"Check 468: 次版草案が自分を述べ内部的に健全 ({len(_cl468)} 条 / {len(_lic468.split())} 語 / "
             f"468w errata の草案の逐語 {_n468w} 件・468x 主表の After {_n468x} 件 "
             f"({sum(1 for _p in _parsed468x if _p[3])} 行)・468y 試作と逐条の組 {_pairs468y} 件・"
             f"468z 記述子の下書きの参照 "
             f"{'—' if _n468z is None else f'{_n468z} 件 (異なる条 {len(_u468z)})'}・"
             f"468n 箇条のまとまり {len(_comps468nb)} (最大 {max((_c[2] for _c in _comps468nb), default=0)} 箇条)・"
             f"定義語 {len(_uses468d)} (定義の外の最少 {min(_uses468d.values(), default=0)} 回))"),
            (f"Check 468: 次版草案に問題がある: {_bad468}。**草案は 1.0 と書式が同じで条番号だけ"
             "ずれているので、取り違えると凍結中の提出物について誤った条番号を引くことになる。**"
             "自分が何であるかを本文に述べ、1.0 について測っている性質を同じ形で保つこと"),
            blocking=True,
        )
    else:
        # **2026-09-26: 草案が無いとき、Check 468 は OK も ERROR も出さずに消えていた。**
        # `ACD-1.1-CHANGELIST.md` §0.13 は「確定して DRAFT を消すと file が無くなる」ので RED になると
        # 書いていたが、実装は `if exists` だけで else が無く、**確定の日に次版の検査が黙って止まる**
        # 形だった（草案を退避して実測: 468 の行が出力から消え、他の Check が参照切れを偶然拾うだけ）。
        # 決めてあること（§0.13）は「次版の作業場は常に 1 つ」なので、無いことは誤りとして止める。
        # path は導出なので、確定時に向け直す作業は無い (2026-11-01)。
        check(
            False,
            "",
            (f"Check 468: 作業中の草案 (pointer でない `LICENSES/ACD-*-DRAFT.txt`) が 1 つに定まらない: "
             f"{[_p.name for _p in _cands468] or 'ひとつも無い'}。**次版の作業場は常に 1 つ**"
             "（`ACD-1.1-CHANGELIST.md` §0.13）。確定した草案は「HAS BEEN FROZEN」の pointer に置き換え、"
             "次の草案を 1 つだけ置くこと。**黙って検査を止めない** ——草案が無いと "
             "468 は以前 OK も ERROR も出さずに消えていた"),
            blocking=True,
        )
