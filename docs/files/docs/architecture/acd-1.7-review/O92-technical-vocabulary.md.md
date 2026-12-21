---
file: docs/architecture/acd-1.7-review/O92-technical-vocabulary.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O92-technical-vocabulary.md

## What

ACD 1.7 の審査準備で「埋め込みと原文複製を同じ検索結果で識別する」ための事例 O92。

## Why

検索ツールがベクトルと原文抜粋を一緒に返す小例を用意し、機械学習の用語を知らない保守者が結果・処理・元の複製を分類できるか問う。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O92-technical-vocabulary.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

分類に専門家の補足が必要なら、誤答した境界と必要な平易な例を記録する。ベクトルが常に複製または常に非複製と断定しない。

## Change impact

根拠の場所は 1.8、1.9、5.6。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Present a search response with a vector and a verbatim passage. Test whether the reader can distinguish the process, the output and a retained copy.
