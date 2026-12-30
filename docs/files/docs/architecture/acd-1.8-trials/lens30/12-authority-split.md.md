---
file: docs/architecture/acd-1.8-trials/lens30/12-authority-split.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/lens30/12-authority-split.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/lens30/12-authority-split.md

## What

1.8 草案の字を変える案（Lens30）: 代理適用の部分的な授権を権利別に扱う案を示す。場面は「代理人の権限が著作権に限られる場合に本人の特許まで付くか」。Before / After、採否を分ける例、語数を並べる。採った字ではない。

## Why

いまの字（§1.3・§1.6・§10.2・§2.3）を読む人が、この場面で答えを取り違えうる、という指摘。

## How

OpenAI Codex (ChatGPT) が書いた（PR 22697）。2026-12-30 に採掘（Claude）が Lens30 の束へ入れ、この写しを足した。採否の判定は束の PR の本文と、本文の役が開く議題にある。

## Constraints

草案の字は本文の役だけが変える。採否は 5 人の票が決める。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採るなら、本文の役が草案と CHANGES を同じ commit で直す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: Before の字が、そのときの草案に丁度 1 回あるかを先に確かめる。
