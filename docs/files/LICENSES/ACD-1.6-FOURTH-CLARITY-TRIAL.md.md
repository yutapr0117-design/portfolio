---
file: LICENSES/ACD-1.6-FOURTH-CLARITY-TRIAL.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-11
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md / LICENSES/ACD-1.6-SECOND-CLARITY-TRIAL.md / LICENSES/ACD-1.6-THIRD-CLARITY-TRIAL.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-1.6-CHANGELIST.md
---

# LICENSES/ACD-1.6-FOURTH-CLARITY-TRIAL.md

## What

1.6 草案の試作の 4 冊目。3 冊目（`ACD-1.6-THIRD-CLARITY-TRIAL.md`・§77〜§155）の続きで、節番号 156 から先を置く。§156 は T326（4.2 の申込みの承諾の期間・Hermes の issue 8414・台帳 LH-111）—— 議題 111 の採用に間に合わず、6 回目の法域の読みの後の議題の材料。

## Why

3 冊目が 908 行になり、T326 と 6 回目の A（T327 から）を足すと予算（950 行）と Check 365（1,000 行）に届くので、節の単位で分けた。§1〜§155 の節番号は外の冊から引かれているので動かしていない。

## How

規則は 1 冊目の冒頭に従う。本文が試作を書く → ドシエが反例 → 採掘が前例と一次の法源 → 機械層が測り → 合議 → 草案・一覧・表を同じ commit で。

## Constraints

- 草案を上書きしない。凍結版（1.0〜1.5）には触れない。
- 6 回目と 7 回目の法域の読みの間は、草案の区切り線より下を動かす PR は合議にかける（議題 98）。
- 他の AI の issue・PR から来た種は、出所の番号を節の見出しに書く。

## Change impact

- 採った変更は草案の冒頭の一覧・`CHANGES-ACD-1.6-FROM-1.5.txt`・`CHANGES-ACD-1.6.txt`・`ACD-1.6-CHANGELIST.md` の主表へ同じ commit で（Check 468s・468n）。
- 1,000 行の手前（Check 365）で 5 冊目へ分ける。

## Audience-specific notes

- **ai**: 新しい試作はこの file の末尾に節を足す。§77〜§155 への追記は 3 冊目へ。
- **human (新卒)**: 1 冊目の冒頭の規則から読むと、ここに並ぶ判断の理由がわかる。
- **監査人**: §156 は、採用の PR の merge に間に合わず PR の無い branch に残った commit の中身を、次の議題の材料として書き直した節である。
