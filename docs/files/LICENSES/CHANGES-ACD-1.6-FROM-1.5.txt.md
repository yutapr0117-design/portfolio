---
file: LICENSES/CHANGES-ACD-1.6-FROM-1.5.txt
audience: ai, human (提出者), 監査人, 採用検討者
last-updated: 2026-12-05
canonical-ref: LICENSES/CHANGES-ACD-1.6.txt (1.4 からの差の一覧・この冊の元) / LICENSES/ACD-1.6-CHANGELIST.md (理由)
---

# LICENSES/CHANGES-ACD-1.6-FROM-1.5.txt

## What

1.6 草案が 1.5 に加えた変更を、変更ごとに 1 つの箇条と語数で並べた英語の一覧。末の行が 1.5 と草案の語数・条数を持つ。

## Why

2026-12-05 まで CHANGES-ACD-1.6.txt の第 1 部だった。その冊が 1,000 行（Check 365）に届く前に、議題 93 の甲で分けた —— CHANGES-ACD-1.6.txt には 1.4 からの差の単一の一覧（議題 71）だけを残す。冊の名が基準の版を名乗るのは CHANGES-ACD-1.6-FROM-1.0.txt と同じ型。

## How

箇条は、合議で採った試作ごとに本文役が足し、語数は草案の本文の差で数える。末の *This draft:* の行は `sync_stated_counts.py --apply` が書く。箇条の語数の和は Check 468n が条の本文の差と照らす。

## Constraints

- 箇条の語数は、変更の効果の向きを言わない（向きは CHANGES-ACD-1.6.txt の項が持つ）。
- 確定の日には、草案ヘッダの一部として確定の付録に逐語で入る（議題 91・議題 93）。

## Change impact

読む道具（草案の数え・468n・468b・確定の道具）の冊の名は機械層が同じ PR で付け替えた。

## Audience-specific notes

- **監査人**: 分ける前の箇条は、この冊を足した commit の親の `CHANGES-ACD-1.6.txt` の第 1 部に在る。
