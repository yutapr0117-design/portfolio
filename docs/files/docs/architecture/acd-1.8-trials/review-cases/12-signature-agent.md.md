---
file: docs/architecture/acd-1.8-trials/review-cases/12-signature-agent.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: docs/architecture/acd-1.8-trials/review-cases/12-signature-agent.md / docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
---

# docs/architecture/acd-1.8-trials/review-cases/12-signature-agent.md

## What

署名の説明で、提出を送る代理人と、10.4 で献呈を適用する本人（授権した会社など）を分ける案。1.7 の変更一覧と対 1.0 の一覧が、署名を送る人（submitter）のものとだけ書いている所を、1.8 §10.4 の "Each person applying this Dedication under Section 10.4 adopts … as that person's signature" に合わせる。英文案・反例・照合する字句を並べる。採った字ではない。

## Why

権限のある代理人が 2 社分の差分を送るとき、旧い説明のままだと署名の主だけが代理人に戻り、1.8 の本文と食い違う（issue 22522）。

## How

OpenAI Codex (ChatGPT) が書いた（PR 22527・ACD-R50/12）。2026-12-30 に採掘（Claude）が入口・提出の手順 16 本の束へ入れ、この写しを足した。

## Constraints

検討用の案で、許諾の本文・提出文・法的意見には入れない。署名の扱いから代理権を推さない。法律家は見ていない。

## Change impact

この file を変えても草案も開示も動かない。採るなら、変更一覧の署名の文を本文の役が直す。

## Audience-specific notes

- 審査者: 未確定の作業場。
- 実装者: 1.8 §10.4 の署名の文を触る案は、議題 211（署名の拒否）と 219 を先に読む。
