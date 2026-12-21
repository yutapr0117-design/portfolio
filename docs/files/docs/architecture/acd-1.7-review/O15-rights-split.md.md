---
file: docs/architecture/acd-1.7-review/O15-rights-split.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O15-rights-split.md

## What

ACD 1.7 の審査準備で「権利ごとに文書を分けた場合の許諾漏れを検証する」ための事例 O15。

## Why

文書を三分し、ソフトウェアの配布元が著作権の文書だけを採用したと仮定する。同じ学習処理に必要な特許・人格権の扱いを追跡する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O15-rights-split.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

別文書でも採用範囲を同じ精度で特定できるなら、単一文書の便利さだけを新規性に数えない。

## Change impact

根拠の場所は 1.6、2.3、2.6。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Compare an explicit three-document adoption with adoption of only the copyright instrument. Identify a concrete missing permission before invoking integration.
