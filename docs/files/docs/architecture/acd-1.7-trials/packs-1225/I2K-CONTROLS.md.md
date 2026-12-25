---
file: docs/architecture/acd-1.7-trials/packs-1225/I2K-CONTROLS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/packs-1225/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1225/I2K-CONTROLS.md

## What

I2K の検証点 200 と場面 40 の表（作成: OpenAI Codex・並べ直しはドシエ）。

## Why

2,000 組の中身は、この表の行 2 つと場面 1 つの組合せだから、読む対象はこの表になる。

## How (usage)

条の順に引く。記号は `i2k-parts.json` の鍵と同じ。

## Constraints

誤編集の列は検出の試しの字で、採用の候補ではない。

## Change impact

`i2k-parts.json` と一緒に変える。

## Audience-specific notes

### For AI agents

作成した AI（OpenAI Codex）と、取り込んだ人（ドシエ 5c09fc）は別。1.7 の本文の採否は、この資料では決めない。

### For human engineers

提出する文ではない。
