---
file: docs/architecture/acd-1.7-trials/short-readings/method-without-copy.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/method-without-copy.md

## What

ACD 1.7 SC17-148｜LH-95｜方法だけを実装したプログラムで由来と複製を混同しない。[1.6の既知の課題 LH-95](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/LICENSES/ACD-1.6.known-limits.md?plain=1#L92) と [SC17-124・§1.13](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L117-L118) ／ [SC17-014・§1.8](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L74-L76) ／ [SC17-030・§2.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L166-L167) を照合し、由来、計算処理、請求項の三つを別々に確かめる。

## Why

仕様書の手法を新しいコードで実装した。元の表現を複製しないことだけで、特許の検討を打ち切れるか。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

1.6の記録と1.7試案は区別した。SC17の各リンクは短縮を試した原文の行。既知の課題を解消したとは判定しない。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
