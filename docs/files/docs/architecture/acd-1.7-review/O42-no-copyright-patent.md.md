---
file: docs/architecture/acd-1.7-review/O42-no-copyright-patent.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O42-no-copyright-patent.md

## What

ACD 1.7 の審査準備で「公有化後に複製を受けない製造者の許諾経路を追う」ための事例 O42。

## Why

著作権の放棄に成功した設計のうち、設計ファイルを受け取らない製造者が発注者の指図だけで製造する場合を考える。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O42-no-copyright-patent.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

対象となる特許請求項と行為を特定し、著作権許諾の受諾やファイルの取得を特許許諾の必要条件とする記述があれば再審査する。

## Change impact

根拠の場所は 1.6、2.3、2.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Trace the manufacturer's direct grant without assuming possession of the design file. The claim and the act must still fall within the patent clause.
