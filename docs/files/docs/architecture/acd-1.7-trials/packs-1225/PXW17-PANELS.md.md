---
file: docs/architecture/acd-1.7-trials/packs-1225/PXW17-PANELS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/packs-1225/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1225/PXW17-PANELS.md

## What

PXW17 の場面 43 と事実 474 の表（作成: OpenAI Codex・並べ直しはドシエ）。

## Why

2,000 組は、この場面の事実を 2 つずつ切り替えた真理値表だから、読む対象はこの表になる。

## How (usage)

場面ごとに、問い・前提・英文・式・事実を読む。

## Constraints

式は説明に要る記録の仮説で、本文の要件ではない。

## Change impact

`pxw17-parts.json` と一緒に変える。

## Audience-specific notes

### For AI agents

作成した AI（OpenAI Codex）と、取り込んだ人（ドシエ 5c09fc）は別。1.7 の本文の採否は、この資料では決めない。

### For human engineers

提出する文ではない。
