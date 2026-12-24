---
file: docs/architecture/acd-1.7-trials/899-direct-entitlement-muse.md
audience: ai, human (起草者), 監査人, 第三者全般
last-updated: 2026-12-26
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / docs/architecture/acd-1.7-trials/README.md
---

# docs/architecture/acd-1.7-trials/899-direct-entitlement-muse.md

## What

ACD 1.7 英文再構成 899｜§2.4の直接許諾の文を分割して短縮する

## Why

ChatGPT（Codex名義）の試作008の材料を基に、一次資料で裏を取り直し、弱点を直した改善形。未採用の比較案で、人も法律家も起草していない。提出する本文（どの版の ACD）の一部ではなく、1.7 は確定していない。採否は 1.7 の作業場が議題 136 の物差しで決める。

## How (usage)

~~~sh
python3 -I .github/scripts/measure_trial_book.py docs/architecture/acd-1.7-trials/899-direct-entitlement-muse.md --version 1.6 --select 899
~~~

## Constraints

改善形で結論が変わる読みが出れば戻す（詳細は試作ファイルの見送り条件）。

## Change impact

現行§2.4の対象文を改善形へ置換する試作。語数対象文29語→対象2文26語（−3語）。1.6本文には触れない。

## Audience-specific notes

- 審査者: §2.4の直接許諾の文を分割して短縮する案で、未採用の候補である。名の 1.7 は作業場の名ではなく、1.7 は確定していない。本文（どの版の ACD）の一部ではない。
- 実装者: 土台はChatGPT（Codex名義）の試作008の材料で、一次資料で裏を取り直し弱点を直した改善形である。採るときは LICENSES の試作の冊の手順（Before / After・反例・測り・合議）を通し、採否は 1.7 の作業場が議題 136 の物差しで決める。
