---
file: docs/architecture/acd-1.7-trials/packs-1225-2/extract_packs.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/packs-1225-2/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1225-2/extract_packs.py

## What

23,338 組（70,014 file）を、圧縮した元の文書から取り出す道具（ドシエ 5c09fc・元の文書の作成は OpenAI Codex）。

## Why

1 組 1 file で入れない代わりに、どの組も元の字のまま出せるようにする（議題 178）。

## How (usage)

docs/architecture/acd-1.7-trials/packs-1225-2/README.md から入る。圧縮した file は `extract_packs.py` で読む。

## Constraints

元の字を直さない。直しは冊の末の注と READINGS.md に書く。

## Change impact

元の文書か `packs.json` を変えると、`extract_packs.py --self-test` が落ちる。

## Audience-specific notes

### For AI agents

作成した AI（OpenAI Codex）と、取り込んだ人（ドシエ 5c09fc）は別。1.7 の本文の採否は、この資料では決めない。

### For human engineers

提出する文ではない。
