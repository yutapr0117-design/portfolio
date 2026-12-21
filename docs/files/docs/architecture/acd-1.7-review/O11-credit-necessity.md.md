---
file: docs/architecture/acd-1.7-review/O11-credit-necessity.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O11-credit-necessity.md

## What

ACD 1.7 の審査準備で「氏名表示を省く配布で人格権条項を残す理由を試す」ための事例 O11。

## Why

作者表示のない実行ファイルを配布する例で、経済的権利の許諾だけの場合と、人格権への同意も明示した場合の説明を比較する。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O11-credit-necessity.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

同意が機能し得る具体的な利用場面を挙げられなければ、分量に見合う独自性という主張を弱める。

## Change impact

根拠の場所は 1.5、2.6、B8。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Name the extra protection sought for an uncredited binary and the jurisdictions still needing advice. Do not count every reference to attribution as a separate benefit.
