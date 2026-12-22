---
file: .github/scripts/_lib_clause_sentences.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/measure_clause_overlap.py (--compare)
---

# .github/scripts/_lib_clause_sentences.py

## What

ACD の草案と試作の差分を、文の単位で読む分析 16 個（関数 6・正規表現の定数 10）。`changed_sentences`（変わった文の対・文の区切り `_SENT`）、`pronoun_shift`（代名詞の先が変わりうる文・`_PRONOUN`）、`dangling`（先行詞を失った指示語・`_ANAPHORA`・`_SECREF`）、`coordination_gaps`（冠詞つきの並列の片側だけが変わった対・`_PAIR`・`_STOP`）、`universal_scope` と `universal_mark`（全条を指す語の範囲・`_UNIVERSAL`・`_SECTIONS`・`_EXCEPT`・`_ALL_PROVISIONS`）。

## Why

2026-12-23 に `measure_clause_overlap.py`（935 / 950 行・12 月に 17 commit）から無改変で移した。BLOCKING（1,000・Check 365）まで 65 行だった。16 個は `re` だけに依り、その外では `measure_clause_overlap` の `compare`・`sentences`・`it_subject` と、`_lib_sentence_occurrences` からしか使われない。各文の直前の注の行も一緒に移した（なぜその形を数えるか・誤検知の記録は、文の隣に残す）。

## How

`measure_clause_overlap.py` が同じ名前で import し直すので、`python3 .github/scripts/measure_clause_overlap.py --compare <前> <後>` の使い方と、`from measure_clause_overlap import _SENT, changed_sentences, pronoun_shift` の利用側はそのまま動く。

## Constraints

- 移した日に、16 個の source が移す前と同じこと、残りの 39 個の文も同じこと、`measure_clause_overlap.py` の 8 通りの出力（自己検査 5・`--compare` の同じ版どうし・1.5 → 1.6 草案 1,237 行・1.4 → 1.5 3,136 行）が main と byte で同じことを確かめた。
- 16 個に doctest は無く、mutation の的にもなっていない（移した日）。ここで数え方を変えたら、`--compare` を版の間の差分に当てて誤検知と取りこぼしを数え、直前の注に書く（既存の注と同じ形）。

## Change impact

数え方を変えると、本文が試作を測るときの「人が読んで確かめるべき箇所の一覧」（代名詞・並列・指示語・全条の語）が変わる。`measure_trial.py` と `scan_draft_ambiguity` の読みにも及ぶ。

## Audience-specific notes

- **ai**: 新しい文の単位の分析はここへ足し、`measure_clause_overlap.py` の import の一覧にも名を足す（`compare` から呼ぶ）。
- **監査人**: 出すのは確かめる箇所の一覧で、法的効果の判定ではない（`measure_clause_overlap.py` の mirror の「測っていないもの」と同じ）。
