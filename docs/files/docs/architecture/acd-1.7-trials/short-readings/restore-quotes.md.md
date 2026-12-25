---
file: docs/architecture/acd-1.7-trials/short-readings/restore-quotes.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/restore-quotes.md

## What

ACD 1.7 SC17-127｜失われた引用13件を戻せる12か所を特定する。変更した句が別案で再び一意に一致する箇所を選び、その部分だけ別案に替えて全文で照合する。

## Why

別案をすべて採らずに、同じだけ引用の不一致を減らせるか。語数と再読対象を一緒に比べる。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

空白区切りで5,197語の試案を使用。SC17-001〜124を指定条内で一度ずつ置換し、別案がない30件は短縮案のままとした。三通りとも原文の同じ位置へ戻って比較した。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
