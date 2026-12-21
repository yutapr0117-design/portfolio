---
file: docs/architecture/acd-1.7-review/O24-intake-location.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O24-intake-location.md

## What

ACD 1.7 の審査準備で「プロジェクト規約だけに投稿条件を移す反例を調べる」ための事例 O24。

## Why

同じ変更を独自の投稿規約を持つ上流と、追加規約のないフォークに送る。定義上の除外と投稿時だけの手続条件を照合する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O24-intake-location.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

両経路で投稿者が常に同じ権利を許諾すると読めるなら、独自規約の適用範囲と投稿者が提供者になる時点を再確認する。

## Change impact

根拠の場所は 1.11、5.4、10.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Run a patch through a project with separate inbound terms and a fork with only the stated notice. Distinguish a replacement grant from an administrative term.
