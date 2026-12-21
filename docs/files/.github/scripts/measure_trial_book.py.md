---
file: .github/scripts/measure_trial_book.py
audience: ai, human, auditors
last-updated: 2026-12-17
canonical-ref: .github/scripts/measure_trial.py (置き換えの当て方と 504) / .github/scripts/scan_draft_ambiguity.py ((u)・Check 468an) / .github/scripts/_lib_legal_holes.py (台帳の冊)
---

# .github/scripts/measure_trial_book.py

## What

試作の冊の各節の「前 *"…"* → 後 *"…"*」を、節ごとに単独でいまの草案へ当て、閉じた根拠の外れ（504）と、試作が持ち込んだ 1 つの句の中の *X and Y or Z*（scan_draft_ambiguity の (u)）と、錨を失う consistency の mutation（採用の PR で Check 362 が赤になる）と、消える効果の目印（Check 468u の目印と 468d の gap の中身・採用の PR で 468u / 468d が赤になる）と、語数の差（size()・草案の冒頭の This draft: と同じ数え方）を節ごとに 1 行で出す。最後に、範囲の全部の節をまとめて当てた語数と、節ごとの差の和と、まとめると当たらない組（組どうしの重なり）を 1 行で出す。節の題の「—— N.M を…」の条に限って当てる。当たらない節は理由を書いて測らない。

## Why

2026-12-17、外の AI の PR（Codex の #8969・32 条）を本文が 6 冊目の 37 節に割って載せ、各節に「504」「型 (u)」の欄が立った。measure_trial は置き換えの組をまとめて当てるので、どの節が外れや割れを持ち込むかが分からない。使い捨てで測った手順を、同じ欄が次に立ったときに回せる形にした。最初の回で、#9008 が LH-55 に置いた 2.7 の根拠の引用を §236（T402）の詰めが崩すことを捕まえた（使い捨ては #9008 の前の台帳で測っていて 0 と出していた —— 台帳はいまの main で読む）。

錨の列は 2026-12-17 に足した: 議題 123 の §261 T427（4.3 の *does not permit a person*）が 468ab の mutation（archive7）の錨を消すことを、測りの外の grep で見つけた。同じ回で §251 T417 が 468an の mutation の錨を消すことも出た。

468u と 468d の列は 2026-12-21 に足した: Codex の二の組 8 本（acd-1.7-trials の 018・020・029・040・042・064・071・085）は錨の列が 0 だったが、草案に当てると 8 本とも 468u の目印（1.8・2.5・6.3・7.3・10.2）か 468d の gap の中身（§1・§3）を消していた（ドシエが見つけ、本文が確かめた）。錨は mutation が置かれた句しか見ないので、目印の一覧（`_lib_draft_markers.EFFECT_MARKERS_468U`・`gap_losses`）を直接当てる。条の切り方と空白の均しは Check 468u と同じで、前から無い目印は数えない。対照: 同じ 8 本で本文の照らしと同じ条が出て、001・003 は 0。

語数の列とまとめの行は 2026-12-18 に足した: 議題 129 の条件 (e) で Codex の一括 #9134（7 冊目 §278〜§288・20 置換）の申告「節ごと −7 … −7・全部で −93（5,390 → 5,297）」を照らすのに、節ごとの差と合計を scratchpad の使い捨てで数えた（全部一致）。申告の語数を照らす欄は外の AI の PR のたびに立つので出力に入れた。和とまとめた数を並べるのは、2 つの節が同じ句を書き換えると、和は合っても、まとめて当てると後の組が当たらなくなるため。

## How

`python3 .github/scripts/measure_trial_book.py <冊> [--from N] [--to M] [--version 1.6] [--draft <草案>]`／`<冊> --select 262-264,267,…`（離れた節の一組を元の草案へ同時に当て、置換が重なれば節の番号を出して終了 1・--from/--to と併用不可で終了 2・2026-12-18 Codex #9168）／`--self-test`（doctest 22・Check 489 の表）。当たらない節が在れば終了 1。

## Constraints

節を 1 つずつ当てるので、2 つの節を同時に採ったときにだけ出る割れや外れ（対で採る組）は出ない —— 対は本文が欄に書き、組を measure_trial にまとめて当てる。

## Change impact

冊の差の書式（`前 *"…"* → 後 *"…"*`・題の `—— N.M`）を変えたら `PAIR` と `CLAUSE` を合わせる。

## Audience-specific notes

- **機械層**: 冊の欄を埋める前に、いまの main の台帳で回す。
