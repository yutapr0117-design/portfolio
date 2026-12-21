---
file: docs/architecture/acd-1.7-review/O7-adoption-proof.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O7-adoption-proof.md

## What

ACD 1.7 の審査準備で「ミラー取得を独立採用に数えない証拠基準」ための事例 O7。

## Why

外部フォーク、元の通知を残した再配布、自作部分への新規適用の三つを匿名の実例として分類する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O7-adoption-proof.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

版・対象・意思を特定できる公開行為のない複製は採用候補の欄に留める。1.5の採用を1.7へ移さない。

## Change impact

根拠の場所は B2、10.2、applied。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Count a new adoption only after verifying an independent decision on identifiable material and version. Copies, downloads and inherited notices remain separate observations.
