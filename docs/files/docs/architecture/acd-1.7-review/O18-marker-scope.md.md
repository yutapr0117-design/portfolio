---
file: docs/architecture/acd-1.7-review/O18-marker-scope.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O18-marker-scope.md

## What

ACD 1.7 の審査準備で「同一ファイル内の部分指定と別条件の優先を追う」ための事例 O18。

## Why

一つのソースに範囲マーカーと事前の別ライセンス表示が重なる行を置く。全体の通知、狭い通知と第三者の権利を順に確認する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O18-marker-scope.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

重複する行の扱いを一意に決められなければ、対象行と表示の時刻を開示し、ファイル全体が無条件とは説明しない。

## Change impact

根拠の場所は 1.2、10.2、6.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

For overlapping notices, show the exact lines, their issuer and timing. A scope marker cannot establish title to third-party code.
