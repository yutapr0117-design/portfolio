---
file: docs/architecture/acd-1.7-review/O56-independent-signals.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O56-independent-signals.md

## What

ACD 1.7 の審査準備で「普及と法律意見の欠落を相互に代用しない」ための事例 O56。

## Why

次の二つを想定する。第三者の採用が一件増える場合と、承継条項だけに専門家の意見が届く場合。それぞれ変わる評価項目を決める。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O56-independent-signals.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

部分意見を全文レビューに、採用例を効力の保証に換算しない。未確認の項目は個別に残し、片方の進展だけで提出準備済みとしない。

## Change impact

根拠の場所は B1、B2、7.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

An adopter and a targeted succession opinion address different objections. A gain in one column leaves the other unchanged.
