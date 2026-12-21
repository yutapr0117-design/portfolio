---
file: docs/architecture/acd-1.7-review/O51-rights-discovery.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/O51-rights-discovery.md

## What

ACD 1.7 の審査準備で「無表示のバイナリから許諾を発見する経路を試す」ための事例 O51。

## Why

再配布で表示を失った実行ファイルだけを渡し、利用者が任意の公開記録から同一リリースの許諾に到達できるかを調べる。

## How (usage)

[照合ツール](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py)（PR #9544）と本ファイルを同じツリーに置き、ルートから実行する。

```sh
python3 docs/architecture/acd-1.7-review/verify.py --mutate docs/architecture/acd-1.7-review/O51-rights-discovery.md
```

別の候補は `--draft <path>` で指定する。

## Constraints

発見できなければ探索上の障害として記録する。署名付き台帳などの補助策を入れるときも再配布の条件として要求しない。

## Change impact

根拠の場所は 4.2、2.4、10.1。異論表の該当行の要約や出典が変わったときは、旧版に対する判断をそのまま使わず再評価する。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

前提が崩れる場合と追加で必要な証拠を区別する。

### For third parties

Measure whether the recipient can find the original release. A voluntary provenance record may help discovery without becoming a condition of use.
