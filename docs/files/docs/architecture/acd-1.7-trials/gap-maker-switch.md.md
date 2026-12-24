---
file: docs/architecture/acd-1.7-trials/gap-maker-switch.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/gap-maker-switch.md

## What

同梱辞書の権利者を替えて、抽出と再利用の根拠を検証する。OpenAI Codex による未採用の比較資料。

## Why

データを含むという記載だけでは、誰が辞書の独自の権利を許諾できるか分からない。

## How

辞書と配布行為を固定し、自己保有、他人の権利、支払条件のある許諾を比べる。各例で §2.1 と §2.2 の末文を別に読む。

## Constraints

比較元は 1.6 草案。議題136・137の検討用。凍結版、GATE-PIN、提出対象は変更しない。法的判断、採用実績、OSI の評価は未確認。

## Change impact

UPL と EU データベース指令第7条を参照。権利の不成立や権限の欠如を、ACD 固有の必要性から除く。

## Audience-specific notes

- 起草者は事実を一つ変えて結論を比較する。
- 監査人は比較の前提と、判断を保留した範囲を確かめる。
