---
file: docs/architecture/acd-1.7-trials/short-readings/signature-drift.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/signature-drift.md

## What

ACD 1.7 SC17-150｜署名の更新後に123案を再照合し、旧案101を明示的に外す。更新で置換元の失われた1件と、条全体の語数だけが変わった7件を区別する。

## Why

試案が5,197語から5,198語になった。古い語数を新しい版でそのまま使えるか。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

両版の55条を条番号で対応付け、空白を畳んで比較した。124件の置換元は123件が指定条に1回、101が0回。併読の句は124件とも各指定条で1回。段落を残して別に文長を測った。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
