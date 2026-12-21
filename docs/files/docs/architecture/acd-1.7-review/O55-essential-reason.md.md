---
file: docs/architecture/acd-1.7-review/O55-essential-reason.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O55-essential-reason.md

## What

ACD 1.7 の審査準備で「独自性の説明から無権利の部分を引いて再評価する」ための事例 O55。

## Why

自動生成部分への権利主張を外した説明を作り、権利のある入力に由来する特許上の機能と利用留保の処理の両方が必要な例を探す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O55-essential-reason.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

無権利の素材が使える点だけが残ったら独自性の根拠から除く。両機能を同時に求める利用者が実在するかは別途示す。

## Change impact

根拠の場所は 3.2、2.3、3.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Remove the no-rights example. Explain the joint need for patent coverage and treatment of reservations using protected inputs, then ask for demand evidence.
