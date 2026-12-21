---
file: docs/architecture/acd-1.7-review/O2-zero-cost-alternative.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O2-zero-cost-alternative.md

## What

ACD 1.7 の審査準備で「0BSD採用者が乗り換える必要を反証できる実験」ための事例 O2。

## Why

表示不要だけを希望する配布者と、後で未知の製品を作る者が特許範囲も確認したい場合を対照にする。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O2-zero-cost-alternative.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

前者は0BSDで満たせる。後者でも既存の許諾から同じ効果が得られるなら乗り換え理由から外す。

## Change impact

根拠の場所は B10、2.3、4.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Ask for a transaction that fails under the incumbent terms and succeeds under a specified controlled claim. Broad language alone gives no evidence of demand.
