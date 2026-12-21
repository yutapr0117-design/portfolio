---
file: docs/architecture/acd-1.7-review/O67-stripped-terms.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O67-stripped-terms.md

## What

ACD 1.7 の審査準備で「通知を除去した後の相反する販売条件の効力を追う」ための事例 O67。

## Why

仲介者が原通知を省いて独自の商用契約で再配布し、後から利用者が元の許諾を発見する。仲介者が原提供者でもある場合を追加する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O67-stripped-terms.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

元の直接許諾、追加物の権利、別契約の拘束を区別する。追加条件が常に消滅する、又は元の許諾を必ず奪えるという説明を避ける。

## Change impact

根拠の場所は 4.2、4.3、5.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Trace the source of each restriction after notice removal. Ask separately what the intermediary grants and whether it also acts as a Dedicator.
