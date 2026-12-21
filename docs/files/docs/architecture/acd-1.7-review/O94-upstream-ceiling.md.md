---
file: docs/architecture/acd-1.7-review/O94-upstream-ceiling.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O94-upstream-ceiling.md

## What

ACD 1.7 の審査準備で「上流への支払いを伴う再許諾で権利の欠落を特定する」ための事例 O94。

## Why

上流への支払いなしでは再許諾できない部品について、原権利者も同じ版を適用した場合と、適用していない場合を比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O94-upstream-ceiling.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

上流からの直接許諾がない部品にまで権利が到達したとしない。対象外の部品と不足する権限を明示して配布判断を保留する。

## Change impact

根拠の場所は 2.2、2.4、6.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Test both branches of the chain. A direct upstream grant may matter, but a downstream notice does not manufacture missing sublicensing authority.
