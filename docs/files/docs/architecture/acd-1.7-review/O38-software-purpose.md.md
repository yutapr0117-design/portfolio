---
file: docs/architecture/acd-1.7-review/O38-software-purpose.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O38-software-purpose.md

## What

ACD 1.7 の審査準備で「映像を外してもソフトウェア向けの必要が残るか確かめる」ための事例 O38。

## Why

映像付き教材から映像を外し、コンパイラと出力されたバイナリだけにした場合でも説明できる新規の必要を探す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O38-software-purpose.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

映像の権利処理だけが根拠に残る場合はソフトウェアでの必要性を未立証とする。編集物全体への評価に広げない。

## Change impact

根拠の場所は B15、2.2、1.8。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Remove audiovisual assets from the example. Name the remaining problem for software authors and distributors in terms of a concrete compiler workflow.
