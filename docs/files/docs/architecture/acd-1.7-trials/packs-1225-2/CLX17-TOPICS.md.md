---
file: docs/architecture/acd-1.7-trials/packs-1225-2/CLX17-TOPICS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/packs-1225-2/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1225-2/CLX17-TOPICS.md

## What

CLX17 の論点 25 の表（作成: OpenAI Codex・並べ直しはドシエ）。

## Why

2,000 組は、この論点の事実を 1 つだけ替えた比較だから。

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
