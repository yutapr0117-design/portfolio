---
file: LICENSES/rounds/2026-12-22-spdx-license-list-undefined-term-submissions-outcome-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-22-spdx-license-list-undefined-term-submissions-outcome-snapshot.txt

## What

SPDX の licenses.json（commit cc4fe1ac・745 項・OSI 承認 154）で、決める側が定めの無い語を審査で問うた 13 の提出の帰結を照らした。承認済みと記されるのは CAL-1.0 と OFL-1.1 の 2 つで、MOSL・Moritz30・Hooyami・License Zero Reciprocal・Ritchey・Open Constitution・Zeppelin・ModelGo Zero・Milenium には項が無い。W3C は 1998 年と 2015 年の項だけで、2024 年の更新の項は無い。CAL-1.0 と OFL-1.1 の項と、承認された CAL-1.0 が問われた 2 語（*Access*・*User Data* の中の *Lawful Interest*）をどう定めたかの行を、byte のまま写した。

## Why

`review-readings-11.md` §1.575 は、定めの無い語が問われた提出の帰結を数える。承認されたかどうかを、便だけでなく確かめられる形で残す。

## How

2026-12-22 12:23 UTC に `gh api` で licenses.json を取り、スクリプトで名を探した（モデルを通さない）。CAL-1.0 の本文は、§1.572 の 56 本と同じ取得の byte である。

## Constraints

一覧に項が無いことは、不承認を示さない（取り下げ・審査中・未決のこともある）。不承認の記録は、理事会と委員会の理由書の側に在る（§1.575 が引く）。

## Change impact

§1.575 の帰結の行を直すときは、この file と `ACD-1.0.board-decisions.md` の不承認の理由書の一覧を当てる。

## Audience-specific notes

- **監査人**: 承認された CAL-1.0 の *User Data* の定めには、審査で問われた *Lawful Interest* の語が無い。
