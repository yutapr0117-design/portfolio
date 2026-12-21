---
file: docs/architecture/acd-1.7-review/O71-draft-lineage.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O71-draft-lineage.md

## What

ACD 1.7 の審査準備で「起草経緯の短縮で人と機械の役割が逆転しないか点検する」ための事例 O71。

## Why

公開用に起草経緯を一文へ圧縮したとき、発案者・英語条文の作成者・最初の公開者がすべて同一と誤読されないかを原記録と照らす。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O71-draft-lineage.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

公開した事実だけで人が条文を執筆したと扱わない。機械起草の範囲と後の人の決定を裏付ける履歴を示せない部分は保留する。

## Change impact

根拠の場所は header、B14、10.6。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Check the condensed provenance statement against the drafting history. First publication does not identify who composed the operative language.
