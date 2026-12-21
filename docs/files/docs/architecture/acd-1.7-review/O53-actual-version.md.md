---
file: docs/architecture/acd-1.7-review/O53-actual-version.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O53-actual-version.md

## What

ACD 1.7 の審査準備で「自己採用した版と申請候補の実績を照合する」ための事例 O53。

## Why

リポジトリ直下の通知、草案の状態、例示用識別子を一列に並べる。次版の採用実績として引用できる配布タグがあるか確認する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O53-actual-version.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

一系統の既存版の利用を1.7の導入実績に読み替えない。タグと実際の適用範囲が確定した場合だけ版別の欄を更新する。

## Change impact

根拠の場所は applied、header、10.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Record the version that actually governs a shipped artifact. Sample identifiers and a successor draft do not prove use of that successor.
