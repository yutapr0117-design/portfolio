---
file: docs/architecture/acd-1.7-review/O34-steward-upgrade.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O34-steward-upgrade.md

## What

ACD 1.7 の審査準備で「管理者交代後に旧版へ新版が流入しないか試す」ための事例 O34。

## Why

管理者の地位を譲り受けた団体が新版に条件を加え、旧版の配布先でも適用されると主張した場合の根拠を探す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O34-steward-upgrade.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

新版を公表できる権限と既存の適用を変える権限を別々に証明する。旧版に及ぶ文があれば自動更新なしとの説明を修正する。

## Change impact

根拠の場所は 10.1、10.5、B12。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Ask the successor to identify the provision that would migrate an earlier release. Publication authority alone cannot answer the migration question.
