---
file: docs/architecture/acd-1.7-review/O58-blind-comparison.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O58-blind-comparison.md

## What

ACD 1.7 の審査準備で「管理者の知名度を伏せて同じ評価軸を適用する」ための事例 O58。

## Why

管理者の名前と所属だけを伏せて、第三者が採用できる条件と将来の版管理を評価する。その後に管理者情報を戻す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O58-blind-comparison.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

開示後に評価が変わったら、継続性に関する新事実と肩書への印象を分ける。著名な先例と同じ判断が得られると推定しない。

## Change impact

根拠の場所は B12、10.6、10.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Score reuse and publication authority with identities masked. On unmasking, record only new facts that bear on governance.
