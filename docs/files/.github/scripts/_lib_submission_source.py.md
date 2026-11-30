---
file: .github/scripts/_lib_submission_source.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_license_submission.py
---

# .github/scripts/_lib_submission_source.py

## What

Check 463 が提出要件の行を読む前に、fenced code block と HTML comment を除く。対象は `ACD-1.0.submission.md` §B.0 と `SUBMISSION-MATERIALS.md` の要件表。

## Why

コード例や非表示コメントに置いた表で、正式な材料の欠落を補えていた。逆に、不完全な例の表が先にあると、その後の正式な表が揃っていても欠落と判定された。要件の内容を判定する前に、どの行を根拠へ数えるかを揃える。

## How

`requirement_source(text)` は改行を保った文字列を返す。backtick / tilde の fence は種類と長さを追い、HTML comment と互いに入れ子の状態を混同しない。表の一行の code span と、escape した comment の開始記号は可視のまま残す。

`requirement_source_failures()` の 17 対照を Check 463 が実行する。架空の行だけを使い、実在する資料や通信には触れない。

## Constraints

- 表の見出し、必要項目、事実の充足条件は既存の Check 463 が判断する。
- 一般の Markdown 描画器ではない。HTML 全体、見出しの意味、事実の正しさはこの helper で判断しない。
- 閉じていない fence / comment の後ろを正式な材料として数えない。

## Change impact

除外範囲の変更は、例だけでの成功と、例の後の正式な行の消失の双方を対照する。

## Audience-specific notes

審査資料の完全性をコード例の存在から主張しないための内部検査であり、提出の要件自体を追加するものではない。
