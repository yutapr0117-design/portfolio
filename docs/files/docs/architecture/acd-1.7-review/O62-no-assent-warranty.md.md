---
file: docs/architecture/acd-1.7-review/O62-no-assent-warranty.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O62-no-assent-warranty.md

## What

ACD 1.7 の審査準備で「受諾がない利用で保証排除を主張できるか切り分ける」ための事例 O62。

## Why

受領者が通知を読まず使用を始め、欠陥による損害が発生する事例で、利用許諾の取得、保証排除、責任制限を三段に分ける。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O62-no-assent-warranty.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

許諾を得たという一点で保証放棄への同意まで推定しない。強行法と受諾の要否は法域別に未確認として残す。

## Change impact

根拠の場所は 4.2、8.1、8.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Analyse permission, exclusion of warranties and limitation of liability independently for a recipient who never saw the text.
