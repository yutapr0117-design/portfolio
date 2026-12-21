---
file: docs/architecture/acd-1.7-review/O8-purpose-clause.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O8-purpose-clause.md

## What

ACD 1.7 の審査準備で「目的文を除去した読解で許諾の根拠を確かめる」ための事例 O8。

## Why

§2.2の目的を述べる一文を紙面上で隠し、未知の用途に使える根拠を許諾文だけから引けるか試す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O8-purpose-clause.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

目的文だけで他者の権利まで許諾されると読まれたら、法的な作用と設計理由の位置を再検討する。

## Change impact

根拠の場所は 2.2、1.1、6.5。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Locate the operative grant before relying on the statement of purpose. An aspiration cannot supply rights the publisher never held.
