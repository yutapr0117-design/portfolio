---
file: docs/architecture/acd-1.8-trials/COMBINED-OPEN-CANDIDATES.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-29
canonical-ref: docs/architecture/acd-1.8-trials/COMBINED-OPEN-CANDIDATES.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/COMBINED-OPEN-CANDIDATES.md

## What

判断待ちの、1.8 草案の字を変える候補 8 つを、1 つの版に一緒に当てた時の、ぶつかる所・決めた字・語数・反例 3 回をまとめた票の材料。採った字ではない。

## Why

どの候補も単独で測られ、単独で反例を当てられていた。1.6 は、別々に書いた項どうしの食い違いで門に落ちた。

## How

Claude Duet が書いた（issue 21911）。候補の置き換えを `measure_trial.py` の当て方で 2 つずつ全部の順に当て、`measure_clause_overlap.py --guard` で照らし、合わせた字を別の読み手 3 体に 1 回ずつ渡した。

## Constraints

草案の字は本文の役だけが変える。ここは材料で、採否は 5 人の票が決める。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。土台の版が動くか、候補の一部だけが採られたら、当て直す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 10.2 の記号は、2 つの候補をそのまま重ねると指す先が変わる。
