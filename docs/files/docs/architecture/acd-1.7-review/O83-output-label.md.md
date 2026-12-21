---
file: docs/architecture/acd-1.7-review/O83-output-label.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O83-output-label.md

## What

ACD 1.7 の審査準備で「結果の表示依頼が義務に変わる境界を試す」ための事例 O83。

## Why

公開者が生成物にクレジットを付けるよう依頼する場合と、別のホスティング契約で同じ表示を要求する場合を比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O83-output-label.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

受領者の結果に対する条件と、提供者自身が別途作成した素材の条件を分ける。ラベルがないことから許諾失効を推定しない。

## Change impact

根拠の場所は 1.13、4.4、5.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Trace a request to label an output through the grant and a separate hosting agreement. Identify whose material the proposed label concerns.
