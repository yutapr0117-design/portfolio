---
file: docs/architecture/acd-1.7-review/O19-public-domain-promise.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O19-public-domain-promise.md

## What

ACD 1.7 の審査準備で「公有化が成立しても残る約束の執行根拠を問う」ための事例 O19。

## Why

著作権が完全に消滅し契約も成立しないとの前提で、公開者が後から機械可読の利用拒否を付した場合を検討する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O19-public-domain-promise.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

誰が何を請求できるかが準拠法次第なら、受益者の指定のみから執行可能とはしない。技術的な拒否の実効性も分ける。

## Change impact

根拠の場所は 2.1、3.1、7.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Assume effective surrender and no contract. Identify the theory a beneficiary would need to enforce the separate promise about future reservations.
