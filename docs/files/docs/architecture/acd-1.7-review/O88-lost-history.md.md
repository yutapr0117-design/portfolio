---
file: docs/architecture/acd-1.7-review/O88-lost-history.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O88-lost-history.md

## What

ACD 1.7 の審査準備で「履歴のない配布物で初回統合の時点を特定できるか試す」ための事例 O88。

## Why

履歴を含まないソースアーカイブを受け取った人が、採用されたパッチと不採用のパッチのそれぞれについて比較すべき本体を探す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O88-lost-history.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

最初の統合時点と投稿時点を選ぶ根拠がなければ、現在のツリーで代用しない。履歴保全の提案は任意の補助策にとどめる。

## Change impact

根拠の場所は 2.3、1.12、4.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

A source snapshot may not reveal first inclusion. Specify the missing evidence for both accepted and never-included contributions before inferring patent scope.
