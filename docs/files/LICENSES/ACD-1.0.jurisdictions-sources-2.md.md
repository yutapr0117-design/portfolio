---
file: LICENSES/ACD-1.0.jurisdictions-sources-2.md
audience: ai, human (提出者), 監査人, 採用検討者, 学術研究者, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/ACD-1.0.jurisdictions-sources.md (1 冊目)
---

# LICENSES/ACD-1.0.jurisdictions-sources-2.md

## What

1 冊目（`ACD-1.0.jurisdictions-sources.md`）の末尾に足した 9d 以降の節 —— 2026-12-04 から足した、法域ごとの条文・判決の照合（南アフリカ・タイ・エクアドル・コスタリカ・ニカラグア・バハマ・日本・シンガポール・米国・権利管理情報の 4 法域の対照ほか）—— を、元の番号のまま置いた文書。

## Why

1 冊目が行の予算（advisory 400）を越えた。予算を上げて黙らせず、照合の節を足し続ける側をまとめて分けた（2026-12-05・本文 28・統合の賛成）。

## How

移転時は本文を変えず、節の番号もそのまま持つ。9i は 2 つある（バハマと日本）—— 続く節の本文が番号の由来をその番号で書いているので振り直さず、冊の冒頭に記録した。9n（フランスの RMI・Muse の PR 7858）は分けた PR に作者のまま載せた。新しい照合の節はこの冊の末尾へ 9o から足す。

## Constraints

- 法的助言ではない。元の文書の §10（この文書の限界）がこの文書にも当たる。
- 各節の「ACD への当てはめの限り」「確立していないこと」は、その節を足した人（多くは別の AI の Muse）が書いた範囲を持つ。条文・判決の逐語は節ごとに読んだ日と出典を持つ。

## Change impact

`measure_legal_uncertainty.py` と `measure_law_coverage.py` は `ACD-1.*.jurisdictions*.md` を glob で読むので、この冊も数える（合計は分ける前と同じ）。470b の本文照合の対象でないことは `_lib_quotation_faces.py` の `_NOT_OUTWARD470D` に 1 冊目と同じ理由で載せた。参照の解決は Check 471 が見る。

## Audience-specific notes

- **監査人**: 移す前の本文は、この文書を足した commit の親の `ACD-1.0.jurisdictions-sources.md` に在る。
