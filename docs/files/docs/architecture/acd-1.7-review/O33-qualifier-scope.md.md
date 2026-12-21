---
file: docs/architecture/acd-1.7-review/O33-qualifier-scope.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O33-qualifier-scope.md

## What

ACD 1.7 の審査準備で「法令上の限度を一か所に集めたときの射程を試す」ための事例 O33。

## Why

人格権放棄と責任制限に同じ強行規定がかかると仮定する。各条だけを抜き出した読みと共通の限定句を参照した読みを比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O33-qualifier-scope.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

単に反復を数えず、限定句の対象の列挙から外れる効果を記録する。特有の例外が抜ける短縮案は保留する。

## Change impact

根拠の場所は 2.7、2.6、8.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Check whether the shared qualifier reaches each legal act being shortened. Keep mandatory carve-outs visible when quoting liability language.
