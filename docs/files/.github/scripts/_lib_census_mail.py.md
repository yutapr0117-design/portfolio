---
file: .github/scripts/_lib_census_mail.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: .github/scripts/census_decision_statements.py
---

# .github/scripts/_lib_census_mail.py

## What

アーカイブの写し（mbox 形式の月の file）から、通を切り出し（`mailbox_messages`）、ヘッダの欄を読み（`field`）、引用のヘッダの塊を見つけ（`_quoted_header_block`）、本人の文と段落だけを取り（`own_text`・`own_paragraphs`）、件名の履歴（"was …"）を畳む（`strip_subject_history`）6 つの関数。

## Why

2026-12-22 に `census_decision_statements.py`（予算 950/950）から逐語で移した。どれも census の他の名を使わない（`mailbox_messages` が使う `SPLIT` は同じ `_lib_mbox_envelope.ENVELOPE` をここでも持つ）。

## How

census が同じ名で re-export するので、`from census_decision_statements import own_text` の利用側はそのまま動く。doctest 25 件は Check 489 が census の doctest と一緒に回す（`checks_ci_verify.py`）。

## Constraints

- **関数の source を変えると、census の `definition_fingerprint` が変わる**。指紋は関数の source（docstring と注釈の行を除く）を hash し、THREAD-CANDIDATES の見出しの指紋と Check 498 (h2)・確定の門 gate_6c が照らす。動きを変える編集をしたら `census_decision_statements.py threads --pin` で一覧の見出しを書き直す。逐語で移したので、移した日の指紋は main と同じ（c3b03272e0d4ad72）。
- `SPLIT` を census の名で差し替えても、ここの `mailbox_messages` には効かない（差し替える利用側は 2026-12-22 に 0）。

## Change impact

通の切り出しと本人の文の取り方を変えると、census の候補（未読のスレッド）・決める側の文の数え・引用の照合が動く。

## Audience-specific notes

- **監査人**: doctest は `field` 8・`strip_subject_history` 8・`mailbox_messages` 4・`_quoted_header_block` 3・`own_text` 2。壊した写し（`field` を別の名にする）で 8 件が落ちることを、移した日に確かめた。
