---
file: docs/architecture/acd-1.7-review/README.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-21
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# docs/architecture/acd-1.7-review/README.md

## What

候補 G・H・I、前回の 6 組の再読件数、100 事例の索引、計測用のコードを収める。

## Why

旧試案と異論のテストを別々に通すだけでは、どの説明が失効し得るかを見落とす。100 事例で直接引用しなかった §§1.4、1.10、5.2、9.2 も補う。

## How (usage)

最初に H と I の差を読み、索引の J2 から投稿者の同意と転送の例を見る。全件がそろった状態で末尾のコードをリポジトリのルートから実行する。

## Constraints

英語の一致は権利の同等性を証明しない。基準草案と比較資料の版が変われば再測定する。

## Change impact

異論表が変わると出典の照合に、草案の改訂は引用と置換位置に影響する。前回の 100 案は PR #9538 の固定した初回案を使う。

## Audience-specific notes

### For AI agents

出典の版と条番号を確認し、検出された不一致を新しい本文で読み直す。検査を通す目的で証拠を書き換えない。

### For human engineers

§4.2 と §4.3 の新しい三箇所が他の条件を変えないかを事例ごとに確認する。

### For third parties

Review the assumptions behind the comparison and identify a counterexample before treating an edit as equivalent.
