---
file: docs/architecture/acd-1.7-review/O47-pending-claim.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O47-pending-claim.md

## What

ACD 1.7 の審査準備で「出願中と登録後の期間を分けて特許専門家への問を作る」ための事例 O47。

## Why

出願中に譲渡され、その前後で製造が続き、後日登録される事例を使う。出願・譲渡・登録の三時点に対し権限と補償を照合する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O47-pending-claim.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

登録後の請求項が定義に入ることから、登録前の補償請求まで処理済みとしない。対象国と時点を指定して回答を求める。

## Change impact

根拠の場所は 1.7、7.5、header。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Ask patent counsel about pre-grant compensation separately from post-grant scope. Provide the assignment date and the conduct on each side of grant.
