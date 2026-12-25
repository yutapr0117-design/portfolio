---
file: docs/architecture/acd-1.7-trials/packs-1225/README.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/packs-1225/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1225/README.md

## What

OpenAI Codex の 3 つの zip（I2K・PXW17・FV17・計 6,000 組）を、部品と作り直しの道具で受けた置き場の説明。

## Why

1 組 1 file で入れると約 12,000 file になるが、読む物は部品から増えない（議題 178）。

## How (usage)

最初に読む。部品の冊、作り直しの道具、照らした結果、5 人の読みへの入口。

## Constraints

作成した AI の名と、zip の sha256 の頭を消さない。

## Change impact

部品か道具を変えたら、組の数と照らしの節を合わせる。

## Audience-specific notes

### For AI agents

作成した AI（OpenAI Codex）と、取り込んだ人（ドシエ 5c09fc）は別。1.7 の本文の採否は、この資料では決めない。

### For human engineers

提出する文ではない。
