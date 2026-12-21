---
file: docs/architecture/acd-1.7-review/O65-bare-revocation.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O65-bare-revocation.md

## What

ACD 1.7 の審査準備で「契約が成立しない前提で撤回の主張を検討する」ための事例 O65。

## Why

無償許可に対価も契約もないとして、利用準備に支出した受領者と未着手の人に同じ撤回通知が届く場合を比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O65-bare-revocation.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

信頼に基づく支出や受諾の評価が必要なら、文面上の撤回不能と現地での抗弁の成否を区分する。

## Change impact

根拠の場所は 5.3、7.1、4.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Consider a recipient who invested in reliance and one who has yet to act. Identify which argument needs facts beyond the stated intention.
