---
file: docs/architecture/acd-1.7-review/O6-product-substitution.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O6-product-substitution.md

## What

ACD 1.7 の審査準備で「製品名を差し替えるだけの再利用性テストを超える」ための事例 O6。

## Why

会社のSDKを匿名の個人のCLIに置き換え、企業固有の登録先や承諾者を探さず同じ適用手順を完了できるか。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O6-product-substitution.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

文面を書き換えないと個人に適用できない箇所を列挙する。通知に記す事実と本文の変更を区別する。

## Change impact

根拠の場所は 1.3、10.3、1.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Repeat the application with an unrelated publisher and a different product. The test fails if a named vendor or service must participate.
