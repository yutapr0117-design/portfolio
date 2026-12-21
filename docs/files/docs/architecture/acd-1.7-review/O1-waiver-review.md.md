---
file: docs/architecture/acd-1.7-review/O1-waiver-review.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O1-waiver-review.md

## What

ACD 1.7 の審査準備で「放棄の可否を精査した専門家の記録を切り分ける」ための事例 O1。

## Why

一国で公有化を認めず、限定された権利放棄だけを認めると仮定する。どの権利が残るかを答えられるか。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O1-waiver-review.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

自動検査の件数で専門家の確認欄を埋めない。対象版・法域・精査した行為が記された意見が届くまで効力を留保する。

## Change impact

根拠の場所は B1、2.1、header。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Report surrender and waiver separately for each right. A passing text check supplies no independent opinion on either mechanism.
