---
file: docs/architecture/acd-1.7-review/O72-training-implication.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O72-training-implication.md

## What

ACD 1.7 の審査準備で「訓練の明示が別許諾の必要性を示唆しないか調べる」ための事例 O72。

## Why

同じ入力を法定例外で処理できる場合と、権利者からの許諾が要る場合を並べ、訓練を明示した根拠を利用者に説明する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O72-training-implication.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

明示したことを理由に本来不要な許可を要求する説明は外す。法定の自由を残し、特別な権利の新設と混同しない。

## Change impact

根拠の場所は 1.9、2.2、6.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Run the training example with and without an applicable statutory exception. Naming an activity cannot establish that it always needs permission.
