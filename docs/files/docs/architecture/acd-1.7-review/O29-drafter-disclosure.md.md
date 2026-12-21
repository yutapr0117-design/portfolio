---
file: docs/architecture/acd-1.7-review/O29-drafter-disclosure.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O29-drafter-disclosure.md

## What

ACD 1.7 の審査準備で「機械起草・採否決定・法律意見を別々に開示する」ための事例 O29。

## Why

起草者を尋ねられた場面で、特許侵害の理論を広く書いた箇所を一つ選び、文案の由来と採否の責任者、法律意見の有無を別欄に記す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O29-drafter-disclosure.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

自動生成された解説や投票を法律家のレビュー歴に入れない。記録で特定できない役割には未確認と記す。

## Change impact

根拠の場所は header、B14、2.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

For one contested phrase, disclose drafting assistance, decision authority and legal review separately. Do not infer any of the three from the other two.
