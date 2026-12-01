---
file: .github/scripts/_lib_reviewer_languages.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_submission.py (Check 472i)
---

# .github/scripts/_lib_reviewer_languages.py

## What

REVIEWERS の「What to open first」と文書の言語の表から、File 欄の全リンクを読む helper。

## Why

実際の言語表には、条別解説 2 面、審査者/ラベル 2 面、変更一覧 5 版を一つの File 欄へ並べた 3 行がある。旧検査の正規表現は単独リンクだけを想定し、この 9 ファイルを丸ごと外した。開く順の表も先頭リンクだけを読み、日本語の自己監査を 2 番目に置いた行の表示を見なかった。

## How

`file_entries(lines, file_column)` は、元の行・File 欄の参照一覧・3 セルと、読めなかった行の診断を返す。Check 472i が既存の文字比率で全参照を照らす。`file_entry_failures()` の 10 対照も同じ Check に接続する。

## Constraints

- File 欄の全リンクを読む。説明欄や問いの欄のリンクを言語表示の対象へ足さない。
- `#節` 付きリンク、強調された表示、エスケープした縦棒を保持する。見出し・表の区切り・fence 内の例は照合対象にしない。
- File 欄の欠落や 3 列として読めない行は診断する。言語の空欄と未知の値、リンク先の不存在は呼出し元が診断する。
- 言語の閾値や 20 行の下限を変えず、日本語文書の削除・翻訳を合格条件にしない。文書本文は変更しない。

## Change impact

入口表の列を変更するときは、この helper と Check 472i の列番号も照らす。複数リンクの後方と、説明欄の別リンクの正負対照を保つ。

## Audience-specific notes

審査者へ示す言語の案内と指す文書を対応させる検査であり、翻訳の正確さや法的内容を認定しない。

## Related

`docs/files/.github/scripts/checks_license_submission.py.md`、`LICENSES/REVIEWERS.md`。
