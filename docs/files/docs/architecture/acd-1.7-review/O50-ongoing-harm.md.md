---
file: docs/architecture/acd-1.7-review/O50-ongoing-harm.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O50-ongoing-harm.md

## What

ACD 1.7 の審査準備で「過去の採用障壁から現在の損失を推定しない対照を置く」ための事例 O50。

## Why

既存案の特許の扱いを理由に配布できなかった例を一件選ぶ手順を定め、今も同じ制限があるか、現行の別案で回避できるかを問う。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O50-ongoing-harm.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

日時、維持中の方針、影響を受けるソフトウェア、代替不能の理由が揃わなければ、現在進行の被害という表現を保留する。

## Change impact

根拠の場所は B10、B2、2.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

A historic packaging obstacle is a lead. Establish continuing impact on a named package and test a currently available alternative before claiming material harm.
