---
file: docs/architecture/acd-1.7-review/O59-owner-defense.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O59-owner-defense.md

## What

ACD 1.7 の審査準備で「所有者の説明力を未見の反例で確かめる」ための事例 O59。

## Why

原文だけを渡し、単に訓練に含めたデータと、モデルに残ったコードの複製をどう扱うかを本人が自分の言葉で説明する練習を設計する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O59-owner-defense.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

完成した回答文の読み上げを合格記録にしない。どの事実が変われば回答も変わるかを本人が説明できない点を積み残す。

## Change impact

根拠の場所は 2.3、1.8、B14。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Ask the owner to vary one fact and explain the consequence without a prepared post. This exercise contains no attestation that the owner has done so.
