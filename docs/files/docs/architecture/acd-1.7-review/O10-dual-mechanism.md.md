---
file: docs/architecture/acd-1.7-review/O10-dual-mechanism.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O10-dual-mechanism.md

## What

ACD 1.7 の審査準備で「公有化と許諾の働きを四象限で点検する」ための事例 O10。

## Why

放棄と許諾の各々が有効・無効となる四通りを作り、残る不行使の約束を別の欄に書き出す。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O10-dual-mechanism.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

どちらも無効な仮定を落とさない。不行使が残るかは独立に精査し、公有化したと結論しない。

## Change impact

根拠の場所は 2.1、2.2、2.7。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Test all four combinations of effective surrender and effective licence. In the double-failure case identify any surviving promise and its beneficiary before describing practical coverage.
