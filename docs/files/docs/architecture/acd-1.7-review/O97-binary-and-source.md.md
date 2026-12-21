---
file: docs/architecture/acd-1.7-review/O97-binary-and-source.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O97-binary-and-source.md

## What

ACD 1.7 の審査準備で「バイナリ許諾と改変用ソースの提供状況を別に判定する」ための事例 O97。

## Why

同一プログラムをバイナリのみで配る場合と、対応する改変用ソースを取得できる場合を比較し、許可と実際の入手経路を二欄で示す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O97-binary-and-source.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

オブジェクト形式の許可だけを根拠に配布の開放性を断定しない。ソースの所在・版対応・編集可能性を別に確認する。

## Change impact

根拠の場所は 2.2、1.8、4.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Record permission to distribute a binary alongside the actual availability of matching, modifiable source. Neither finding supplies the other.
