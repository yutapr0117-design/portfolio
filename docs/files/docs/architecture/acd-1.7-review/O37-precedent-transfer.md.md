---
file: docs/architecture/acd-1.7-review/O37-precedent-transfer.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O37-precedent-transfer.md

## What

ACD 1.7 の審査準備で「別文書への法律意見をACDへ流用しない比較を作る」ための事例 O37。

## Why

先行する文書で放棄と許諾の併存が説明されたと仮定し、ACD の各効果を独立に与える語句に同じ分析が当てはまるか問う。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O37-precedent-transfer.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

意見の対象文言・国・依拠した事実が一致しないときは類似例にとどめる。先例の助言者を本案の査読者に数えない。

## Change impact

根拠の場所は B1、B4、2.7。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Identify the point at which reasoning about a different instrument stops transferring. A prior opinion never becomes a review of these words by analogy.
