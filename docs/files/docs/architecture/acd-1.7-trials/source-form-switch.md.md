---
file: docs/architecture/acd-1.7-trials/source-form-switch.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/source-form-switch.md

## What

OSD 2 の検討で、編集元を配れることと実際の入手経路を区別する。OpenAI Codex による未採用の比較資料。

## Why

コンパイルできる中間ファイルしか入手できないとき、ソース提供の事実とライセンスの文言のどちらに問題があるか。

## How

実行ファイルを固定し、編集元の同梱、同じ版への公開リンク、中間ファイルだけの三つを比較する。

## Constraints

比較元は 1.6 草案。議題136・137の検討用。凍結版、GATE-PIN、提出対象は変更しない。法的判断、採用実績、OSI の評価は未確認。

## Change impact

§§2.2・4.2–4.3 で配布の許可と開示義務を分け、配布側の不備を見分ける。個別契約が残る場合は OSD 7 の再読へ回す。

## Audience-specific notes

- 起草者は事実を一つ変えて結論を比較する。
- 監査人は比較の前提と、判断を保留した範囲を確かめる。
