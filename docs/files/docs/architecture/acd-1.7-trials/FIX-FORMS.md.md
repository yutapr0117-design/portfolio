---
file: docs/architecture/acd-1.7-trials/FIX-FORMS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-21
canonical-ref: docs/architecture/acd-1.7-trials/COMPARISON.md / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137・議題 136 の物差し)
---

# docs/architecture/acd-1.7-trials/FIX-FORMS.md

## What

この dir の短縮案のうち、5 人の反例が「割れうる」と判じた案と、468u / 468d の目印を消す案について、5 人の側が組んだ直しの形の一覧 (44 行)。各行は前 (1.6 草案の逐語) と後 (直しの形) と、反例を当てた役を持つ。

## Why

1.7 の採否の議題の候補は、Codex の原形ではなく、これらの直しの形を採る。1.7 の作業場がまだ無いので、形が repo に無いと、外の読み手 (Hermes の PR 10124 など) が「候補はこの割れを閉じた形を持つ」という返事を照らせない (2026-12-21・採掘の指摘)。

## How

本文 (27cebe) が反例の文から組み、出した読み手が逐語で照らした。測りは main の `measure_trial_book.py` で単独と合算で取った (504・(u)・錨・468u・468d が 0)。左の列の節の番号は、1.7 の試作の冊 `LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md` で取り置いた番号。

## Constraints

採否は決めていない。提出する本文の一部ではない。凍結した版・1.6 草案・GATE-PIN の対象には触れない。節の見出し (「## N.」) を持たない —— 同じ番号の節を 1.7 の冊が持つので、Check 471 の節の参照の解決で 2 か所に当たらないように表にした。

## Change impact

この file を変えても本文は動かない。1.7 の冊を作るとき、この表の行を節へ移し、この file はその冊を指す 1 行に替えるか消す。

## Audience-specific notes

- 審査者: 名の 1.7 は作業場の名ではない。未採用の直しの形である。
- 実装者: 採るときは試作の冊の手順 (Before / After・反例・測り・合議) を通す。--select の訳は本文の道具 (acd-compact/27-scratch-to-book-17.py) が出す。
