---
file: .github/scripts/_lib_word_cap.py
audience: ai, human, auditors
last-updated: 2026-12-13
canonical-ref: .github/scripts/checks_license_stated_counts.py (Check 498 (m)) / .github/scripts/measure_trial.py (上限までの余白の行)
---

# .github/scripts/_lib_word_cap.py

## What

作業中の草案の語数（`prepare_version_freeze.size()`・草案の冒頭の *This draft* と同じ数え）と、その版の CHANGELIST の冊の印 `<!-- WORD-CAP: ACD-<版> N -->` を比べる。`cap()` が印を読み（版の違い・値の 2 つ以上を問題にする）、`problems()` が上限超えを名指し、`margin_line()` が measure_trial の「上限までの余白」の 1 行を作る。

## Why

2026-12-13 のオーナーの依頼（issue 8820）「語数に上限を決め、超える穴は errata で開示して、門を 1 回で確定させ 6b を回します」と議題 114。法域の読みのたびに語で閉じて本文が 3,551 → 5,511 語に伸びたので、上限を超える採用を RED にし、超える隙は errata の側へ回す。材料は Claude Duet の #8821。

## How

Check 498 (m)（BLOCKING: 上限超え・印の不整合／ADVISORY: 作業中の版に印が無い）。`python3 .github/scripts/_lib_word_cap.py --self-test`（doctest 9）。

## Constraints

印が無い版は ADVISORY で名指す（無いと黙る gate にしない）。BLOCKING にしないのは、次版を開いた日に全員の PR を止めないため。

## Change impact

数え方を変えるなら `size()` を変える（草案の冒頭の *This draft* と同じ数えを保つ）。

## Audience-specific notes

- **本文**: 試作の測り（measure_trial）の「語数の上限」の行で余白を見る。超える案は errata の側へ回す。
