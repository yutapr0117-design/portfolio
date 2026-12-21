---
file: docs/architecture/acd-1.7-review/O78-external-law.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O78-external-law.md

## What

ACD 1.7 の審査準備で「法令違反を新たな解除条件に読み替える経路を探す」ための事例 O78。

## Why

個人情報の処理に別の規制がかかる事例で、法令上の責任とライセンス上の許諾がどう関係するか、禁止語の検索に頼らず追跡する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O78-external-law.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

許諾外の行為に適用される法律があることから、すべての利用許諾が失効するという推論を退ける。外部規制への適法性も保証しない。

## Change impact

根拠の場所は 6.4、6.5、4.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Follow the effect of an external privacy constraint through the limitations section. Do not invent a licence termination event or imply compliance with other law.
