---
file: LICENSES/REASONS-1.0-TO-1.4.md
audience: reviewers, legal, ai, human
last-updated: 2026-12-27
canonical-ref: LICENSES/REDLINE-1.0-TO-1.4.txt / LICENSES/ACD-1.4-CHANGELIST.md / LICENSES/ACD-1.0.errata.md / LICENSES/ACD-1.0.errata-2.md / LICENSES/ACD-1.0.txt / LICENSES/ACD-1.4.txt
---

# LICENSES/REASONS-1.0-TO-1.4.md

## What

`license-discuss` に出した ACD-1.0 から、提出対象の ACD-1.4 までの**変更と理由の英文の 1 枚**（参照の冊・送る文ではない）。§1 は条ごとの語の差（`REDLINE-1.0-TO-1.4.txt` から逐語の断片）と、その差を作った変更の一覧の項の番号。§2 は 1.1〜1.4 の変更の一覧の全項（各項 1 度・その版の番号）と理由。§3 は 2 つに分かれる —— 3a は、ACD-1.4 が ACD-1.0 より語のうえで実際に少なくしか与えない所の表（2026-12-27・凍結した 2 本の本文を直に比べた）、3b は、1.3 → 1.4 の差だけを読む人が「狭めた・条件を足した」と読みうる箇所と注（`SUBMISSION-MATERIALS.md` §0d の表の訳）。

## Why

- 今の委員長 McCoy Smith 氏が 2026-05-14 に、新しい版の提出へ「前に承認された版との違いと、なぜ変えたか」を求め、ブロックを入れ替えるだけの diff では足りないと書いた（`review-readings-8.md` §1.518）。英語で読める理由は、2026-11-16 に草案の冒頭から理由の句を外してから、日本語の CHANGELIST にしか無かった（`SUBMISSION-MATERIALS.md` §0d の 30 の指摘）。
- 合議の議題 62（2026-12-03・甲 3 / 乙 2 / 丙 0）で、投稿の日を待たずに今作ることに決めた。出す版が門の読みで 1.5 に替わっても、1.0 → 1.4 の段はそのまま最初の段として残り、1.4 → 1.5 の段を同じ形で足す。

## How

- 組み立ては源からの機械の写し: 項は 1.1 草案の冒頭（`809e66b6d^`）と 1.2〜1.4 の CHANGELIST の付録（逐語）、1.4 の理由は `bd5d71e3^` の草案の冒頭（理由つきの 48 項）、errata の項は errata の表の見出し、差は REDLINE。採掘の下ごしらえ（`acd-compact/agenda62-*-7ffc.*`）と項の数（148）・REDLINE の 65 行が一致することを確かめた。
- 理由が日本語の CHANGELIST にしか無い 1.4 の 48 項は、文脈の無い読み手に訳させ、ドシエが原文に当てて照らした。訳の行には *translated from the Japanese reasons in `ACD-1.4-CHANGELIST.md`* と書き、逆側も同じ行から訳した。内部の段取り（試作の T 番号・役の名・PR 番号）は落とした。
- 機械層の Check 498 (j2)（ADVISORY）が、§2 の項の集合が 1.1〜1.4 の付録の和と 1 対 1 であること、名乗る件数、引く E 番号が errata に在ることを照らす。

## Constraints

- **新しい主張を足さない**（写すだけ）。例外は §3 の 3a で、そこだけは 2 本の本文を比べた我々の読みだと本文に書いてある。理由を直すときは CHANGELIST・errata の側を直してから写し直す。
- 1.5 草案に触れない（議題 2′・5）。出す版が 1.5 に替わったら、1.4 → 1.5 の段を `CHANGES-ACD-1.5.txt`（差・逐語）と `ACD-1.5-CHANGELIST.md`（理由・訳）から同じ形で足す。
- REVIEWERS の In one screen に足さない（472g）。入口からは REVIEWERS と README の 1 歩だけ。
- 送る文ではない（B14）。一人称・呼びかけを持たない。

## Change impact

- 凍結した本文と CHANGELIST の付録は動かないので、項と差は動かない。動きうるのは errata の見出しと訳の行で、errata の見出しを直したら写し直す。
- REDLINE を作り直したら（`make_redline.py`）§1 の断片を写し直す。

## Audience-specific notes

- **審査者**: 条から引くなら §1、変更から引くなら §2。語の差は効果の差ではなく、本文が勝つ。
- **本文役**: 訳の行の言い換えは `paraphrase_sheet.py` で 1.4 の本文と照らす（議題 62 の条件）。
- **AI / 次のセッション**: 組み立ての道具は `acd-compact/tools-657c/a62/`（assemble.py ほか）。手で直さず、源を直して組み立て直す。
