---
file: .github/scripts/_lib_draft_books.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/checks_license_quotation.py (Check 470 の作業版の読みの冊の枝) / .github/scripts/_lib_draft_counts.py (stale_draft_quotes が作業版の冊を読む)
---

# .github/scripts/_lib_draft_books.py

## What

作業版の読みの冊（ACD-1.N-UNIQUE-READING.md・ACD-1.N-CLAUSE-REFERENCE-DRAFT.md）が無いとき、草案の区切り線より下が直前の凍結版と版の名を除いて同文なら理由つきで通し、同文でないのに冊が無ければ Check 470 を RED にする。

## Why

`stale_draft_quotes`（この file・2026-12-22 に `_lib_draft_counts.py` から移した）は「.txt の無い版」の 2 冊を作業版の冊として読む。1.5 の確定（2026-12-04）で両方が凍結版の冊になり、1.6 の冊は 0 冊 —— 草案の引用の照らしが空で通っていた（安全網の規律 (3)「無いと黙る gate は RED にする」・ドシエの指摘）。本文の案で、冊は空で作らず（写すと 2 冊が drift する）、最初の試作を草案に入れる PR で作る。

## How (usage)

consistency の Check 470 の枝で回る（`draft_books_state(LICENSES)`・自己検査 4 対照）。

## Constraints

- 比べるのは区切り線より下で、版の名は ACD-N.M・Version N.M・Dedication N.M の 3 つの形だけを揃える。
- 冊が在るかだけを見て、冊の行が草案の変わった条を全部覆うかは見ない。
- 直前の凍結版は確定の順で 1 つ前（CHANGES の FROM ではない）—— 1.6 の CHANGES が 1.4 からの差になっても、草案の出発点は 1.5。

- 動かした条ごとの読みの行（`uncovered_changed_clauses`・議題 73 のドシエの条件・ADVISORY）: 草案が直前の凍結版から動かした条ごとに、作業版の UNIQUE-READING に「- §N」の行が 1 つ以上在るかを数える。冊が在るだけの BLOCKING は 11-19 の 468ac の型なので足した。草案から消えた条は数えない。本体は BLOCKING の自己検査（6 対照）で守る。

## Change impact

冊の名の形を変えたら `BOOKS` と `stale_draft_quotes` の glob を両方直す（どちらもこの file に在る）。

## Audience-specific notes

- 本文: 最初の試作を 1.6 草案に入れる PR で、2 冊を作る（変わった条の行だけを書き、他は凍結版の冊を指す）。作らないとこの枝が RED になる。

- **2026-12-22**: `stale_draft_quotes`（Check 470 の問いの引用の枝の本体・list_open_items も使う）を `_lib_draft_counts.py`（予算 850/850）から無改変で移した。使い先の import を直した。前後で出力が同じことを、実際の木（0 件）と、1.0 の文の引用を 1 つ入れた一時の木（1 件）の両方で確かめた。
