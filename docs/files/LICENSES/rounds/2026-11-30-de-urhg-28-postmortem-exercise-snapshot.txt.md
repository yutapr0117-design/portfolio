---
file: LICENSES/rounds/2026-11-30-de-urhg-28-postmortem-exercise-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-11-30-de-urhg-28-postmortem-exercise-snapshot.txt

## What

Urheberrechtsgesetz (UrhG) の §28 を 2026-11-30 に search_service の web open で確認した記録（ChatGPT-legal-review）。バイト単位の写しではない。

## Why

死後の権利行使者を相続人だけと扱わず、§12.4 の対象者全体への拘束と相続人の債務承継を区別する。（当てる条: ACD-1.4 Sections 12.4 (ACD-1.5 draft Sections 7.2)）

## How

公式の条文を読み、短い逐語片と、要約であると明示した注記を置いた（`add_law_snapshot.py`）。ヘッダに取得の日時 (UTC)・URL・取得した条・本文の sha256 を書いてある。

## Constraints

写しは道具を通ったもので、片と片の間に語が無いとは保証しない。法源は ACD を扱っていない。本文を直さない（`rounds/README.md`）。

## Change impact

この写しを引く節（§18 の行・jurisdictions）を直すときは、引用が本文に在るかを確かめる。版が改められたら取り直して新しい日付の写しを置く。

## Audience-specific notes

- **監査人**: ヘッダの URL を開き、片を原文に当てて確かめられる。
