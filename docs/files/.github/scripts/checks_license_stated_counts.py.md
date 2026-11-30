---
file: .github/scripts/checks_license_stated_counts.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/check_repository_consistency.py (CHECK_SOURCE_FILES と run 呼び出し) / .github/scripts/checks_license_self_reporting.py (Check 460)
---

# .github/scripts/checks_license_stated_counts.py

## What

**Check 498**: ドシエの自己申告の文が持つ 2 つ目の数と、隣の文が繰り返す同じ数が、1 つ目と同じ実測に一致することを見る。errata の冒頭、comparison §1.35、FAQ の mirror、提出参考資料 §4c、register の集計行、逐条リファレンス、submission.md の分冊、AS-OF の未読スレッドの和と「答えていない問い」の件数（2026-11-11）、「1.0 から何が変わったか」の英文の数（同日・`prepare_version_freeze.py` の `errata_closures()` / `size()` と照合）の 10 面。**Check 499**（2026-11-09）: 入口（REVIEWERS.md）の "when last read, <時刻> UTC" が、OSI-EVENTS が記録する最新の取得の時刻と合うこと（記録の無い取得と 48 時間以上の遅れは RED、48 時間以内の遅れは ADVISORY）。 **Check 500**（2026-11-15）: ドシエの §1.N 見出し（N ≥ 70）が全体で 1 か所にしか無いこと（5 人が帯で書き場所を分けた日の重複止め）。 **Check 501**（2026-11-15）: §1.242 以降の各節の「反映」の欄（行き先の語彙・against と errata の番号の実在・未定は ADVISORY）。 **501b**: 古い節の反映の表（REFLECTION-BACKFILL.md）の照合。 **Check 502**（2026-11-16）: 草案の冒頭の投稿の状態の箇条と、投稿した版の記録の節の食い違い。

## Why

2026-11-08 の Check の監査で、Check 460 の面は自己申告の文の最初の数しか読んでいないことが分かった（findings #114〜#123）。1 つ目だけを直して 2 つ目を残すと、緑のまま偽の数が残る。導入した時点で submission.md が「three files」と述べ、worked entry 13 件を持つ `-boilerplate` を名指していなかった。`checks_license_self_reporting.py` は予算の縁にあるので別の module に置いた。

読了の件数の前提として、`read_thread.select_conversation()` が件名の完全一致を優先し、曖昧な省略や一致しない日付で別の会話を返さないことも Check 498 で確かめる。

## How (usage)

`check_repository_consistency.py` が `run(_ctx)` で呼ぶ。単体では走らせない。数の綴り語は `checks_license_self_reporting._NUM_WORDS` を使う。

## Constraints

Check 501 は `_lib_reflection_probe.reflection_scope_selftest()` の62対照も実行する。見出しの範囲外の欄の流用、旧節の空欄・重複欄・無効な参照、「未定」の成功誤認を一時入力で拒否する。Check 500 の通常の重複と非重複も対照し、コード例の見出し・欄を数えず、fence の種類・開閉長・字下げ・未閉じ・文字位置の保持も照らす。B 指定の grep が指定 B にも明示参照にも属さない引用を代用せず、文書名併記でも範囲が戻らないことを確認する。一般段落は祖先 B を優先し、祖先が無い場合だけ全ての明示 B を使う。B 表では先頭セルに従う。名指しファイルのコード例も根拠にせず、コード外の実引用は保持する。反映表のコード例を行数や反映済みの根拠に数えず、コード外の実表行は保持する。旧/新節の against/errata 参照はコード例だけの行を拒否し、有効な登録行は保持する。未閉じ fence は次の分冊へ持ち越さない。既存の実データの意味の判定や正式な読みには広げない。

- **文が読めないことも RED にする**: 言い換えると何も比べずに緑になる形を残さない
- 「答えていない問い」の件は portfolio-00 が決めた形（「**Qn** 届いた日・発言者・`rounds/<file>`・§N・未回答｜YYYY-MM-DD にオーナーが回答」を「；」で区切る）で読む。件は「；」で終わること（最後の件が行の説明文まで伸びないように）。私信の stub（本文に "THE TEXT HAS BEEN WITHDRAWN" を持つ file）を指す件は、私信の中身を出さないよう § を書かず「—」にする（§ を書けば RED。同じ問いが後でリストに出たら、その通を逐語で置いた別の件にする・portfolio-00）。形を変えたらこの module を同じ commit で直す
- 「構造的拒否候補」は分類の列に凡例の `12`（構造的に両立不能の可能性）を持つ行の数として数える（portfolio-00 の定義）

## Change impact

- 対象の文を言い換えたら、この module の正規表現を同じ commit で直す

## Audience-specific notes

### For AI agents
- 役割タグ: `check-module`, `license`, `self-reporting`

### For human engineers (新卒レベル)
- 「同じ文の中の 2 つ目の数」は、1 つ目を直した人の目から外れやすい

### For third parties (監査 / 採用 / 研究)
- 審査者が読む面の数が、繰り返しの箇所まで実測と一致していることの機械強制
