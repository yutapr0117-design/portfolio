---
file: .github/scripts/probe_submission_target.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/_lib_dossier.py (submission_target_version) / .github/scripts/paraphrase_sheet.py
---

# .github/scripts/probe_submission_target.py

## What

提出対象の宣言が一意で正しいことと、読み合わせ表がその版を使うことを確かめる一時資料の対照。

## Why

宣言を読めないときに旧版1.0へ戻ると、別の版の条を使った表が成功終了する。複数の宣言から最初を選ぶ場合も、どれを審査するか一意に決められない。

## How

`python3 .github/scripts/probe_submission_target.py`。Check 489 からも回す。宣言の形・件数・読込失敗と、実際の `paraphrase_sheet.main()` の出力を24対照で確認する。明示した版、明示した写像、正常な既定値を受け入れ、不明な既定値では表を作らない。

## Constraints

一時ディレクトリに合成した本文と表だけを作る。実際の提出資料・固定資料は読まず、正式な読みを行わない。翻訳や法的効果の正しさを判定する道具ではない。

## Change impact

対照は selector と consumer の正負の動作を照らす。出力先や版指定の契約を変える場合は両方を合わせて確認する。

## Audience-specific notes

### For AI agents

`self_test(checker)` には旧実装を渡して、同じ対照が旧実装の誤りを検出することも確認できる。

### For human engineers

対象を指定できなかったことと、旧版を指定したことを区別する。

### For third parties / auditors

成功した表は選択した版の合成本文を含むことまで確認する。現実の提出可否をこの対照だけで保証しない。
