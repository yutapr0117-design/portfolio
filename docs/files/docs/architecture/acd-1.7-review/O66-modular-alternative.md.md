---
file: docs/architecture/acd-1.7-review/O66-modular-alternative.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O66-modular-alternative.md

## What

ACD 1.7 の審査準備で「0BSDに別紙許諾を添える代案で不足を再計測する」ための事例 O66。

## Why

0BSD、明示の特許別紙、利用留保の撤回、譲渡時の引継ぎを同時に採用した仮説を置く。単なるガイドの組合せとも比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O66-modular-alternative.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

同じ主体・時点・対象で同等の効果を書けるなら、単一名称だけを優位性に数えない。別紙自体の審査と運用コストを両案で比較する。

## Change impact

根拠の場所は 2.3、3.1、7.5。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Make the alternative strong. Compare binding addenda with mere guidance and identify any remaining difference in effect, cost or transfer protection.
