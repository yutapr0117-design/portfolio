---
file: docs/architecture/acd-1.7-review/O80-phrase-control.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O80-phrase-control.md

## What

ACD 1.7 の審査準備で「短い定型句の一致を見落とす比較の限界を示す」ための事例 O80。

## Why

短い保証排除の定型句、長い連続一致、語順だけ変えた例の三つを対照にし、語数しきい値が何を拾えないかを点検する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O80-phrase-control.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

一致なしを独自起草の証明として使わない。一致ありを無断流用と断定せず、出典と取り込んだ範囲を原記録で確認する。

## Change impact

根拠の場所は 2.4、8.1、10.5。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Use both a short stock phrase and a longer positive control. A word-window test cannot certify independent authorship or provide permission to reuse text.
