---
file: docs/architecture/acd-1.7-review/O96-vacant-office.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O96-vacant-office.md

## What

ACD 1.7 の審査準備で「管理者が後任を指定せず不在になった場合を調べる」ための事例 O96。

## Why

管理者が役割を譲渡せず活動を停止する。既存版の採用、同じ識別子系列での新版、別名での派生文書の公開を別々に検討する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O96-vacant-office.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

管理者不在でも既存版を使えることから、誰でも正式な新版を発行できるとは推定しない。未指定の後継者を事実として補わない。

## Change impact

根拠の場所は 10.6、10.5、B12。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Model an unfilled office. Distinguish continuing adoption of an existing version, use of the reserved series and publication under a fresh name.
