---
file: docs/architecture/acd-1.7-trials/check_rd17_options.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137)
---

# docs/architecture/acd-1.7-trials/check_rd17_options.py

## What

ACD 1.7 RD17-123｜文案の差し替え位置と語数の自己申告を独立に検算する。

## Why

ACD 1.7 の採決前に、判断の根拠と適用の限界を確認できるようにする。

## How

標準ライブラリで試案の読解を補助する。対象範囲と制約は本体の説明を参照する。

## Constraints

OpenAI Codex が作成した未採用の審査資料。ライセンス本文と凍結版を変えず、法的効果を確定しない。

## Change impact

議題137の比較資料。参照先の版を替えるときは引用と検証結果を再確認する。

## Audience-specific notes

- 審査者は提出用の本文と区別して読む。
- 実装者は議題136の基準で採否を別途検討する。
