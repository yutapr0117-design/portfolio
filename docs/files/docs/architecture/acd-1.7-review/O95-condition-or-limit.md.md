---
file: docs/architecture/acd-1.7-review/O95-condition-or-limit.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O95-condition-or-limit.md

## What

ACD 1.7 の審査準備で「明文の無条件規定を外したときの分類の変化を問う」ための事例 O95。

## Why

虚偽の推薦表示を免責対象外とする例で、その文を利用条件と読む場合と約束の射程を画するだけと読む場合の差を比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O95-condition-or-limit.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

条件違反による許諾終了を主張するなら、その効果を与える原文を求める。一般法だけで同じ結論になるとの推測を根拠に削除しない。

## Change impact

根拠の場所は 6.5、6.3、4.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Apply the same facts to a condition and to a limit on a promise. Identify what would actually end a permission before removing clarifying language.
