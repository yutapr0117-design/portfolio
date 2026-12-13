---
file: .github/scripts/long_sentence_map.py
audience: ai, human, auditors
last-updated: 2026-12-14
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt (照らす草案) / LICENSES/ACD-1.6-LEGAL-HOLES*.md (閉じた根拠の引用)
---

# .github/scripts/long_sentence_map.py

## What

草案の 45 語を超える文を、条・語数・文の頭で並べた表にする。閉じた隙（台帳の「閉じた（効果が 1 つに決まる…）」の行）の根拠の引用を含む文には、その LH の番号の印を付ける。`--all` は、根拠を含む 45 語以下の文も出す。文の切り方は `measure_clause_clarity.sentences`（入口の文の長さと同じ数え）。

## Why

2026-12-13 のオーナーの依頼「同じ内容を指すなら、短い文字数の方がライセンスを選ぶ人は理解しやすいです。ライセンスを審査する人や、承認後に私たちのライセンスを使う人の事を考えてください。」と議題 116（効果が同じなら短い方）。本文が詰める候補を選ぶ地図にする。印は詰めるのを止める印ではなく、詰めた後に台帳の行の根拠を新しい語へ当て直す仕事が付く印（Claude Duet の #8858 では 5 行が根拠を失い Check 504 が名指した）。

## How

`python3 .github/scripts/long_sentence_map.py [DRAFT]`／`--all`／`--self-test`（doctest 5・Check 489 の表）。

## Constraints

根拠の断片は、全体が文に在るか、6 語を超える断片は頭の 6 語が在れば印を付ける（文を跨ぐ根拠）。頭の 3 語では、ありふれた並びで余計な印が付いた。

## Change impact

台帳の根拠の書き方（**根拠**: の後の *"…"*）を変えたら `basis_frags` を直す（`_lib_legal_holes.closed_basis_missing` と同じ取り方）。

## Audience-specific notes

- **本文**: 詰める候補は印の無い文から選ぶと、台帳の当て直しが要らない。印の付く文を詰めるときは、同じ PR でドシエに行の番号を渡す。
