---
file: docs/architecture/acd-1.7-review/O75-paid-distribution.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O75-paid-distribution.md

## What

ACD 1.7 の審査準備で「売上規模と有料コピーの対価を切り離して検証する」ための事例 O75。

## Why

個人が無償で配る場合と企業が同じものを有料で再販する場合に、提供者が売上連動の利用料を課せる文があるか探す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O75-paid-distribution.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

個々のコピー代やサポート料を、再販ごとに許諾者へ納めるロイヤルティと混同しない。規模で権限が変わる経路があれば明示する。

## Change impact

根拠の場所は 2.2、4.2、5.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Hold the program fixed and vary price and scale. Separate a negotiated delivery charge from a royalty demanded for permission to redistribute.
