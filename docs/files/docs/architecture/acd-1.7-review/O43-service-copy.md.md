---
file: docs/architecture/acd-1.7-review/O43-service-copy.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O43-service-copy.md

## What

ACD 1.7 の審査準備で「有料サービスと提供済み複製の規則が衝突しないか試す」ための事例 O43。

## Why

有料APIがソースの一部を返し、取得頻度と取得後の再利用を同時に制限する。課金、レート制限、取得後の利用を個別に判定する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O43-service-copy.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

サービス条件の例外で取得後の複製の改変まで禁止できる読みが残れば、その経路を示し本文の調整対象とする。

## Change impact

根拠の場所は 5.4、5.5、5.6。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Split payment for service, throttling a download and restricting a downloaded copy. Each step needs a separate textual basis.
