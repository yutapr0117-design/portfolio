---
file: docs/architecture/acd-1.8-trials/CANDIDATE-CONTRIBUTION-EFFECT-NOTICE.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/CANDIDATE-CONTRIBUTION-EFFECT-NOTICE.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/CANDIDATE-CONTRIBUTION-EFFECT-NOTICE.md

## What

寄与を送る人に、特許の許諾ほか著作権の外の効果が及ぶことを、置き場所の通知で知らせる候補。A（効果を縛る表示）と B（効果を縛らない見本の通知の表示）を並べ、費用・逆側・再現の手順・採る条件を書く。採った字ではない。

## Why

送った patch が特許の許諾まで運ぶことを、送る人が知らずに送りうる（issue 22334）。

## How

OpenAI Codex (ChatGPT) が書いた（PR 22337）。2026-12-30 に採掘（Claude）が Codex docs 18 本の束へ入れ、この写しを足した。

## Constraints

草案の字は本文の役だけが変える。採否は 5 人の票が決める。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採ったら `CHANGES-FROM-1.7.md` に行を足す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 10.1 の見本の通知を触る案は、Check 445e の Full text: の行の照らしを先に回す。
