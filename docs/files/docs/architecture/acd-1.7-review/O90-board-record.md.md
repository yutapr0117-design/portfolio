---
file: docs/architecture/acd-1.7-review/O90-board-record.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O90-board-record.md

## What

ACD 1.7 の審査準備で「委員の見解と最終判断の違いを時系列で追う」ための事例 O90。

## Why

再配布の自由に関する一人の肯定的な意見があり、独自性への異論が未解決という場面で、現状をどこまで報告できるか点検する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O90-board-record.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

個々の意見、委員会の勧告、正式な決定を分け、対象版と決定記録を確認するまで承認済みという表示を避ける。

## Change impact

根拠の場所は B10、header、4.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Keep reviewer comments, any recommendation and the final disposition in separate fields. A positive observation on redistribution cannot speak for the Board.
