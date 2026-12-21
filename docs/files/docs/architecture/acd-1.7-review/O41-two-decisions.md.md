---
file: docs/architecture/acd-1.7-review/O41-two-decisions.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O41-two-decisions.md

## What

ACD 1.7 の審査準備で「OSD各項の確認と新規承認の判断を分離する」ための事例 O41。

## Why

利用制限の疑問がすべて解けた場合でも、既存ライセンスとの差と読解負担が残る想定で審査メモを二段に分ける。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O41-two-decisions.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

自由な利用が可能という回答を独自性・需要の証拠として転記しない。未確認の判断項目を空欄のまま可決扱いにしない。

## Change impact

根拠の場所は 4.1、B10、B13。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Record freedom to use and reasons to add another licence as distinct findings. Resolve duplication and comprehension costs on their own evidence.
