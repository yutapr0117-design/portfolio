---
file: docs/architecture/acd-1.7-review/O70-duration-clock.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O70-duration-clock.md

## What

ACD 1.7 の審査準備で「権利の存続期間と契約期間の読みを区別する」ための事例 O70。

## Why

著作権と特許が異なる年に切れ、一方だけが復活する例で、各許諾と受諾可能な期間の開始・終了を追う。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O70-duration-clock.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

一つの無期限契約に読み替えたり、期間満了後も権利が存続すると扱ったりする説明は除く。復活の効果は現地法に照らして留保する。

## Change impact

根拠の場所は 2.4、4.2、2.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Use two rights with different expiry dates. Distinguish duration of each permission from the window for accepting an offer and from any mandatory termination rule.
