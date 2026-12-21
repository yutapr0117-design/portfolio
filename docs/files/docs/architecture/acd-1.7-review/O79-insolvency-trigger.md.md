---
file: docs/architecture/acd-1.7-review/O79-insolvency-trigger.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O79-insolvency-trigger.md

## What

ACD 1.7 の審査準備で「倒産手続で一時停止と自動終了を分ける」ための事例 O79。

## Why

提供者の倒産後に管財人が利用停止を求め、特許の法定期間も別途満了する場合を時系列で判定する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O79-insolvency-trigger.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

文面上の終了・縮小・停止の否定と、管財人に対抗できる範囲を別記する。法定期間まで延長するとの説明は避ける。

## Change impact

根拠の場所は 7.2、7.3、2.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Distinguish an attempted stay, expiry of a patent and automatic termination under the instrument. Local insolvency effects remain a separate question.
