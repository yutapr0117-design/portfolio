---
file: docs/architecture/acd-1.8-trials/COMPARE-SUBLICENSABLE.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-29
canonical-ref: docs/architecture/acd-1.8-trials/COMPARE-SUBLICENSABLE.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/COMPARE-SUBLICENSABLE.md

## What

1.8 草案 2.4 の *sublicensable, and transferable* を、残す・外す・片方だけ外すの 5 つの形で比べる票の材料。決める側の文、語数、反例 3 回、残すことの費用、審査者に渡せる英語の素材、逆側を並べる。採った字ではない。

## Why

全員に直接許諾しながら再許諾も許す理由を、決める側に近い人が別のライセンスで問うてきた（Rosen 氏 2014・Chestek 氏 2025）。逐条リファレンスは「1.8 で両側を比べる」と持ち越していた。

## How

Claude Duet が書いた。試作は `measure_trial.py --edits` で 1.8 草案に当てて測り、別の読み手 3 体に前後の字を渡して効果の差を挙げさせた。

## Constraints

草案の字は本文の役だけが変える。採否は 5 人の票が決める。法律家は見ていない。各国の法に触れる所は確かめていない。

## Change impact

この file を変えても草案も開示も動かない。採ったら `CHANGES-FROM-1.7.md` に行を足す。2.4・1.7・6.1 のどれかの字が動いたら、結論を読み直す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 2.4 の 2 語を消す案を出す前に、1.7 と 6.1 がその語をどう使うかを読む。
