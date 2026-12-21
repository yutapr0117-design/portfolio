---
file: docs/architecture/acd-1.7-review/O39-cross-community.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O39-cross-community.md

## What

ACD 1.7 の審査準備で「異なる開発コミュニティで同じ不足を再現する条件を決める」ための事例 O39。

## Why

組込み機器の保守者と数値計算ライブラリの保守者に、予定された組合せで生じる特許上の不足を独立に説明してもらう想定で比較表を設計する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O39-cross-community.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

公開された具体例、比較した既存案、採用を阻んだ理由の三点が揃うまでは仮説とする。同じ上流の複数配布を別需要としない。

## Change impact

根拠の場所は B2、B10、2.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Seek independent statements of the same unmet need across projects. A comparison of licence texts measures available terms, not demand.
