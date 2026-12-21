---
file: docs/architecture/acd-1.7-review/O54-mobile-contributor.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O54-mobile-contributor.md

## What

ACD 1.7 の審査準備で「スマートフォンからの投稿前に特許の説明が見えるか試す」ための事例 O54。

## Why

狭い画面で規約の冒頭しか表示されず、特許の記載は送信後の確認欄に初めて現れる投稿経路を再現する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O54-mobile-contributor.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

投稿時刻より前に誰に何を提示したか裏付けられなければ、自動的な提供者扱いを前提にしない。投稿時の留保の有無も別に記録する。

## Change impact

根拠の場所は 1.11、10.1、10.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Test the last screen before submission. A patent notice first shown in a receipt cannot demonstrate what the contributor saw beforehand.
