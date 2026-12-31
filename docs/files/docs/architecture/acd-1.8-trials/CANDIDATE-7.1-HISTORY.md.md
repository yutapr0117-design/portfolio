---
file: docs/architecture/acd-1.8-trials/CANDIDATE-7.1-HISTORY.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-7.1-HISTORY.md
---

# 公開ページを別条件に差し替えた後も旧版の権限を特定する

## What

ACD 1.8 §7.1 の候補（OSD 8・基準1）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

§10.2 は最初の適用時点で対象を決める。公開先が同じまま通知だけを替えたとき、古いコミットまで後の通知に従うと誤解し得る。

## How

正本の第1節を単独で試す。同じ URL で初版の通知を削除し、別条件で新規機能を加える。初版への適用成立を前提に、初版を後に得た人と新機能だけを得た人を分ける。

## Constraints

初版と当時の通知の対応を示す手間は残る。公開前の訂正を拘束せず、新機能に自動的に許諾を及ぼさない。

## Change impact

語数差 +8、当該条の最長文 20 → 28 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

発効後の通知削除と公開前の差替えを区別し、初版を後で入手する人も §2.4 の直接許諾を辿れるか。 開示担当は採否が決まるまで現行版の説明に転記しない。
