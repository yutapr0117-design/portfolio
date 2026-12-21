---
file: docs/architecture/acd-1.7-review/O61-late-change.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O61-late-change.md

## What

ACD 1.7 の審査準備で「凍結直前の一語変更で再点検すべき範囲を決める」ための事例 O61。

## Why

最終候補の Covered Material から Result を外す仮の変更を置く。定義から受益者と免責の参照先まで影響を追い、以前の読解結果を再利用できるか調べる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O61-late-change.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

版数や経過日数を成熟の代用にしない。対象の権利が動くなら当該読解を開き直し、影響しない項目の理由も残す。

## Change impact

根拠の場所は header、gate、1.13。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Use a late definitional change to decide which conclusions need retesting. Time elapsed and the number of releases cannot substitute for impact analysis.
