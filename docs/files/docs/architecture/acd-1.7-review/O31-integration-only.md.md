---
file: docs/architecture/acd-1.7-review/O31-integration-only.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O31-integration-only.md

## What

ACD 1.7 の審査準備で「統合で初めて侵害し得る特許請求項を対照する」ための事例 O31。

## Why

単独では機能しないパッチを当初の本体に組み込む場合と、翌年に別機能を追加した本体で同じパッチを使う場合を対照する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O31-integration-only.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

統合時点を固定しても、原因となる構成要素と請求項の支配を特定できなければ許諾対象と断言しない。処理結果の経路も区別する。

## Change impact

根拠の場所は 2.3、1.11、10.4。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Isolate an integration-only claim. Test the first included host and a later host separately before asserting coverage under paragraph (a).
