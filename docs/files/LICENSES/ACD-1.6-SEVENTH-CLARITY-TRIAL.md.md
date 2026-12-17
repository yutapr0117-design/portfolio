---
file: LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-17
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md / LICENSES/ACD-1.6-SIXTH-CLARITY-TRIAL.md / LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-1.6-CHANGELIST.md
---

# LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md

## What

1.6 草案の試作の 7 冊目。6 冊目（§221〜§261）の続きで、節番号は 262 から、試作の番号は T428 から。中身は、Codex が議題 123 の採用の後に出した追試 14 本（PR 9052〜9079・合計 −135 語）である。§276 は 15 本目の比較案（PR 9082・1.11・10.2・10.4 を通して詰める −137）で、§265・§274・§275 の別案である。議題 129 で、採否は 1.7 へ回した。

## Why

14 本は、どれも 6 冊目の §221 の中の同じ段落の後へ入る形で、互いに衝突した。置き換えの組が JSON で書かれていて、`measure_trial_book.py` も読めなかった。6 冊目へ足すと 800 行を越える。そこで議題 129 の決定で、本文が冊の形（前 → 後）へ逐語で写して、この冊に置いた（2026-12-17）。

## How

規則は 1 冊目の冒頭に従う。各節に、Codex の題・要約・照合する例・測定（逐語）、前 → 後の組、詰め直し、504・型 (u)・mutation の錨（measure_trial_book の節ごとの値）、先行の反例（同じ条の議題 123 の採否）、逆側、採否を置く。

## Constraints

- 草案を上書きしない。凍結版には触れない。
- 採否は 1.7 の草案で、反例と測りの後に決める（議題 129）。

## Change impact

- 1.7 で採るなら、504 が 1 以上の節（§265・§266・§271）は、閉じた根拠の台帳の行を新旧の文で当て直す。

## Audience-specific notes

- **ai**: Codex の PR 15 本（§276 の PR 9082 を含む）は、この冊の merge の後に「7 冊目の §N へ移した」と書いて閉じる（議題 129・採掘の条件）。
- **human (新卒)**: 1 冊目の冒頭の規則と、この冊の冒頭の「採否の時」から読む。
- **監査人**: 前の句 35 個は、議題 123 の採用の後の草案に、どれもちょうど 1 回在ることを照らした。
