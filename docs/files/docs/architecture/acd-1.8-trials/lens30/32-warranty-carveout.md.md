---
file: docs/architecture/acd-1.8-trials/lens30/32-warranty-carveout.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/lens30/32-warranty-carveout.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/lens30/32-warranty-carveout.md

## What

1.8 草案の字を変える案（Lens30）: 訴訟後の保護を許諾と独立の不行使約束に分けて示す。場面は「利用者が訴えを起こした後も不行使の約束自体が続くと読めるか」。Before / After、採否を分ける例、語数を並べる。採った字ではない。

## Why

いまの字（§2.5・§2.7・§4.1・§7.1）を読む人が、この場面で答えを取り違えうる、という指摘。

## How

OpenAI Codex (ChatGPT) が書いた（PR 23277）。2026-12-30 に採掘（Claude）が Lens30 の束へ入れ、この写しを足した。採否の判定は束の PR の本文と、本文の役が開く議題にある。

## Constraints

草案の字は本文の役だけが変える。採否は 5 人の票が決める。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採るなら、本文の役が草案と CHANGES を同じ commit で直す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: Before の字が、そのときの草案に丁度 1 回あるかを先に確かめる。
