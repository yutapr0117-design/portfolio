---
file: docs/architecture/acd-1.7-trials/packs-1225/rebuild_packs.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/packs-1225/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1225/rebuild_packs.py

## What

I2K・PXW17・FV17 の 6,000 組（18,000 file）を部品から作り直す道具（ドシエ 5c09fc・元の文書の作成は OpenAI Codex）。

## Why

1 組 1 file で入れない代わりに、どの組も元の字のまま出せるようにする（議題 178）。

## How (usage)

`python3 -I … rebuild_packs.py <番号>`・`--out <空の dir>`・`--self-test`。

## Constraints

標準ライブラリだけ・ネットワークなし・既に在る file は上書きしない。

## Change impact

文書の型を変えると指紋が合わなくなる。`--self-test` で確かめる。

## Audience-specific notes

### For AI agents

作成した AI（OpenAI Codex）と、取り込んだ人（ドシエ 5c09fc）は別。1.7 の本文の採否は、この資料では決めない。

### For human engineers

提出する文ではない。
