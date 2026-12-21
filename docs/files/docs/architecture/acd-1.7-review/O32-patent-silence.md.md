---
file: docs/architecture/acd-1.7-review/O32-patent-silence.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O32-patent-silence.md

## What

ACD 1.7 の審査準備で「特許の除外文を消す案と積極的な許諾を比較する」ための事例 O32。

## Why

既存の公有化文書から特許除外の一文だけを省く仮説と、明示の製造許諾を与える仮説で、委託生産者が引用できる文を並べる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O32-patent-silence.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

文言が沈黙しているだけで積極的な許諾と同一視しない。法定の例外や供給からの黙示の効果は別に留保する。

## Change impact

根拠の場所は 2.3、6.1、1.7。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Ask a contract manufacturer to identify an affirmative grant in each hypothetical. Deleting an exclusion alone does not supply words granting permission.
