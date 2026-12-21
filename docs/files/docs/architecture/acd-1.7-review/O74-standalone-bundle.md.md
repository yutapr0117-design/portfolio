---
file: docs/architecture/acd-1.7-review/O74-standalone-bundle.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O74-standalone-bundle.md

## What

ACD 1.7 の審査準備で「別紙とオンライン解説を外した配布物で完結性を確かめる」ための事例 O74。

## Why

リポジトリから許諾本文だけを取り出し、採用者が第三者の許諾書や外部ポリシーを加えずに権利付与と文書の再配布を説明できるか確認する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O74-standalone-bundle.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

外部の規約を読まなければ必須の条件が定まらないなら該当参照を特定する。任意の解説や事実の証拠と混同しない。

## Change impact

根拠の場所は 1.1、2.4、10.7。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Remove every appendix and online guide. Audit what a new project can grant and how it can distribute the instrument using only its operative text.
