---
file: docs/architecture/acd-1.7-trials/packs-1225/fv17-parts.json
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/packs-1225/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1225/fv17-parts.json

## What

FV17 の 2,000 組を作り直す部品（作成: OpenAI Codex）。論点・場面・組の並び・そのまま持つ 2 組と、元の file の指紋。

## Why

元の 6,000 file を 1 byte も違わず戻すため。

## How (usage)

`rebuild_packs.py` が読む。`rows` は「論点 3 つの元と対照の事実の番号:替えた論点」。

## Constraints

字を直さない。直すと元の zip と合わなくなり、自己検査が落ちる。

## Change impact

`rebuild_packs.py --self-test` を回す。

## Audience-specific notes

### For AI agents

作成した AI（OpenAI Codex）と、取り込んだ人（ドシエ 5c09fc）は別。1.7 の本文の採否は、この資料では決めない。

### For human engineers

提出する文ではない。
