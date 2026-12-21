---
file: docs/architecture/acd-1.7-review/O64-defect-severity.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O64-defect-severity.md

## What

ACD 1.7 の審査準備で「実需の規模に左右されない重大欠陥の分類を設ける」ための事例 O64。

## Why

共同保有者の持分が他者に移る法域を仮定し、放棄の例外を落としたときの事故と、見出しの読みにくさを比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O64-defect-severity.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

権利を失わせ得る解釈差は独立した要検討事項に残す。導入件数や多数決の結果で、その法的リスクを消さない。

## Change impact

根拠の場所は 2.1、2.7、B1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Classify possible diversion of a co-owner's share separately from editorial friction. Popularity is not a resolution of an ownership defect.
