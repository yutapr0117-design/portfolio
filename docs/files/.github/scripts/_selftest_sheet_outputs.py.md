---
file: .github/scripts/_selftest_sheet_outputs.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/paraphrase_sheet.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_sheet_outputs.py

## What

複数の文書から読み合わせ表を生成する際に、出力名が衝突して先の表を消さないことを実 CLI で照合する。

## Why

出力名の区切り置換は一対一でない。二冊を読んだ件数だけを見れば成功でも、保存された表が一冊分だけになるため、件数と各文書の内容の両方を確認する。

## How

`python3 .github/scripts/_selftest_sheet_outputs.py`。位置引数で別の checkout を指定でき、`--json` で個別の結果を返す。不一致があれば非ゼロ終了。Check 489 からも実行する。

## Constraints

- 一時ディレクトリで区切り置換、先頭の点、同じ入力、symlink による同じ入力、Unicode 名の衝突を作る。
- 出力未作成と既存出力の両方を対照にし、衝突時に出力や入力が変わらないことを確認する。衝突の前に正常な文書があっても書込みを始めない。
- 正常な異なる二文書、再生成、参照0への更新、出力なしの件数表示を保持する。現凍結 ACD-1.4 は読むだけで、本文、変更一覧、正式な読みや GATE の記録は変更しない。
- 先頭の点の例だけは実 main の ROOT を一時ディレクトリへ向ける。比較本文の所在は公開 checkout のままで、正式の gate 読みを行うものではない。

## Change impact

出力名の仕様を変えた場合は、名前の一意性と従来の再生成の契約を併せて確認する。

## Audience-specific notes

審査資料の作成者へ、読み込んだ冊数と生成した表の数が食い違う成功を返さないための対照である。表の法的解釈や読み合わせ完了は認定しない。

## Related

`docs/files/.github/scripts/paraphrase_sheet.py.md`、`docs/architecture/check-repository-consistency-map-2.md`。
