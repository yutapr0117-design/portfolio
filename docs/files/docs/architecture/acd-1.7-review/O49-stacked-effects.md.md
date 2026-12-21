---
file: docs/architecture/acd-1.7-review/O49-stacked-effects.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O49-stacked-effects.md

## What

ACD 1.7 の審査準備で「同じ利用に三つの効果を重ねる意味を反証する」ための事例 O49。

## Why

提供者自身の権利と他人から許諾された権利が混在するコードで、放棄・積極許諾・不行使のどれが各部分に働き得るか記録する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O49-stacked-effects.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

三つが常に同じ範囲という説明なら、再許諾権限のない部分を入れて再試験する。他者の権利に効力が及ぶと推定しない。

## Change impact

根拠の場所は 2.1、2.2、2.5。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Compare owned and licensed-in material side by side. For each, ask what can be surrendered, granted or promised without binding a stranger.
