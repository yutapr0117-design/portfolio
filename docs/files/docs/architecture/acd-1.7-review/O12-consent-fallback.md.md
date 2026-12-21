---
file: docs/architecture/acd-1.7-review/O12-consent-fallback.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O12-consent-fallback.md

## What

ACD 1.7 の審査準備で「人格権放棄が無効な場合の同意と不行使を分ける」ための事例 O12。

## Why

譲渡も放棄もできない実演家の権利を仮定し、翻訳の同意が個別に必要なときと不要なときの残余リスクを比べる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O12-consent-fallback.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

放棄が無効でも他の二つの効力を自動的に肯定しない。誰のどの行為を対象に同意と不行使が残るかを別々に示す。

## Change impact

根拠の場所は 2.5、2.6、2.7。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Test waiver, consent and a personal promise independently for a translated performance. None establishes that a local court accepts a blanket consent.
