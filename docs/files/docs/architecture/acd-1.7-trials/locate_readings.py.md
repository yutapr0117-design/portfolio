---
file: docs/architecture/acd-1.7-trials/locate_readings.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/locate_readings.py

## What

同じ条の別の修正が入っても、比較中の二案を追跡する。OpenAI Codex による未採用の比較資料。

## Why

条全体が一致しなくなると、当てた案の痕跡と無関係な追記を区別しにくい。短縮後の再読箇所を絞りたい。

## How

原文・各案にそれぞれ一度だけ現れ、他の版にはない連続した6〜12語を条内で照合する。別の追記、重複、競合、条の欠落を完全一致と区別する。

## Constraints

比較元は 1.6 草案。議題136・137の検討用。凍結版、GATE-PIN、提出対象は変更しない。法的判断、採用実績、OSI の評価は未確認。

## Change impact

条の完全一致と局所一致を区別する読み取り専用の道具。局所一致と競合は要再読。全ての案を区別できない条では推測しない。

~~~sh
python3 -I docs/architecture/acd-1.7-trials/locate_readings.py ALT-501-699 DUO-084-501 --self-test
~~~

候補には `--candidate FILE` を指定する。1.6 と同じ条番号と字下げが前提。空白は正規化する。

## Audience-specific notes

- 起草者は事実を一つ変えて結論を比較する。
- 監査人は比較の前提と、判断を保留した範囲を確かめる。
