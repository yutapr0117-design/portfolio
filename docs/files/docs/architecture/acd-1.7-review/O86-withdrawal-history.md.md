---
file: docs/architecture/acd-1.7-review/O86-withdrawal-history.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O86-withdrawal-history.md

## What

ACD 1.7 の審査準備で「CC0の経緯と特許上の設計判断を別の証拠で扱う」ための事例 O86。

## Why

先行案の取下げ、当時の議論の内容、ACD の特許許諾を設ける理由を別々の文にし、出典が直接裏付ける範囲を点検する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O86-withdrawal-history.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

取下げを正式な否決として数えない。議論中の反対理由を唯一の原因と扱わず、明示許諾で承認されるとの推論を外す。

## Change impact

根拠の場所は 6.1、2.3、B10。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Document procedural disposition separately from comments about patents. The existence of a grant here cannot predict how another submission would be decided.
