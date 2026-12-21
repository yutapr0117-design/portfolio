---
file: docs/architecture/acd-1.7-review/O22-steward-parity.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O22-steward-parity.md

## What

ACD 1.7 の審査準備で「管理者と第三者による同じ改訂の扱いを比較する」ための事例 O22。

## Why

管理者と外部の開発者が同じ二行を改訂して同じ名称で公開する。ライセンス文書を改訂する場合と対象プログラムを改変する場合を分ける。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O22-steward-parity.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

文書の命名に残る役割差を開示する。コードの利用にも管理者固有の特典が見つかれば、文書限定という説明を撤回する。

## Change impact

根拠の場所は 10.5、10.6、10.7。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Run the same edit under two identities. Describe the residual naming privilege even if no difference is found in software permissions.
