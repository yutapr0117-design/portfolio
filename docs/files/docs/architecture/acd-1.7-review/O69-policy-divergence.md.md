---
file: docs/architecture/acd-1.7-review/O69-policy-divergence.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O69-policy-divergence.md

## What

ACD 1.7 の審査準備で「異なる審査団体の通知維持に関する評価を別記する」ための事例 O69。

## Why

OSI、FSF、Debian の三欄を用意し、表示を省略できる点に関する版別の公表判断が存在するかをそれぞれ調べる手順を定める。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O69-policy-divergence.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

一団体の見解を他団体の判断に転記しない。一般的な方針、個人の発言、当該版への正式判断を区別し、証拠のない欄は未確認にする。

## Change impact

根拠の場所は 4.2、4.4、B2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Require a dated, version-specific record for each organisation. A general view about removal of notices is different from a finding about this proposal.
