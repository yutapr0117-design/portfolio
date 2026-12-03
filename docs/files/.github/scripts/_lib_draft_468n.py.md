---
file: .github/scripts/_lib_draft_468n.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/checks_license_draft.py (Check 468) / .github/scripts/_lib_draft_counts.py
---

# .github/scripts/_lib_draft_468n.py

## What

Check 468 のうち、草案の冒頭の変更一覧が直前の凍結版との差分のすべてを述べること（468n・箇条ごとの申告も）、CHANGELIST の変更表の「費用（語）」の合計（468s）、定義語の使い先（468 定義語）、提出の材料 §0d の表が前提にする条（468 §0d）を見る本体 `changes_faces(ROOT, draft, text, sep)`。返り値は（問題の文・箇条のまとまり・定義語の使用回数）で、後の 2 つは 468 の OK の行に数を出す。

## Why

`checks_license_draft.py` が advisory の予算 900 にちょうど達していた（2026-12-04）。次に 468 を触る PR が ADVISORY を足す形だったので、いちばん大きい塊（95 行）を無改変で移した（2026-11-23 に 468y/z を `_lib_draft_faces.py` へ移したのと同じ形）。

## How

- 呼び手は `checks_license_draft.run` の 468 の本体。字下げを 1 段浅くしたほかは文を変えていない。
- 前の版は「草案より小さい版のうち、冒頭で FROZEN TEXT を名乗る最新」—— 作業場の版を導く規則（`_lib_draft_state`）とは別で、ここは凍結した本文を探す。

## Constraints

- 移す前後で consistency の Check 468 の OK の行（箇条のまとまりの数・定義語の数を含む）が一字一句同じことを確かめた。
- 468n・468s を打つ mutation は LICENSES 側（草案の冒頭・CHANGELIST の表）を打つので、的は動いていない。

## Change impact

468n / 468s の読み方を変えるときはここを直す。返り値の形を変えたら、468 の OK の行（`checks_license_draft.py` の末尾）を一緒に直す。

## Audience-specific notes

- 機械層: `checks_license_draft.py` がまた予算に近づいたら、次は 468h（descriptor）か 468m（§16.4）を同じ形で出す。
