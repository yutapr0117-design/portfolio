---
file: docs/architecture/acd-1.7-review/O44-affiliate-control.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O44-affiliate-control.md

## What

ACD 1.7 の審査準備で「関連会社名義の特許について支配の有無を二通り試す」ための事例 O44。

## Why

同一グループ内で特許を保有する子会社が、親会社に無償の許諾権限を与える場合と行使権限だけを与える場合を比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O44-affiliate-control.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

資本関係だけで特許許諾を認定しない。許諾と不行使の主体および既存契約上の協力義務を確認できないときは未確定とする。

## Change impact

根拠の場所は 1.7、2.3、2.5。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Replace corporate affiliation with actual authority facts. Distinguish the ability to license from standing to enforce and any duty to assist.
