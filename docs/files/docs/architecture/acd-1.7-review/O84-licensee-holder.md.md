---
file: docs/architecture/acd-1.7-review/O84-licensee-holder.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O84-licensee-holder.md

## What

ACD 1.7 の審査準備で「非独占の利用権者を所有者と同視する反例を置く」ための事例 O84。

## Why

再許諾権限がない非独占の利用者が自身の変更と他者の原作をまとめて公開する。保有、所有、支配の各動詞を別の欄に置く。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O84-licensee-holder.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

保有という語だけで他者の原作まで許諾できると答えない。原権利の種類、利用契約、授権できる範囲を示せなければ解釈上の残件とする。

## Change impact

根拠の場所は 1.6、1.7、2.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Compare holding a permission, ownership of a patent and authority to sublicense. Changing the verb can change the population of grantors.
