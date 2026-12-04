---
file: LICENSES/rounds/2026-08-license-review-openmdw-fontana-exhaustion-implied-license-vary-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-08-license-review-openmdw-fontana-exhaustion-implied-license-vary-observed.txt

## What

license-review 2026-08 の OpenMDW の審査から、Richard Fontana 氏の 2026-08-15 21:01 の 1 通を無改変で置いた（GPLv2 が特許の主張に置く限りの源が消尽か黙示の許諾なら、その限りは法域で大きく違う、という文を引いた）。**引いた文は本人の地の文ではなく、GPLv3 の第 3 討議草案の理由書（FSF・2007）の文である** —— 写しの L76-L78 *"The matter is discussed at some length in the Third Discussion Draft Rationale (March 2027)"*（2007 の書き誤りと読める）・*"I'll quote"*、L84 の `<begin>` から引用（2026-12-04 に本文 28 が写しで読んで指摘し、採掘が直した）。

## Why

1.6 の試作 T215 の項 B の前例。下流の保護を消尽や黙示に任せると法域で変わる、という材料（項 B の向きを支える）。帰属は「FSF の理由書の文を、Fontana 氏が 2026-08-15 に OpenMDW の審査で引いた」と書く。

## How

公開アーカイブのローカルの写しから 2026-12-05 に切り出した（`add_round.py`）。先頭に最小限のヘッダを足し、`----- begin verbatim -----` より下は無改変である。

## Constraints

無改変保存の場所なので本文を直さない（`rounds/README.md`）。

## Change impact

このファイルの通を引く節を直すときは、引用が本文に在るかを確かめる。

## Audience-specific notes

- **監査人**: 引用は元のアーカイブの月に当てて確かめられる。
