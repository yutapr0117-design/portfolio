---
file: docs/architecture/acd-1.7-review/J3-lost-notice-reliance.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/J3-lost-notice-reliance.md

## What

ACD 1.7 の審査準備で「通知が消え公開解説だけが残ったときの誤誘導を再現する」ための事例 J3。

## Why

表示を省いた販売用バイナリを取得し、検索で別版の狭い解釈だけが見つかったとする。配布物、元の適用通知、対象版の本文、公開メモの順に証拠を再構成する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/J3-lost-notice-reliance.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

公開メモの一致だけで対象版を確定しない。元の適用と資料の日時を復元できないときは、権利範囲と発見可能性をそれぞれ未確認とする。

## Change impact

根拠の場所は 10.1、4.2、9.1、10.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Recover the connection between artifact, original notice and governing version before relying on a public explanation. A search result can point to a different draft.
