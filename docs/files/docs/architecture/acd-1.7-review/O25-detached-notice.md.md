---
file: docs/architecture/acd-1.7-review/O25-detached-notice.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O25-detached-notice.md

## What

ACD 1.7 の審査準備で「本文を同梱しない識別子通知で検証できる事実を絞る」ための事例 O25。

## Why

版付きの短い通知だけを含む媒体をオフラインで受領し、後日別の版が公開された場合の適用版と受諾時点を問う。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O25-detached-notice.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

版を特定できることと、相手方に対して法的に有効であることを分ける。本文への到達状況が不明なら断定に必要な証拠を残す。

## Change impact

根拠の場所は 10.1、10.2、4.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Locating a version is different from proving adequate notice. Preserve the exact label, access facts and timing of any conduct relied on as acceptance.
