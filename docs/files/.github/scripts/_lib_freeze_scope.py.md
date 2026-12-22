---
file: .github/scripts/_lib_freeze_scope.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/prepare_version_freeze.py / LICENSES/ACD-1.4.machine.json
---

# .github/scripts/_lib_freeze_scope.py

## What

機械記述子の outOfScope にある4種類の除外を、what の識別内容に対応する1.5の条番号へ移す。

## Why

配列の位置だけで条番号を与えると、意味を変えない並べ替えでも商標の除外が第三者権利の条などを指す。件数が4のままなら旧処理は誤対応を検出しなかった。

## How

prepare_version_freeze.recite_1_5 から呼ぶ。既知の4種類が一度ずつ揃うことを先に確認してから更新する。配列の順序や他の欄は保持する。Check 489 で24通りの順序と9種類の不正入力を検証する。

## Constraints

現行の凍結記述子は変更しない。既知の除外を追加・改名するときは対応表も本文と照合して更新する。数が合うだけの未知・重複・欠落項目は推測で割り当てない。

## Change impact

新しい版の条番号を定義するときは、順序に依存せず項目と条の対応を更新する。

## Audience-specific notes

- **監査人**: 条番号の対応を確定前に本文と照合する。この検査は各除外の法的評価を代替しない。

- **2026-12-22**: 記述子を 1.5 の条の番号へ書き換える表（`CLAUSES_1_5`・`recite_1_5`）と、次版の記述子の再頒布注（`TEXT_REDISTRIBUTION_NOTE` / `_TERMS` / `_REQUIRED`）を `prepare_version_freeze.py` から無改変で移した（そちらは 900/900 で予算の縁だった）。確定の道具は import して同じ名で持つので、Check 451g（`prepare_version_freeze` の名で読む）と `descriptor()` は変わらない。451g の mutation の的もこの file へ移した（手で当てて 451g が「再頒布注の不足語」で赤）。
