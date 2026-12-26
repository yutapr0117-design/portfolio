---
file: docs/architecture/acd-1.7-trials/packs-1226/LINK17B-2.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-26
canonical-ref: docs/architecture/acd-1.7-trials/packs-1226/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1226/LINK17B-2.md

## What

LINK17B の手書きの冊（2/2） —— 文書の直し 25・基準と既存の比べ 23・条文の案 6（作成: OpenAI Codex・並べ直しはドシエ）。

## Why

自動の組ではない、読む値打ちの在る分だから。

## How (usage)

docs/architecture/acd-1.7-trials/packs-1226/README.md から入る。圧縮した file は `extract_packs.py` で読む。

## Constraints

元の字を直さない。読みと採否は READINGS の 3 冊に書く。

## Change impact

元の文書か `packs.json` を変えると、`extract_packs.py --self-test` が落ちる。

## Audience-specific notes

### For AI agents

作成した AI（OpenAI Codex）と、取り込んだ人（ドシエ 5c09fc）は別。1.7 の本文の採否は、この資料では決めない。

### For human engineers

提出する文ではない。
