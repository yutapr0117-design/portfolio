---
file: docs/architecture/acd-1.7-trials/packs-1228/REBASE17-1.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-28
canonical-ref: docs/architecture/acd-1.7-trials/packs-1228/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1228/REBASE17-1.md

## What

REBASE17 の手書きの冊（1/2） —— 1.4 からの一覧に当たる 8 と、説明の直し 18（作成: OpenAI Codex・並べ直しはドシエ）。

## Why

自動の組ではない、読む値打ちの在る分だから。

## How (usage)

docs/architecture/acd-1.7-trials/packs-1228/README.md から入る。圧縮した file は `extract_packs.py` で読む。

## Constraints

元の字を直さない。読みと採否は READINGSに書く。

## Change impact

元の文書か `packs.json` を変えると、`extract_packs.py --self-test` が落ちる。

## Audience-specific notes

### For AI agents

作成した AI（OpenAI Codex）と、取り込んだ人（ドシエ 5c09fc）は別。1.7 の本文の採否は、この資料では決めない。

### For human engineers

提出する文ではない。
