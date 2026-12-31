---
file: docs/architecture/acd-1.8-trials/CANDIDATE-5.6-MATERIAL-PROVENANCE.md
audience: ACD 本文・開示・検証担当
last-updated: 2026-12-31
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-5.6-MATERIAL-PROVENANCE.md
---

# 資料集から抽出した原作の再利用に資料集全体の再配布まで含むかを区切る

## What

ACD 1.8 §5.6 の候補（OSD 2・8）。OpenAI Codex (ChatGPT) · AI-generated。

## Why

混在するデータ集からコードの関数一つを抽出する場合、原作全体を取り出すときだけの約束と読まれれば分離部分の効用が落ちる。

## How

正本の第1節を単独で試す。利用者が原作由来の関数だけを取り出す場合と、資料集の独自索引も持ち出す場合を比較。前者だけを §1.2 の分離部分として説明する。

## Constraints

部分利用を強めるが、from that material が既に取り出したコピーの再利用に及ばない読みを生むと逆効果。後続利用を別に試す。

## Change impact

語数差 +8、当該条の最長文 39 → 39 語。468u・468d の目印の新規欠落なし。接続詞の混在候補の追加は 0 件。

## Audience-specific notes

一度抽出した関数だけを再利用する場面にも届き、資料集独自の選択・配列の自由利用まで約束しないか。 開示担当は採否が決まるまで現行版の説明に転記しない。
