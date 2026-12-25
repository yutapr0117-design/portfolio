---
file: docs/architecture/acd-1.7-trials/short-readings/measure_sc17.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/measure_sc17.py

## What

ACD 1.7 SC17-139｜段落をまたがず試案の文長を3通りで再現する。既存の measure_clause_clarity.py の文分割を再利用し、短縮案、別案優先、引用を戻す12か所だけ別案にした場合をメモリ上で比較する。

## Why

語数だけの置換では、段落区切りを消したときに文の数まで変わる。どの短縮案が長文の数や最長値に効くかを同じ方法で再現できるか。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

単独では `python3 -I docs/architecture/acd-1.7-trials/short-readings/measure_sc17.py --self-test`。124件をそろえた検証用の木で `--expect 124 --single` と、番号 `17 56 57 81`、`13 26 34 54 64 89` の二つの部分集合を実行した。外部データ取得、試案の書換えなし。

5,198語の試案でも `--trial` で照合し、101を含めると停止、`--expect 124 --omit-101` で明示的に除いたときだけ123件を比較できることを確認した。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
