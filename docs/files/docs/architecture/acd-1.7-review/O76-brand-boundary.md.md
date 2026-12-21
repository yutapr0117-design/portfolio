---
file: docs/architecture/acd-1.7-review/O76-brand-boundary.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O76-brand-boundary.md

## What

ACD 1.7 の審査準備で「説明的な名前の使用と公式認定を装う表示を比較する」ための事例 O76。

## Why

フォークの由来を事実として説明する画面と、ロゴを添えて公式認定をうたう画面に同一のコードを添付する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O76-brand-boundary.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

名称の参照を商標の包括許諾と読まない。ブランドの問題から当然にコードの改変許可が消えるとする説明も修正する。

## Change impact

根拠の場所は 1.6、6.2、6.3。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Contrast truthful origin text with a purported endorsement. State exactly which interests the software grant leaves outside its scope.
