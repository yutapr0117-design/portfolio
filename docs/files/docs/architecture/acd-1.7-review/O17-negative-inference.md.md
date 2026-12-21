---
file: docs/architecture/acd-1.7-review/O17-negative-inference.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O17-negative-inference.md

## What

ACD 1.7 の審査準備で「出力の例示から非自動の改変を除外する誤読を試す」ための事例 O17。

## Why

同じ短い翻訳を人間と自動処理がそれぞれ作った場合に、Result に該当しない経路でも翻訳・再配布の文言が見つかるか調べる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O17-negative-inference.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

人手の翻訳に許可が要るという回答なら、一般許諾との接続を見直す。翻訳に生じる新規の権利まで移るとは書かない。

## Change impact

根拠の場所は 1.8、2.2、4.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

A manual translation may fall outside Result. Locate its permission without expanding the definition of an automated result.
