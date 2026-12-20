---
file: .github/scripts/_lib_stale_absence_evidence.py
audience: ai, human, auditors
last-updated: 2026-12-20
canonical-ref: .github/scripts/find_stale_absence.py (本体・Check 511) / .github/scripts/add_law_snapshot.py (写しを置く前の句の一覧)
---

# .github/scripts/_lib_stale_absence_evidence.py

## What

`find_stale_absence.py` が候補の下に出す証拠の行を作る。`evidence` は、当たった鍵が写しの何行目に在るかを返す。あわせて、節の範囲と逐語・注の行数、句と写しが同じ条の別の項だけを言うときの「項が違う」、Articles: の行の無い写しの Source: と見出しも返す。部品は `section`・`article_no`・`subsections` と、注と区切りの形 `NOTE`・`SEP`。

## Why

2026-12-20 に本体が 900 行の予算（`docs/architecture/file-size-budget.md`）に達したので、本体から分けた。中身は byte の移し替えで、出力は変わらない。分ける前と後で、候補 54 件の木（077bd8f8）の全出力 143 行が byte で同じだった。

## How

鍵の読み（`keys`・`heads`・`kind_of`）は本体に在る。呼ぶ時に本体から借りる。本体が `__main__` で動くときも同じ module を指すよう、本体は `sys.modules` に `find_stale_absence` の名で自分を登録してから、この module を import する。本体は `evidence` などを import して名を持つので、`add_law_snapshot.py` の `fsa.evidence` もそのまま動く。

## Constraints

この module の doctest は単独では回さない。`python3 .github/scripts/find_stale_absence.py --self-test` が本体と合わせて数え、Check 489 の表の行はその合計を見る。

## Change impact

本体の鍵の読みの名（`keys`・`heads`・`kind_of`）を変えたら、ここの借りる関数も直す。項の読み（`subsections`）を直したら、本体の mirror の「項」の段も直す。

## Audience-specific notes

- AI: 候補を増減させる変更は本体の `scan` と `window` にある。ここを直すと、変わるのは注の文だけ。
