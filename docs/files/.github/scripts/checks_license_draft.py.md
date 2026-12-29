---
file: .github/scripts/checks_license_draft.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/check_repository_consistency.py (集約器) / LICENSES/ACD-1.3-DRAFT.txt (検査対象) / docs/architecture/check-repository-consistency-map.md (全 Check の一覧)
---

# .github/scripts/checks_license_draft.py

## What

**次版の草案（どの file かは導出する —— 「HAS BEEN FROZEN」の pointer でない `LICENSES/ACD-*-DRAFT.txt` がちょうど 1 つ。0 個 / 2 個以上は RED）だけを検査する consistency Check module。**
Check **468**（草案が NOT IN FORCE / NOT SUBMITTED / NOT APPLIED を述べること・純 ASCII・節の連番・
参照の解決・申告語数と条数の一致・ヘッダの箇条書き・descriptor の記述ほか）を持つ。

**468i**（2026-09-28）: errata が「この草案で閉じた」とする entry が、すべて冒頭の変更一覧に載ること。冒頭は「一覧が差分のすべて」と宣言しており、E34（§2.5 を +36 語で変更）が 3 日間一覧から漏れていた。468e（まだ open な側）の対になる face。
**468p**（2026-11-02）: 凍結した草案の pointer stub が "Work on the next version happens in X" と断定するなら、X が作業中の草案であること（1.2 の pointer が 1.3 確定後 8 日間偽だった・468k は `.md` しか見ない）。468j〜468o を含む face の一覧の権威は module の docstring inventory。
**468q**（2026-11-02）: 冒頭の箇条が「Sections A, B, C が使う句」として引く句を各条の本文が実際に含むこと（§16.6 の箇条の誤った帰属・25 が #2238 で修正）。
**468w / 468a / 468x の逐語照合**: `_lib_dossier.py` が、省略の前後の短い語も含めた全断片を同じ版の本文に順序と単語境界を保って当てる。原文が欠けた引用を対象数から落とさず、冒頭の状態の注記や END OF TERMS 後の記録を根拠にしない。468x の主表 After も同じ照合を使い、短い否定語を落とさない。欠けた断片を後続 Before が引く場合と明示した再改の印は従来どおり扱い、削除側の条件は変えない。
**OK 行の面ごとの件数**（2026-11-12・portfolio-aa の依頼）: 468 の OK 行は条数・語数に加えて、468w（errata が「N.M draft」として引く逐語の件数）・468x（主表の After の件数と、それを持つ行数）・468y（試作と逐条の組）・468z（記述子の下書きが引く条の参照の件数と、異なる条の数。下書きの節が無い版は「—」）を出す。草案を動かした人が自分の数と単位をそろえて照合できるように、件数には単位を添える。
**468y の対照**（2026-11-30）: `_lib_draft_faces.selftest_468y()` の一時 `LICENSES` の 22 対照を既存 Check 468 内で実行する。逐条の対象版・分冊・行の一意性を確認し、将来版や古い版の行、重複行の最後だけを拾って成功する退行を止める。照合対象が 0 組の新規試作では、逐条が未作成でもこの理由ではエラーにしない。実データの正当性や意味の判定を自己試験へ広げない。
**468r**（2026-11-12・portfolio-aa の §14.29）: 作用の条（第 1 条〜END OF TERMS）に、後で偽になりうる「いまの状態」の語（*unresolved* / *currently* / *not yet* など）を置かない。T54 で外した §8.4 の「法は未決」の文の型。語の一覧と、句で持つ除外（§1.5 の *presently known/subsisting*・§6.1/§6.2/§7.2 の *so far as*・§6.4 の *not decided here*・§6.5 の過去の観察）は `_lib_draft_markers.py` が権威で、除外の句が条から消えたら RED。同じ日に 468u の目印の一覧もそこへ移した（`measure_clause_overlap.py --guard` と共有・この module は 918 行になるところを 874 行に）。逆側: 語の一覧に無い言い方と、目的の句が法の状態を前提にする型（aa の T55 の記録）は見えない。
**⚠ 既知の表記上の重複**: code 内の section コメントで `468f` が 2 箇所（ヘッダの箇条書き / 冒頭の同一性主張）に使われている。他文書と mutation 名が番号で参照している可能性があるので、改名はせずここに記録する。

## Why

`checks_license_submission.py` が 801 行になり Check 52 の advisory (800) を越えた（2026-09-24）。
**予算を上げず、テーマで分けた。** あちらは**審査者がいま受け取る面**を守り、壊れたときの損害は
「審査者が誤った物を読む」。こちらは**まだ誰にも渡していない草案**を守り、損害は
「確定の日に、誤った状態の草案から版を切る」。

## How

- 集約器の `CHECK_SOURCE_FILES` に登録し `_checks_license_draft.run(_ctx)` で呼ぶ（Check 431 が実在 ⟺ 登録 ⟺ 実行を強制）
- `run(ctx)` は `ROOT` と `check` だけを bind する。**移動は逐語**で、条文ロジックは 1 バイトも変えていない
  （移動元が module 先頭で import していた `json` を持ってくるのを忘れ、468 が「descriptor を JSON として読めない
  (NameError)」と**誤った理由で**RED になったのを実行して捕まえた）

468h の記述子は共有 `loads_descriptor` で読む。同じ object の重複メンバーがあれば、最後の textRedistribution 等だけを採用して正常とせず、入力の衝突を報告する。

## Constraints

- 2026-12-23: 版の pointer と作業場の 4 面（468k・468p・468t・468v）の本体は `_lib_draft_pointers.py` に在る（863 → 769 行）。見出しと呼ぶ順はここに残したので、誤りの文とその順は移す前と同じ。
- CLAUSE-MAP は共通の読み手で全行を検証する。対応表が無い版と、不正な表が在る版を区別し、後者を468nの誤りに残す。`_lib_clause_map.clause_map_self_test` の32条件も同じCheckに接続し、実資料を使わず構文とCLIの書込み前の停止を保つ。
468e の未閉鎖集合と、468i が呼ぶ `_lib_draft_counts.errata_list_mismatch` は `_lib_errata_closure.closure_matches` を共有する。印の直近にある定型否定を閉鎖根拠にせず、未閉鎖の欠陥を「Still open」から消さない。Check 489 の自己検査は、実 468e へメモリ上の追加行を渡して否定印と肯定印を照合する。本文や草案の実ファイルを書き換える試験ではない。

- root `LICENSE` の適用版は `_lib_applied_license.applied_acd_match()` から読む。一意な `SPDX-License-Identifier: LicenseRef-ACD-N.M` 行だけを受け入れ、本文・path・凍結 pin との照合には `ACD-N.M` を使う。凍結した歴史本文の識別表記は読み替えない。

- `# ── N.` と docstring inventory の bijection は Check 45 が強制する
- 番号 468 は動かさない（他文書が番号で参照している）

## Change impact

草案の性質を検査する Check を足すときはここへ。800 行を越えたら、また圧縮ではなくテーマで割る。

## Audience-specific notes

- **後任 AI**: 草案を確定して新しい版を切るとき、この module の対象 path も新しい草案へ向け直すこと

## 2026-09-26: 草案が無いときの挙動

以前は `if ACD-1.2-DRAFT.txt exists` の中に全体があり else が無く、**草案が無いと 468 は OK も ERROR も出さずに消えていた**。版を確定して DRAFT を改名した日に、次版の検査が黙って止まる形である（`ACD-1.1-CHANGELIST.md` §0.13 は RED になると書いていた）。else で明示的に RED にし、mutation（草案 path を存在しない名前にずらす）を登録した。

- 2026-12-22: 468m の本体を `_lib_draft_markers.steward_rule_468m()` へ無改変で移した（900 → 863 行・advisory の予算 900 にちょうど達していた）。468 の呼び手は `_bad468 += steward_rule_468m(_t468)` の 1 行。
- 2026-12-25（機械層）: Check 468ap（ADVISORY）の呼び出しと docstring の項を足した（本体は `_lib_draft_advisory_checks.run_named_sections`）。
- 2026-12-25（機械層・本文の注文・議題 173）: **Check 468b** の本体を `_lib_draft_quotes.py` へ出し、一覧の題が出す版を名乗るときは、その版の字の引用を凍結した本文に当てる。
- 2026-12-29（OpenAI Codex・AI-generated）: 468b で文頭の比較元の版と条を直接引く場合、その条を先に照らす。変更一覧 1.7-8 の 2 つの出典を入れ替える例は `_lib_draft_quotes.py --self-test` で検出する。
- 2026-12-25（機械層・議題 173）: **468ae** が「every item of the list for ACD-N.M」の言い回しを読み、凍結した版の一覧の付録で照らす（1.7 の FROM-1.0 で、照らさなくなっていた）。**468aq**（ADVISORY）の呼び出しを足した。
- 2026-12-25（機械層・本文の頼み）: 条ごとに書き直した 1.0 からの差の冊には **468ae** を当てない（468aq が条の漏れで照らす）。
