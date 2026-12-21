---
file: docs/architecture/acd-1.7-review/O89-advice-weight.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O89-advice-weight.md

## What

ACD 1.7 の審査準備で「専門家の推奨と正式な申請要件の出典を分ける」ための事例 O89。

## Why

複数国での効力を議論する際、法律家への相談を勧める発言、手続が求める開示、実際の意見書の有無を三欄に記す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O89-advice-weight.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

個人の推奨を一律の受理条件に変換せず、相談がなくても法的疑問が解消したとは扱わない。出典の時点と対象版を添える。

## Change impact

根拠の場所は B1、header、9.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Separate advice to seek counsel from the applicable process and from the actual scope of any opinion. Record unresolved jurisdictional questions independently.
