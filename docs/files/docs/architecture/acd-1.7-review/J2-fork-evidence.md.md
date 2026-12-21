---
file: docs/architecture/acd-1.7-review/J2-fork-evidence.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/J2-fork-evidence.md

## What

ACD 1.7 の審査準備で「別フォークへの移植で投稿同意と初回統合の記録をつなぐ」ための事例 J2。

## Why

元の投稿が採用されず、別人がミラーから選んで別フォークへ取り込む。元の事前表示、投稿者の権限、移植者の変更、最初の統合先を時系列で照合する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/J2-fork-evidence.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

移植日を元の投稿者の同意日としない。誰のどの投稿が対象か不明なときは二つの履歴を保存し、特許範囲を一つに決めない。

## Change impact

根拠の場所は 1.11、10.4、2.3、10.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Reconstruct two submissions across a cherry-pick. Link each actor to its own notice and host history before selecting a patent comparison date.
