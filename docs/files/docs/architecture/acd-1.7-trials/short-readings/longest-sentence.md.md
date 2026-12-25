---
file: docs/architecture/acd-1.7-trials/short-readings/longest-sentence.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/longest-sentence.md

## What

ACD 1.7 SC17-138｜最長94語の文を直しても89語で止まる理由を特定する。§5.2と、次に長い§1.11・§7.5を分けて測り、先に読まなければならない三つの文を示す。

## Why

最長の一文だけを二度縮めたときに、全文の最長値まで同じだけ縮まるか。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

[測定用スクリプト](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/.github/scripts/measure_clause_clarity.py)の body、sentences、row を使用。段落を保ち、§1の見出しから END OF TERMS 直前までを測定した。45語ちょうどは長文に含めない。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
