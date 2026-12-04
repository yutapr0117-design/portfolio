---
file: .github/scripts/_lib_changelist_appendix.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/checks_license_quotation.py (Check 470b の源) / .github/scripts/prepare_version_freeze.py (付録を書く)
---

# .github/scripts/_lib_changelist_appendix.py

## What

凍結した版の CHANGELIST（`ACD-*-CHANGELIST*.md`）の「## 付録: 確定時点の …」の節の ``` の塊（確定時点の草案ヘッダ・変更の一覧・2 つ目以降の差の一覧の逐語）を読む。Check 470b が引用の照らしの源に入れる。

## Why

確定の道具は、凍結した版の変更の一覧を CHANGELIST の付録へ逐語で移し、`CHANGES-ACD-<版>.txt` を pointer にする。470b の源は `ACD-1.*.txt` と `CHANGES-ACD-*.txt` だけだったので、凍結した一覧の逐語を引く行は、作業中の一覧が同じ文を持つ間だけ通り、言い方が変わると近い文として RED になった（2026-12-04・#7506 の予行: errata-2:55 が凍結した 1.5 の一覧の項 3 を逐語で引く行）。確定のたびに起きうる型。

## How (usage)

470b の中で回る。自己検査は `python3 .github/scripts/_lib_changelist_appendix.py`（doctest・Check 489 の表）。

## Constraints

- 読むのは「付録: 確定時点の」で始まる節の ``` の塊だけ（表や他の節のコードの塊は読まない）。

## Change impact

確定の道具の付録の見出しを変えたら、ここの見出しの語も合わせる（mutation がこの語を打つ）。

## Audience-specific notes

- 機械層: 確定の予行で 470b が凍結した一覧の逐語の引用を拾ったら、ここが付録を読めているかを先に見る。
