---
file: docs/architecture/acd-1.7-review/O21-unknown-signal.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O21-unknown-signal.md

## What

ACD 1.7 の審査準備で「利用者が知らない第三者の利用拒否を切り分ける」ための事例 O21。

## Why

自動収集の直前に配信事業者が拒否ヘッダーを上書きする。公開者自身の留保と別の権利者の独立の留保を区別できるか調べる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O21-unknown-signal.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

信号を知らなかっただけで全権利の処理が済むと書いた場合や、受領者が撤回を行うと読める場合は説明を訂正する。

## Change impact

根拠の場所は 3.1、6.1、4.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Separate a signal placed by a host from a reservation by an independent rightsholder. The ability to withdraw it is a fact to establish.
