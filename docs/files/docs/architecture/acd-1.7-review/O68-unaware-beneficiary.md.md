---
file: docs/architecture/acd-1.7-review/O68-unaware-beneficiary.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O68-unaware-beneficiary.md

## What

ACD 1.7 の審査準備で「約束を知らない間接受領者の請求根拠を試す」ための事例 O68。

## Why

製造された部品を買っただけの人が、不行使の約束を知らずに転売し、後に請求されたと仮定する。許諾権限がないが行使権限だけの相手も含める。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O68-unaware-beneficiary.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

受益者として請求できない法域を想定し、直接許諾があるケースと約束にしか頼れないケースで異なる残余リスクを記す。

## Change impact

根拠の場所は 7.4、2.5、2.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Test the buyer who learned of the covenant only after resale. Identify the precise exposure if beneficiary standing fails for an enforcement-only claim.
