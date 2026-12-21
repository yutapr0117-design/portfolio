---
file: docs/architecture/acd-1.7-review/O93-public-record.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O93-public-record.md

## What

ACD 1.7 の審査準備で「公開中の狭い仮説が確定解釈として引用されるリスクを試す」ための事例 O93。

## Why

ごく少量の学習入力には特許許諾が及ばないという仮説だけが引用された場合を想定し、因果関係を示す英文と対置する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O93-public-record.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

反対仮説に版と検討状態が付いていなければ追記対象とする。外部発言の証拠価値を一律に肯定も否定もしない。

## Change impact

根拠の場所は 9.1、9.3、2.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Label a narrow working hypothesis with its version and status. The quantity of input and the causal link to an infringing feature are different questions.
