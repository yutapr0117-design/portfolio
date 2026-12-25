---
file: docs/architecture/acd-1.7-trials/short-readings/reciprocal-quotes.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/reciprocal-quotes.md

## What

ACD 1.7 SC17-126｜互いの根拠を変更する7組を両方向から読み直す。各組について試案、前者だけ、後者だけ、両方の四通りで同じ事例を判定し、現行の根拠に代わる句を両側で記録する。

## Why

一方の短縮が他方の引用を変え、逆も成立すると、読み直しの順番だけでは根拠の不一致を解消できない。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

SC17-001〜124の短縮案で、置換後に併読先の引用件数が1以外になる有向関係52件を抽出した。逆方向の関係もある14件を重複なく7組にした。別案は含めていない。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
