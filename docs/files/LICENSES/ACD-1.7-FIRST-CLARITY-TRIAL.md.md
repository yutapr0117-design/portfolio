---
file: LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-27
canonical-ref: LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md / LICENSES/ACD-1.7-DRAFT.txt / LICENSES/ACD-1.7-CHANGELIST.md / docs/architecture/acd-1.7-trials/FIX-FORMS.md
---

# LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md

## What

1.7 草案の試作の 1 冊目。7 冊目（§262〜§291）の続きで、節番号は 292 から、試作の番号は T458 から。§292 は台帳 LH-139 を閉じる直し（+3）、§293〜§334 は短縮案の直しの形 42 節（docs/architecture/acd-1.7-trials/FIX-FORMS.md の表を節にしたもの）。§420（T585）は 1.8 の候補で、§406（T571）と同じ 7.5 の文を書き換える。

## Why

1.7 の採否の議題（141 の予定）が採るのは Codex の原形でなく直しの形で、採用の道具は冊の「前 → 後」の組を読む。番号を続けるのは、Check 471 が「§N」を全冊の見出しの和で解決するため。

## How

節は本文（27cebe）が書き、反例の読み手（採掘・ドシエ）が逐語で照らした。測りは main の measure_trial_book（504・(u)・錨・468u・468d）。

## Constraints

本文の単独編集者は本文。採否は議題で決める。凍結した版に触れない。

## Change impact

節を足すと 471 の節の参照の母数と 468y / 509 の対象が増える。採った節は 1.7 の CHANGELIST の主表から引かれる。

## Audience-specific notes

- 審査者: 試作であって、草案に入った語ではない。入った語は CHANGELIST の主表が示す。
- 実装者: 採るときは `--book` でこの冊を連ね、`--select` は節の番号で書く。
