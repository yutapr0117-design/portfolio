---
file: docs/architecture/acd-1.7-trials/DOCCHECKS.md
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-23
canonical-ref: docs/architecture/acd-1.7-trials/docchecks/ / LICENSES/ACD-1.6-CHANGELIST-4.md (議題 137・146)
---

# docs/architecture/acd-1.7-trials/DOCCHECKS.md

## What

OpenAI Codex の説明照合（`docchecks/D*.md` と道具 `check_docclaims.py`）の説明。file の形、「英語の検討案」が外向きの冊へ写す文でも下書きでもないこと（B14）、pin が外向きの冊の blob で議題 146 の付け替えで止まること、誰が何を照らしたか、1.7 との関係を持つ。

## Why

2026-12-23 の束（D 52 本と道具 D000）で説明照合を形を変えずに受けた。dir の README は上の段の `.md` だけを一覧に出すので、`docchecks/` の読み方と B14 の段を、番号の無い上の段の file 1 本に置いた（`EFFECTS.md`・`READING-PAIRS.md` と同じ形）。

## How

統合が書いた（B14 の段は READING-PAIRS.md の機械層の文の形に合わせ、道は議題 146 の付け替えと各冊の持ち主の PR にした）。照らしの結果は機械層（b4c023）と本文（27cebe）の便から写した。

## Constraints

採否は決めていない。提出する本文の一部ではない。英語の検討案を FAQ・EXAMPLES などの外向きの冊へ写さない。

## Change impact

この file を変えても本文も CI の判定も動かない。外向きの冊（FAQ・EXAMPLES ほか）の byte が変わると、D の記録は pin の違いで止まる —— 付け替えの後に pin を取り直す。

## Audience-specific notes

- 審査者: 説明照合は外向きの説明を読み直す一覧の材料で、ACD の条文の一部でも、オーナーの回答でもない。
- 実装者: 英語の検討案を外向きの文書に写さない。D の `review` の番号は効果の判定ではなく読み直しの契機。
