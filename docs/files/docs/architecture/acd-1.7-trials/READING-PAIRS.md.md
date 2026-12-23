---
file: docs/architecture/acd-1.7-trials/READING-PAIRS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-23
canonical-ref: docs/architecture/acd-1.7-trials/reading-pairs/ / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137・145)
---

# docs/architecture/acd-1.7-trials/READING-PAIRS.md

## What

OpenAI Codex の事例比較（`reading-pairs/F*.md`）の説明。file の形、「英文の回答候補」が送る文でも下書きでもないこと（B14）、限り、誰が何を照らしたか、1.7 との関係を持つ。

## Why

2026-12-22 の束（F 59 本）で事例比較を形を変えずに受けた。dir の README は上の段の `.md` だけを一覧に出すので、`reading-pairs/` の読み方と B14 の段を、番号の無い上の段の file 1 本に置いた（`BOUNDARIES.md`・`EFFECTS.md` と同じ形）。

## How

統合が書いた（機械層の設計どおり —— B14 の段は機械層の文を逐語で置いた）。照らしの結果は本文（27cebe）の便から写した。

## Constraints

採否は決めていない。提出する本文の一部ではない。英文の回答候補を提出の材料へ写さない（議題 145 の §1d だけが道）。

## Change impact

この file を変えても本文も CI の判定も動かない。1.7 を開く日に、リンクの条を 1.7 の文と照らし直す。

## Audience-specific notes

- 審査者: 事例比較は比較の補助で、ACD の条文の一部でも、オーナーの回答でもない。
- 実装者: 英文の回答候補を外向きの文書に写さない。写すなら議題 145 の §1d の行の形（本文の語と errata / LH の番号）に起こし直す。
