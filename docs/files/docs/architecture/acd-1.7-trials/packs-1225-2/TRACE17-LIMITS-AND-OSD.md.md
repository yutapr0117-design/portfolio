---
file: docs/architecture/acd-1.7-trials/packs-1225-2/TRACE17-LIMITS-AND-OSD.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-25
canonical-ref: docs/architecture/acd-1.7-trials/packs-1225-2/README.md / LICENSES/ACD-1.6-CHANGELIST-5.md
---

# docs/architecture/acd-1.7-trials/packs-1225-2/TRACE17-LIMITS-AND-OSD.md

## What

TRACE17 の台帳の行ごとの事例 49・OSD 10・新規基準 8・近い 6 ライセンス（作成: OpenAI Codex・並べ直しはドシエ）。

## Why

開示の項を、実際の場面で確かめるため。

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
