---
file: LICENSES/ACD-1.0.gap-census.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.0.comparison.md / LICENSES/ACD-OSI-BOTTLENECKS.md
---

# LICENSES/ACD-1.0.gap-census.md

## What

**ACD-1.0 が埋めると主張する 3 つの gap**（(a) AI 学習 / TDM の明示許諾、(b) 公有等価ツールでの明示特許許諾、
(c) 許諾が学習済みモデル・パラメータ・出力に及ぶこと）を、**OSI 承認済みで非 deprecated の 141 本すべて**に
1 本ずつ当てた表と、その結論・逆側の記録。

## Why

gap 論は「既存は X を持たない」という全称の主張で、**比較対象を選ぶのが我々である限り検証にならない**。
`gap-measurements.md` §1.97 は同じ 141 本で「条件の有無」を数えたが、**gap そのものを 1 本ずつ当てた表は無かった**。
全数で当てると、**有利な結論（(a)・(c) で名指しする本は 0）と同時に、不利な材料**
（許容型 ＋ 明示特許は既に在る / 作品から作った物へ特許を及ぼす CERN-OHL / 出力を外に置く GPL 系）が出る。

## How

- SPDX `license-list-data` の `licenses.json`（版数は本文に記載）で集合を決め、各 text を取得して sha256 を記録
- 語の出現を正規表現で数え、**0 でない命中はすべて文脈を読んで判定**（誤命中は本文の節に列挙）
- 補助のデータベース権の節は `non-patent intellectual property` の一致数を**その表現の本数**に限定する。MPL-2.0 §2.1(a) と CDDL-1.0 §2.1(a)・§2.2(a) は別表現の明示許諾の例であり、CAL だけが著作権以外の権利へ届くという全称の結論には使わない。対象・条件はそれぞれの条文で確認する。
- 特許許諾の有無と範囲は**人が読んで分類**した（判定基準は本文）
- **本文中の件数は全て表を数えて生成**しており、手で書いていない

## Constraints

- 本文・表は **`.github/scripts/generate_gap_census.py` の生成物**（取得 `--fetch` / 生成 / 一致確認 `--check`）。
  **手で編集しない**。手で判定した分類（特許許諾の種類と範囲）はスクリプト内のデータで、
  `patent` を含むのに未分類の本が現れると生成が止まる（読まずに既定値へ落とさない）
- **凍結中の本文（ACD-1.0 / 1.1）・`against.md`・bottleneck register・errata・1.2 草案には触れていない**。
  ここからの還元は各所有者の判断に委ねる（本文末尾の「拾う側へ」）
- Check 459 が索引（`LICENSES/README.md`）からの到達性を、Check 461c が `last-updated` を強制

## Change impact

SPDX の承認済み集合が変わったら（新規承認・deprecated 化）、**表を作り直す**。
表の数を手で直すと、表と文の数が食い違う。

## Audience-specific notes

- **審査者・第三者**: 「拾う側へ」の英文 1 文は**逆側の 1 文と対で**使う前提で書いてある
- **次の AI**: gap を主張する文を書く前にここを読む。**(b) は連言でしか立たない**ことを落とさない
