---
file: docs/architecture/acd-1.7-trials/two-cues.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/two-cues.md

## What

短い一つの句で見分けられない11組を二句と条末で再検査する。OpenAI Codex による未採用の比較資料。

## Why

短縮案と原文が同じ句を含むとき、単語を増やしても判別できない場合がある。§1.9 の019は原文全体を残して末尾に追記する。

## How

同一箇所を直す484組を照合し、6〜12語の一つの句で識別できない版を列挙する。二句が同時に現れる版を検算し、追記だけの例を分ける。

## Constraints

比較元は 1.6 草案。議題136・137の検討用。凍結版、GATE-PIN、提出対象は変更しない。法的判断、採用実績、OSI の評価は未確認。

## Change impact

10組を二つの句で識別できることを原文・各案の三通りで確認。残る019と612は条の終わりと句読点の組合せを示した。意味の維持は判定しない。

## Audience-specific notes

- 起草者は事実を一つ変えて結論を比較する。
- 監査人は比較の前提と、判断を保留した範囲を確かめる。
