---
file: docs/architecture/acd-1.7-review/O57-sector-neutral.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O57-sector-neutral.md

## What

ACD 1.7 の審査準備で「機械学習の例を一般的な索引作成に置き換える」ための事例 O57。

## Why

学習に使う検索ライブラリを通常の索引生成に使い直す。目的で許諾が変わるのか、技術的な因果関係が変わるのかを分離する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O57-sector-neutral.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

用途名を変えただけで許可の有無が変わる読みは検討し直す。単なる処理と特許対象の機能の抽出は区別する。

## Change impact

根拠の場所は 1.9、2.3、4.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Change the sector while holding the technical act fixed. Then change the technical act and identify why the patent analysis may follow it.
