---
file: docs/architecture/acd-1.7-review/O63-package-clearance.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O63-package-clearance.md

## What

ACD 1.7 の審査準備で「配布先のパッケージ審査と識別子の判定を分ける」ための事例 O63。

## Why

ライセンス名は読み取れるが別条件のパッチを含むパッケージをディストリビューションが受け入れる場合を想定し、個別の確認資料を列挙する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O63-package-clearance.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

機械判定、パッケージの受入れ、OSIの判断を一つの欄で管理しない。採用主体が出した版付きの判定を確認するまで未評価とする。

## Change impact

根拠の場所は 10.1、B11、10.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

A scanner match is a starting point for package review. Require a policy decision and an inventory of excluded patches before reporting acceptance.
