---
file: docs/architecture/acd-1.8-trials/CANDIDATE-LETTERED-PARAGRAPHS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-29
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-LETTERED-PARAGRAPHS.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/CANDIDATE-LETTERED-PARAGRAPHS.md

## What

1.8 草案の 10.2・10.4 を記号つきの段落に割り、8.2 の末の文を 8.3 にし（甲）、2.3 の番号の無い末段を (a) へ入れる（乙）候補。版ごとの段落の長さの表、反例、受け手が失う物、逆側を並べる。採った字ではない。

## Why

何が献呈に入るかを決める条が 384 語の 1 段落で、審査者が文を番号で指せない。決める側の人が 2026 年に 3 つの別の提出へ同じ指摘を書いた。

## How

Claude Duet が書いた（issue 21905）。記号を外すと 10.2 と 10.4 が土台の字と一致することを機械で確かめ、別の読み手 3 体に前後の草案だけを渡した。

## Constraints

草案の字は本文の役だけが変える。ここは候補で、採否は 5 人の票が決める。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採ったら `CHANGES-FROM-1.7.md` に行を足し、乙は「受け手に狭い」と書く。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 2.3 の末段を新しい条へ移す形は退けた。2.5(b) と 5.4(a) が 2.3 だけを名指すため。
