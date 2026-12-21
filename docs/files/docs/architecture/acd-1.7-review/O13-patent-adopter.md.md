---
file: docs/architecture/acd-1.7-review/O13-patent-adopter.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O13-patent-adopter.md

## What

ACD 1.7 の審査準備で「特許保有者が採用を断る境界を具体化する」ための事例 O13。

## Why

学習で抽出できる機能を特許化した企業に、自らが利用者から提訴された後も許諾を維持する設計を示す想定で採用判断を作る。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O13-patent-adopter.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

採用意向と実運用を区別し、対象機能の広さと報復条項の不在のどちらが障害かを分記する。仮想の企業を実績に加えない。

## Change impact

根拠の場所は 2.3、4.1、B7。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

A patent holder may decline over feature scope, the lack of retaliation or both. A hypothetical objection supplies no uptake figure.
