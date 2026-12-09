---
file: LICENSES/ACD-1.0.objection-map-reasoning.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/ACD-1.0.objection-map.md / LICENSES/REVIEWERS.md
---

# LICENSES/ACD-1.0.objection-map-reasoning.md

## What

**反論の表（`ACD-1.0.objection-map.md`）の行ごとの、我々の理由づけの全文。** 表のセルを「判定の太字＋費用を運ぶ文」に
縮めたとき（議題 106・2026-12-09）に、もとのセルの全文を行の id（`O<n>`）ごとに無改変で移した。審査者向けなので英語。

## Why

委員の Chestek 氏（2026-12-08・against #340）は、開示の後でも AI が書いた往復を不満とした。射程が添付の文書に及ぶかは
決まらないので、入口の短い経路の中の **AI の文（我々の理由）を減らし、他人の原文の割合を上げる**。不利な文は表から 1 つも落とさない。

## How

- 表のセルに残すのは、もとのセルの文を byte で抜き出したものだけ（我々の言い換えを書かない —— 条件 (6)）
- 残す文は不利・費用を運ぶ文、移すのは有利な支え（条件 (4)）
- 前後の行の集合・判定の太字・記録の番号は `compare_objection_rows.py` で照らす（条件 (5)）

## Constraints

- **ここは我々の読みで、審査者の判断ではない**（文書の冒頭に書いてある）
- 表の判定の語をこの file で変えない。変えるなら表と同じ commit で、照合の道具を回す

## Change impact

表の行を足したら id を振り、理由が長ければここへ同じ id で置く。472k（条の在りか）と 470b の面に入っている。

## Audience-specific notes

- **審査者**: 表の行の `Full reasoning` から 1 段で来られる
- **後任 AI**: 理由をここへ移して表を「有利な判定だけ」に見せるな。移すのは有利な支えで、不利な文は表に残す
