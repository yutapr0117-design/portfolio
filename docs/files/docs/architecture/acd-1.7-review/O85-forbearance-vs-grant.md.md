---
file: docs/architecture/acd-1.7-review/O85-forbearance-vs-grant.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O85-forbearance-vs-grant.md

## What

ACD 1.7 の審査準備で「既存条件を執行しない約束と追加の授権を対照する」ための事例 O85。

## Why

既存許諾の表示条件を執行しない約束を追加し、データベースの抽出と特許対象の実施を望む利用者に十分かを行為別に比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O85-forbearance-vs-grant.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

既存案に既にある権限は差分に数えない。条件を問わない約束だけで新しい種類の権利まで付与したと説明しない。

## Change impact

根拠の場所は 2.5、2.3、1.6。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Start with an incumbent plus forbearance. Credit every permission already present and identify any remaining need for an affirmative grant.
