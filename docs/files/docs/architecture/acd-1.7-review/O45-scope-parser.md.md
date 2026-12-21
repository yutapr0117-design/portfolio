---
file: docs/architecture/acd-1.7-review/O45-scope-parser.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O45-scope-parser.md

## What

ACD 1.7 の審査準備で「長い例外文の係り先を二人の読みで照合する」ための事例 O45。

## Why

商標の出所表示、由来を事実として述べる行為、既存の表示を残す行為を並べ、各例外がどこに係るかを独立に図示する手順を作る。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O45-scope-parser.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

二人の読みで例外の係り先が違い、同じ事例の結論も変わる場合は語数を理由に現状を維持しない。分割すべき境界を記録する。

## Change impact

根拠の場所は 5.4、6.2、6.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Ask two readers to attach the exceptions independently. Escalate a divergent parse when it changes the answer for a truthful origin reference.
