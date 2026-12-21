---
file: docs/architecture/acd-1.7-review/O30-broken-reference.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O30-broken-reference.md

## What

ACD 1.7 の審査準備で「非専門家起草への批判を条文参照の反証課題に変える」ための事例 O30。

## Why

表示の省略だけを理由に虚偽表示の例外が使えるという反論を置き、例外から定義に戻って引用と結論の整合を確かめる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O30-broken-reference.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

単なる省略と架空の推薦文を区別できない場合は具体的な用例を追加する。起草者の肩書だけで採否を決めない。

## Change impact

根拠の場所は 5.4、6.3、4.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Test the false-representation cross-reference against silence and against a fabricated endorsement. A drafting concern needs a reproducible reading.
