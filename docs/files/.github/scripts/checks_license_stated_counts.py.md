---
file: .github/scripts/checks_license_stated_counts.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/check_repository_consistency.py (CHECK_SOURCE_FILES と run 呼び出し) / .github/scripts/checks_license_self_reporting.py (Check 460)
---

# .github/scripts/checks_license_stated_counts.py

## What

**Check 498**: ドシエの自己申告の文が持つ 2 つ目の数と、隣の文が繰り返す同じ数が、1 つ目と同じ実測に一致することを見る。errata の冒頭、comparison §1.35、FAQ の mirror、提出参考資料 §4c、register の集計行、逐条リファレンス、submission.md の分冊、AS-OF の未読スレッドの和と「答えていない問い」の件数（2026-11-11）、「1.0 から何が変わったか」の英文の数（同日・`prepare_version_freeze.py` の `errata_closures()` / `size()` と照合）の 10 面。**Check 499**（2026-11-09）: 入口（REVIEWERS.md）の "when last read, <時刻> UTC" が、OSI-EVENTS が記録する最新の取得の時刻と合うこと（記録の無い取得と 48 時間以上の遅れは RED、48 時間以内の遅れは ADVISORY）。 **Check 500**（2026-11-15）: ドシエの §1.N 見出し（N ≥ 70）が全体で 1 か所にしか無いこと（5 人が帯で書き場所を分けた日の重複止め）。 **Check 501**（2026-11-15）: §1.242 以降の各節の「反映」の欄（行き先の語彙・against と errata の番号の実在・未定は ADVISORY）。 **501b**: 古い節の反映の表（REFLECTION-BACKFILL.md）の照合。 **501 の届いていない節**（2026-12-27・ADVISORY）: 行き先を名指すのに、読みの冊の外のどの冊も引いていない節の数。 **Check 502**（2026-11-16）: 草案の冒頭の投稿の状態の箇条と、投稿した版の記録の節の食い違い。

## Why

2026-11-08 の Check の監査で、Check 460 の面は自己申告の文の最初の数しか読んでいないことが分かった（findings #114〜#123）。1 つ目だけを直して 2 つ目を残すと、緑のまま偽の数が残る。導入した時点で submission.md が「three files」と述べ、worked entry 13 件を持つ `-boilerplate` を名指していなかった。`checks_license_self_reporting.py` は予算の縁にあるので別の module に置いた。

読了の件数の前提として、`read_thread.select_conversation()` が件名の完全一致を優先し、曖昧な省略や一致しない日付で別の会話を返さないことも Check 498 で確かめる。

## How (usage)

`check_repository_consistency.py` が `run(_ctx)` で呼ぶ。単体では走らせない。数の綴り語は `checks_license_self_reporting._NUM_WORDS` を使う。

Check 498(h2)はゲート6cと共通の `reading_inventory_problems()` を使う。候補・読了の両分冊の存在と構文、重複・年の置き違い、候補の非空性、指紋の欠落・重複・古さを確認し、10個の合成対照も実行する。

Check 498(l) は `Counted on` で redline を名指す集計について、条数だけでなく比較の版も照合する。
主張の比較先・変更の比較元・削除された条の所属版を、参照した redline 冒頭の比較元・比較先へ結び付ける。
標準の `REDLINE-N.M-TO-N.M.txt` という file 名に版が書かれている場合も一致を求める。別名の file は
冒頭の比較で同定する。新設・削除の見出しが述べる版も同じ比較に属することを確かめる。
既存 Check の中で合成資料の 19 対照を実行し、保存済みの redline やドシエ本文は書き換えない。

## Constraints

Check 498(h2) は月次取得の時系列6対照も回し、新しい成功があるときに古い404を「投稿なし」と採用しないことを確かめる。外部取得は行わない。

同じ Check は `_lib_archive_clock_probe.archive_clock_selftest_errors()` の20条件も回す。取得側のJSTの月・日別観測とconsumerの既定日付・mtimeをそろえ、明示日付でもmtimeがlocal依存にならないことを確かめる。すべて合成資料と固定時計で、実取得やpinは行わない。

- Check 498 (k) の語数内訳は、表の束名が一意で、本文が挙げた各束が別々の1行へ対応してから加算する。1つの省略が複数行に当たり、別の束名がどこにも当たらない状態を、合計の行数が偶然一致したために通さない。12対照を Check 498 に含める。

498(e) の「解消済み」は、日本語register表の **status** 欄の先頭だけから数える。分類欄は「構造的拒否候補」の根拠であり、状態の欄とは別である。セル内のエスケープされた `\|` は区切りにしない。status を解消済みへ閉じたのに集計が 0 のままなら止め、status と集計の両方を 1 へ直したら通す。

Check 499 の取得が `HH:MM〜HH:MM UTC` と時間帯で記録されている場合は、終了の時刻から読了時刻との差を測る。開始時刻だけを使うと、記録済みの終了時点の読了を「記録の無い取得」として拒否し、48 時間の境界も開始と終了の差だけ誤る。終了 HH:MM が開始より早い場合は翌日として読む（23:59〜00:01 は日をまたぐ取得）。単一時刻と、括弧内で UTC の日付を明示する既存形式は保つ。
Check 498(a) は `_lib_dossier.count_range_regressions` も実行し、errataの件数同期が100件に達して例外で止まらず、数字へ変換した申告も次回の同期で読めることを一時台帳で確かめる。0件と1件の境界も含め、実際の台帳を書き換える回帰試験は行わない。
Check 498(h2) は入力集合の9対照を回す。正しい記録と正常な再pinは通り、旧一覧・hashなし・入力の追加/欠落/変更・分冊の誤った印は止まる。対照は一時資料だけで、実際の読了や候補一覧を変更しない。
Check 501 は `_lib_reflection_probe.reflection_scope_selftest()` の62対照も実行する。見出しの範囲外の欄の流用、旧節の空欄・重複欄・無効な参照、「未定」の成功誤認を一時入力で拒否する。Check 500 の通常の重複と非重複も対照し、コード例の見出し・欄を数えず、fence の種類・開閉長・字下げ・未閉じ・文字位置の保持も照らす。B 指定の grep が指定 B にも明示参照にも属さない引用を代用せず、文書名併記でも範囲が戻らないことを確認する。一般段落は祖先 B を優先し、祖先が無い場合だけ全ての明示 B を使う。B 表では先頭セルに従う。名指しファイルのコード例も根拠にせず、コード外の実引用は保持する。反映表のコード例を行数や反映済みの根拠に数えず、コード外の実表行は保持する。旧/新節の against/errata 参照はコード例だけの行を拒否し、有効な登録行は保持する。未閉じ fence は次の分冊へ持ち越さない。既存の実データの意味の判定や正式な読みには広げない。
Check 498(h2) は取得日の下限と未来日付の拒否を、`archive_cache_date_selftest_errors` の7条件で対照する。CIが実際のアーカイブの鮮度を判定するのではなく、提出日に用いる判定関数の入力境界を検査する。

- **文が読めないことも RED にする**: 言い換えると何も比べずに緑になる形を残さない
- 「答えていない問い」の件は portfolio-00 が決めた形（「**Qn** 届いた日・発言者・`rounds/<file>`・§N・未回答｜YYYY-MM-DD にオーナーが回答」を「；」で区切る）で読む。件は「；」で終わること（最後の件が行の説明文まで伸びないように）。私信の stub（本文に "THE TEXT HAS BEEN WITHDRAWN" を持つ file）を指す件は、私信の中身を出さないよう § を書かず「—」にする（§ を書けば RED。同じ問いが後でリストに出たら、その通を逐語で置いた別の件にする・portfolio-00）。形を変えたらこの module を同じ commit で直す
- 「構造的拒否候補」は分類の列に凡例の `12`（構造的に両立不能の可能性）を持つ行の数として数える（portfolio-00 の定義）
- `Counted on` と redline の file 名を持つ開始位置を先に集め、各主張を次の開始位置までに限定して読む。
  比較の版や件数が未対応の形でも黙って読み飛ばさず、参照先が無い・冒頭の比較を読めない・並び順の版が
  食い違う場合も拒否する。通常の説明文を一般に解析するものではない。
- redline の見出しに基づく件数の照合であり、原本から差分を生成し直す検査でも、語の差から法的効果の差を
  判定する検査でもない。比較元・比較先の文字列を捨てて、同じ数を別の版の比較へ流用しないための確認である。

## Change impact

- 対象の文を言い換えたら、この module の正規表現を同じ commit で直す

- 2026-12-23: 498 (n) —— 入口と法律家への問いの "names the N files …" の数の語と名指す冊を、台帳の続きの冊（`_lib_legal_holes.ledger_paths`）と照らす（`ledger_volume_problems`・doctest 5 例は 498 の中で回す）。冊を足す PR は 2 冊の文を同じ PR で直す。

## Audience-specific notes

### For AI agents
- 役割タグ: `check-module`, `license`, `self-reporting`

### For human engineers (新卒レベル)
- 「同じ文の中の 2 つ目の数」は、1 つ目を直した人の目から外れやすい

### For third parties (監査 / 採用 / 研究)
- 審査者が読む面の数が、繰り返しの箇所まで実測と一致していることの機械強制

**Check 503 の表示対象（2026-12-01）**: 英語の「Other side:」と日付つき追記の参照は、HTML コメントと fenced example を除いた索引から照合する。既存の 503 が一時資料の 30 対照も毎回実行する。実資料の追記欠けは引き続き ADVISORY で、逆側の欠けと対照の失敗は BLOCKING。

Check 498 (h) は、読む会話の選択に加え `read_thread.cleaning_errors()` の10対照で表示する本人の文も照らす。
共通の引用抽出を迂回してパイプ引用・帰属行を表示する退行を検出し、本人の行間返信と署名の除外を確認する。
- 2026-12-23（機械層・議題 152）: Check 498 (h) に、AS-OF の「2 通以下の会話」の行の数の照らし（`_lib_census_small.as_of_problems`）と、未読の ADVISORY を足した。(h2) は固定の一覧の形と指紋（`small_file_problems`）も見る。
- 2026-12-24（機械層・議題 152）: Check 498 (h) が、gate_6c から 2 通以下の決定の形の未読を見る呼び出しが在ることを照らす（gate_6c は写しの在る手元でしか回らない）。
- 2026-12-24（機械層）: Check 498 (h) の 2 通以下の未読の ADVISORY の文に、まとめて写す道具（`record_small_reads.py`）を書いた。
- 2026-12-25（機械層・議題 155）: **Check 498 (h3)（ADVISORY）** —— 議事録の頁の固定の一覧が、写しと AS-OF の数に合い、ライセンスの行を持つ頁がどれも読みの記録を持つこと。
