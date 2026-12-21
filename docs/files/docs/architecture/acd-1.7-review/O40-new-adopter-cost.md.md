---
file: docs/architecture/acd-1.7-review/O40-new-adopter-cost.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O40-new-adopter-cost.md

## What

ACD 1.7 の審査準備で「新規採用者が負う匿名性と登録実務の負担を測る」ための事例 O40。

## Why

匿名の保守者が公開後に実名を求める登録機関への書類を依頼されたと仮定する。費用負担、署名対応、開示限界を順に確認する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O40-new-adopter-cost.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

機関の要求と身元非開示が両立しない場合に完了を保証しない。登録が済まないリスクと利用者の義務を混同しない。

## Change impact

根拠の場所は 10.3、7.6、10.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Walk a pseudonymous adopter through a registration request. Identify who pays, what can be signed and what may still be impossible to record.
