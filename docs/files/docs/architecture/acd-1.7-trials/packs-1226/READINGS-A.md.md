---
file: docs/architecture/acd-1.7-trials/packs-1226/READINGS-A.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-26
canonical-ref: docs/architecture/acd-1.7-trials/packs-1226/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1226/READINGS-A.md

## What

1 回目の 8 つの zip（RX17・LINK17・LIM17・LINK17B・BOUND17・SWITCH17・LENS17・CL17B）を 5 人で分けて読んだ記録。

## Why

受けた資料の当たった指摘と、採らなかった物を分けて残すため。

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
