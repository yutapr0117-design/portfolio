---
file: docs/architecture/acd-1.7-review/O48-submission-cut.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O48-submission-cut.md

## What

ACD 1.7 の審査準備で「草案の比較作業と審査に出す版の境界を設ける」ための事例 O48。

## Why

短縮案が二つ残り、片方の適用通知だけが更新された場面で、審査対象の本文、識別子、未決事項が一意に定まるか確認する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O48-submission-cut.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

選択を審査者に委ねる文面や対象版が混在する資料は準備中と扱う。1.6 用の判定記録は次版の合格証に転用しない。

## Change impact

根拠の場所は header、gate、10.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Select one review text and reconcile its notices before any submission. Work on possible alternatives belongs in a separate record.
