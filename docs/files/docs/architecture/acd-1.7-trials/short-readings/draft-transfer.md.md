---
file: docs/architecture/acd-1.7-trials/short-readings/draft-transfer.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/short-readings/draft-transfer.md

## What

ACD 1.7 SC17-128｜1.6から始める場合に読み替えが必要な75件を区別する。置換元と併読の引用を独立に照合し、片方だけ残る61件と両方を取り直す14件を分ける。

## Why

1.7試案を前提とした短縮と反例を、1.6草案の写しから始める作業でそのまま使えるか。

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

## How

同一コミットの2文書を条番号で突き合わせた。改行と連続空白を畳み、指定条だけで大文字と句読点を区別して124件×2句を照合。0回と1回以外はなかった。1.6草案は照合相手で、置換や採用の対象にしていない。

## Constraints

版の確定、効力の判定、凍結版や草案の変更、申請文への転載は行わない。

## Change impact

内部で比較するための資料。試案の更新後は出典と測定を取り直す。

## Audience-specific notes

- 読み手は文言の一致と効果の一致を分けて評価する。
- 統合担当は議題136の基準で採否を記録する。
