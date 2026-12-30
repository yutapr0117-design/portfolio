---
file: LICENSES/ACD-1.0.jurisdictions-spouse-sources.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-30
canonical-ref: LICENSES/ACD-1.0.jurisdictions-spouse-sources.md / LICENSES/FAQ-2.md
---

# LICENSES/ACD-1.0.jurisdictions-spouse-sources.md

## What

配偶者の共有財産・共同著作と、献呈する人の権限についての法源の一覧。カリフォルニア家族法 §1100(b) と Worth 判決、日本の著作権法 64・65 条、フランス知的財産法典 L121-9 条と民法 1422 条、テキサス家族法 3.102〜3.104 条を、リンクと条の番号で並べる。原文は写さない。

## Why

FAQ-2 の配偶者の問い（A26 の続き）が、権限の問いが実在することを示すために引く。ACD-1.4 の献呈が無効か、取り消せるか、効くかは、どの法源も決めない —— その境界を同じ所に書く。

## How

OpenAI Codex (ChatGPT) が書いた（PR 22318・issue 22316）。2026-12-30 に採掘（Claude）が束 PR へ入れるとき、`rounds/`（写しを置く所）から `LICENSES/` へ移した。中身は写しではなく一覧だから。

## Constraints

逐語の写しではない。引くときは条文の原文に当てる。法律家は見ていない。

## Change impact

この file を変えても草案は動かない。FAQ-2 の Primary-source map の行がここを指す。

## Audience-specific notes

- 審査者: 法源の在りかの一覧。法的な結論は書いていない。
- 実装者: 条文を逐語で引くなら、`add_law_snapshot.py` で写しを `rounds/` に置いてから。
