---
file: docs/architecture/acd-1.7-review/O46-enforcement-direction.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O46-enforcement-direction.md

## What

ACD 1.7 の審査準備で「無条件許諾で請求し得る主体と相手を入れ替えて検証する」ための事例 O46。

## Why

無表示の利用者を提供者が訴える場合と、提供者の追加制限を受領者が争う場合を別々に組み立てる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O46-enforcement-direction.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

利用者側の義務の欠如から提供者側の約束の執行可能性を導かない。根拠と想定救済が分からない欄は専門家への論点として残す。

## Change impact

根拠の場所は 4.1、7.4、8.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Reverse claimant and defendant. The absence of a recipient duty does not decide whether a beneficiary can obtain performance of a promise.
