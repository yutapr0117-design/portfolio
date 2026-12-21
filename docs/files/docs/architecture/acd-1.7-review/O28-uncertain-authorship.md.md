---
file: docs/architecture/acd-1.7-review/O28-uncertain-authorship.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O28-uncertain-authorship.md

## What

ACD 1.7 の審査準備で「保護の有無が逆転しても残る許可を特定する」ための事例 O28。

## Why

機械生成部分に保護がないと考えて配布し、後に人の編集部分に権利が認められた場合を、初めから権利がある場合と比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O28-uncertain-authorship.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

無権利のときの自由を新たな許諾として計上しない。権利が認められたときの保有者と取得時期を示せない場合は留保する。

## Change impact

根拠の場所は 3.2、1.6、2.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Revisit the same artifact under opposite assumptions about subsistence. The absence of a right is a poor measure of a new licence's added value.
