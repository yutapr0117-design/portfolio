---
file: docs/architecture/acd-1.7-review/O20-lasting-identifier.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O20-lasting-identifier.md

## What

ACD 1.7 の審査準備で「将来の掲載変更と固定版の永続コストを切り分ける」ための事例 O20。

## Why

承認後に仮に掲載方針が変わったとして、古い配布物の版番号と利用者が取得した権利、訂正情報の告知経路を追う。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O20-lasting-identifier.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

過去の発言から現在の掲載取消手続の有無を推定しない。旧版の条文を上書きして欠陥を消せる前提なら、保守計画を差し戻す。

## Change impact

根拠の場所は 10.5、7.1、B12。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Separate a possible listing change from correction of a released version. A dated observation about removal procedures cannot establish present policy.
