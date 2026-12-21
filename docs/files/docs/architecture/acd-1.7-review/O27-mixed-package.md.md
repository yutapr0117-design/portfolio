---
file: docs/architecture/acd-1.7-review/O27-mixed-package.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O27-mixed-package.md

## What

ACD 1.7 の審査準備で「コードとデータを同梱してもソフトウェア単体で読めるか試す」ための事例 O27。

## Why

実行ファイルだけのパッケージと、検索用データベース付きの版を比較し、コード利用の前提として他の素材の権利処理が必要になる文言を探す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O27-mixed-package.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

同梱物の分離後もコード側の許可を説明できることを確かめる。データベース権の存在を全地域で仮定しない。

## Change impact

根拠の場所は 1.2、1.6、2.2。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Evaluate a program with and without its sample database. Point to any actual dependency of the software licence on a separate database right.
