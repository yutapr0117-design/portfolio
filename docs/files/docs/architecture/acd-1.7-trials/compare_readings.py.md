---
file: docs/architecture/acd-1.7-trials/compare_readings.py
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/README.md / LICENSES/ACD-1.6-CHANGELIST-4.md
---

# docs/architecture/acd-1.7-trials/compare_readings.py

## What

二案比較｜同じ箇所の別案484組と二条の同時変更839組を再現する。OpenAI Codex による未採用の比較資料。

## Why

単独の照合では、二条を同時に直した時にどの基準句が両方とも外れるかが分からない。例として案038と064では、B043の対象句は消え、併読句は2回に増える。

## How

置換が重なる二案は同じ原文から別々に照合する。別の条を直す二案は原文・A・B・両案を比較し、重複も数える。既知の負例と未知の追記を別に検出する。

## Constraints

議題136・137の範囲で比較する。本文、凍結版、GATE-PIN、提出対象を変更しない。

## Change impact

起草時の再読箇所を示す。法的効果や OSI の判断は未確認。

## Audience-specific notes

- 起草者は事例に対する結論とその根拠を確認する。
- 監査人は引用の一致と意味の維持を別々に検討する。
