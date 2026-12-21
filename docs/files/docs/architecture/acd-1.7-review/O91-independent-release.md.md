---
file: docs/architecture/acd-1.7-review/O91-independent-release.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O91-independent-release.md

## What

ACD 1.7 の審査準備で「他の権利者による採用を無断の再掲と区別する」ための事例 O91。

## Why

別アカウントが既存の配布物を転載した例と、自作モジュールを追加し自分の通知で公開した例を対照する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O91-independent-release.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

作者の権限・対象物・版付きの適用通知を確認できなければ他の採用者と数えない。根拠のない違法性の推定も避ける。

## Change impact

根拠の場所は 10.2、10.3、B2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Look for a distinct grantor applying a named version to its own material. A repost alone establishes neither independent adoption nor infringement.
