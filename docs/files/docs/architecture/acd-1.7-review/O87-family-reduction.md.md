---
file: docs/architecture/acd-1.7-review/O87-family-reduction.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O87-family-reduction.md

## What

ACD 1.7 の審査準備で「用途別の名称を消しても差が残るか比較する」ための事例 O87。

## Why

ライセンス名と特定業種の事例を隠し、同じコードの再配布に対して、条件、権利の種類、期間、承継を比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O87-family-reduction.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

名前や想定利用者しか違わない行を除き、実際の行為の可否が変わる行を残す。差がなければ別の系統を増やす理由を撤回する。

## Change impact

根拠の場所は B6、2.4、4.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Blind the product and licence names. Keep only differences that change a concrete permission, obligation or risk relative to the closest family.
