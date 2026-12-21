---
file: docs/architecture/acd-1.7-review/O5-description-bias.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O5-description-bias.md

## What

ACD 1.7 の審査準備で「概要にだけ現れる収益化制限を検出する読解試験」ための事例 O5。

## Why

概要に「収益化は相談」と書かれた架空の配布ページを第三者に見せ、直接販売の可否と根拠を聞く。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O5-description-bias.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

追加契約と任意の希望を混ぜた説明は差し戻す。実際の契約の効力は資料と権限を個別に確認する。

## Change impact

根拠の場所は 2.2、5.4、4.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

A price for a supplied copy and permission to monetise software answer different questions. Remove any suggestion that the latter requires negotiating with the publisher.
