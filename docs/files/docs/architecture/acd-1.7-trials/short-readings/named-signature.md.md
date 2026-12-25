---
file: docs/architecture/acd-1.7-trials/short-readings/named-signature.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/named-signature.md

## What

ACD 1.7 SC17-151｜§10.2の署名者を名詞で残したまま2語減らす。署名者と通知の対象を同じ語で残し、適法性の限定を文頭に移して比較する。

## Why

[発議9](https://github.com/yutapr0117-design/portfolio/commit/bd26ebe1ec85d2e3a63aaf524df518f58ede6129)で署名者を明記した理由を保ちながら、法律による限度の部分だけを短くできるか。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

更新後の§10.2に原文は1回。空白を畳んだ逆置換は一致した。条番号を除いた条は355語から353語、全文は5,198語から5,196語。この置換をSC17-101と重ねない。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
