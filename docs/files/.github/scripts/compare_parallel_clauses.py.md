---
file: .github/scripts/compare_parallel_clauses.py
audience: ai, human, auditors
last-updated: 2026-12-12
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt (照らす草案) / .github/scripts/measure_trial.py (試作の報告に組み込む)
---

# .github/scripts/compare_parallel_clauses.py

## What

草案の条の組ごとに、同じ語の並び（列）を持つ区域を見つけ、その中の語の違い（時制だけの違いは除く）、区域の直後の 1 語だけの替わり（*describes* / *reaches*）、区域の直後に片方だけが続ける限りの句（*to the extent* / *so far as* / *only* / *except* / *other than* / *unless* ほか）を出す。`--compare BEFORE AFTER` は試作が新しく持ち込んだ違いだけを出し、measure_trial の報告の 1 行になる。

## Why

2026-12-12（統合の依頼・6 回目の法域の読み）: 7.5 に在る T325 の *to the extent that Section 5.6 states …* が、同じ列を持つ 7.2(b) に無い（内部 L4）。議題 112 で LH-113 を *describes* → *reaches* に替えるとき、同じ定めを指す句を両方で揃えないと同じ文書に 2 つの語が並ぶ（LH-25 の型）。どちらも「同じ列を持つ 2 つの条の片落ち」。

## How

`python3 .github/scripts/compare_parallel_clauses.py [DRAFT]`／`--compare BEFORE AFTER`／`--self-test`（doctest 4）。

## Constraints

意図した違い（1.6 と 1.7 の *one* / *a Patent Claim*、2.5 と 10.4 の約束の言い方）も出るので、Check にはしない —— 全体の出力は読む人が判定し、measure_trial は試作が持ち込んだものだけを出す。例外の列の漏れ（6.1 の *except as Sections …* に入るべき条）は、どの条がその列に入るべきかが意味の判断なので、この道具の外。

## Change impact

区域の閾値（10 語の塊・3 語の延長・30 語の間）を変えるときは doctest を足す。

## Audience-specific notes

- **本文**: 試作の測りの「試作が持ち込んだ、同じ列を持つ条の組の片落ち」が 0 でなければ、揃えるか、意図した違いと節に書く。
