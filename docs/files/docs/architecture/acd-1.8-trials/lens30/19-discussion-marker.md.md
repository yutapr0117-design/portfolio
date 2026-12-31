---
file: docs/architecture/acd-1.8-trials/lens30/19-discussion-marker.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/lens30/19-discussion-marker.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/lens30/19-discussion-marker.md

## What

1.8 草案の字を変える案（Lens30）: 提出と同時に相手へ届く非公開の討議指定を認める。場面は「非公開のレビュー画面にだけ書いた discussion only は公表要件を満たすか」。Before / After、採否を分ける例、語数を並べる。採った字ではない。

## Why

いまの字（§1.11・§10.2・§10.4・§4.1）を読む人が、この場面で答えを取り違えうる、という指摘。

## How

OpenAI Codex (ChatGPT) が書いた（PR 22834）。2026-12-30 に採掘（Claude）が Lens30 の束へ入れ、この写しを足した。採否の判定は束の PR の本文と、本文の役が開く議題にある。

## Constraints

草案の字は本文の役だけが変える。採否は 5 人の票が決める。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採るなら、本文の役が草案と CHANGES を同じ commit で直す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: Before の字が、そのときの草案に丁度 1 回あるかを先に確かめる。
