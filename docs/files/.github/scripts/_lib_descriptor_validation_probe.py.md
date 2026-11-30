---
file: .github/scripts/_lib_descriptor_validation_probe.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/_lib_descriptor_references.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_lib_descriptor_validation_probe.py

## What

`descriptor_validation_selftest()` は架空9.8/9.9の資料を使い、carryover と section4c の
実際の `main` へ20条件を通して失敗した条件名を返す。

## Why

共有readerだけが厳密でも、呼出側が不正な参照を無視すると提出監査は成功してしまう。
二つの入口を通して、型や版の不正が比較・監査表の出力前に止まることを確かめる。

## How

入れ子と重複のある正常形、非文字列・空・不正な clause、版の欠落・不一致、不正 JSON、
参照の無い記述子を対照する。さらに、未作成の記述子を section4c が許すことと、
書式は正常だが本文に無い番号について各道具の既存の扱いを保持することを確認する。

## Constraints

- 作るのは一時ディレクトリの架空本文と記述子だけ。実資料・凍結データ・正式な読みを変更しない。
- ROOT / LIC / argv の変更は各対照の後で復元する。通信は使わない。
- 複製した本文の意味や、持ち越した記述が正しいかを判断する対照ではない。

## Change impact

`measure_descriptor_carryover.py --self-test` と既存 Check 489 から呼ぶ。新しい Check 番号は追加しない。

## Audience-specific notes

- **改修者**: 延べ数と異なる参照数の両方を確認し、共通化で集計単位を変えない。
- **監査人**: 20条件は入力と出力の対応の対照であり、法律のレビューの完了ではない。
