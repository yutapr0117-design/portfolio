---
file: .github/scripts/_lib_submission_materials.py
audience: ai, human, auditors
last-updated: 2026-12-28
canonical-ref: .github/scripts/checks_license_submission.py (463) / .github/scripts/checks_license_self_reporting.py (460 (s)) / LICENSES/ACD-1.0.submission.md / LICENSES/SUBMISSION-MATERIALS.md
---

# .github/scripts/_lib_submission_materials.py

## What

Check 463 の読み口。提出の材料（`ACD-1.0.submission.md` の §B.0）と申請日の 1 枚（`SUBMISSION-MATERIALS.md` の要件表）が、OSI の要求項目の行をすべて持ち、事実の列が空でないかを見る。

## Why

`checks_license_submission.py` が advisory 900 行を越えていて、#6019 の直し（同じ必須項目に複数の行が在るとき、1 行が満たせば緑になる穴を閉じる）を足す余地が無かった。統合の (b) の判断で、Check 463 の本体をこの葉へ分けた（2026-12-03）。

## §B.0 の提出対象

`SUBMISSION-TARGET` の版を使い、英語の表の `Fact for ACD-<版>` と `Autonomous Commons Dedication, version <版>` を独立に照合する。両方が同じ旧版でも止める。各欄は一つとし、空白の連続はまとめる。正式名や欄の書式を変更するときは `submission_identity_problems` と対照例も見直す。

照合するのは資料内の整合性だけ。利用実績に出る別版、コメント、コード例、申請日の和文の版記入欄は対象にしない。添付や送信メールは別に確認する。

## How

- `REQUIREMENTS_463` は OSI の要求項目の表（1 項目 1 行）。Check 460 (s) が import して長さを数え、散文の「Check 463 は N 項目」と照らす。
- `submission_fact_matches(value, pattern)` は、句読点だけの値を答えと数えない。
- `materials_problems(ROOT)` は §B.0 の表と申請日の 1 枚の要件表を読み、(不一致, 要求項目の数, 行見出しの数) を返す。

## Constraints

- 分けた commit では、関数と表の中身を変えていない。Check 463 と 460 の出力は分ける前と byte で同じ。
- 行の在否と事実の列の空でなさを見るだけで、事実の正しさは判定しない。
- 「提出する人」（自然人であること）は、申請日の 1 枚の要件表（463b）だけで見る。§B.0 の表には行が無く、英語の行は `ACD-1.0.submission.md` §A に在る（2026-12-28）。

## Change impact

要求項目を足すか減らすときは `REQUIREMENTS_463` を直す。散文の項目数は Check 460 (s) が照らす。

## Audience-specific notes

- 実装者: Check 463 の呼び出しは `checks_license_submission.py` の 463 の区間に残す（Check 105 は区間の中に自分の番号を名指す check の呼び出しを求める）。
