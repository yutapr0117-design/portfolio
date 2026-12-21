---
file: docs/architecture/acd-1.7-review/O73-moderation-boundary.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O73-moderation-boundary.md

## What

ACD 1.7 の審査準備で「内部の機械生成メモと本人による審査通信を区分する」ための事例 O73。

## Why

審査者から未見の質問が届いた想定で、所有者が事実関係と出典だけを確認し、自分の言葉で回答できるかを確かめる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O73-moderation-boundary.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

ライセンスを使う自由から投稿規則への適合を推定しない。本文・添付・リンク先の扱いが不明なら未確認と記し、内部文を自動転送しない。

## Change impact

根拠の場所は B14、header、10.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Keep working notes separate from the owner's correspondence. Permission to apply a licence supplies no authority to post generated material to a review forum.
