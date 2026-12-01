---
file: .github/scripts/_lib_review_commands.py
audience: ai, human, maintainer
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_submission.py (Check 472c) / .github/scripts/checks_license_entry.py (Check 472p)
---

# 審査者に案内する検証コマンドの完了確認

## What

`REVIEWERS.md` の数値と digest 検証、および添付欄の SHA-256 が実行結果に一致するかを判定する。

## Why

期待する数の `OK` が出ても、その後のファイルが `FAILED` なら成功ではない。
旧 Check 472c は stdout の値だけを読み、終了コードと stderr を落としていた。

## How

Check 472c は記載されたコマンドをそのまま実行し、終了コード・stdout・stderr を渡す。
`grep -c` の未一致は終了 1・表示 0 なので、数値の期待値が 0 の場合に限り認める。
それ以外の非ゼロ終了、診断、digest の `OK` 以外の行、期待値の不一致は失敗になる。
同じ Check から doctest の対照も実行するため、現在の資料が正常なだけで判定器の退行が隠れない。

Check 472p は `sha256_result_problem()` に shell の終了コード・stdout・stderr と期待する digest を渡す。
終了 0・診断なしに加え、stdout が stdin (`-` / `*-`) の SHA-256 1 行であることを求める。
期待する digest の後の失敗・診断・追加行を、添付の確認済みとして扱わない。
判定する終了コードは shell から返されたものであり、pipeline の各段の終了コードを個別に収集する関数ではない。

## Constraints

この関数は実行結果だけを検証する。資料の事実やコマンドの意図が正しいかは別の確認である。
実行対象の選択はそれぞれの Check に残す。472c のコマンドを改変しない規則と、472p の利用可能な hash 道具への代替を維持する。

## Change impact

判定を変えるときは、正当な `grep -c` の未一致と checksum の部分失敗を同時に対照する。

## Audience-specific notes

- **監査人**: Check 472c は資料に記載されたコマンド自体を実行し、出力と完了状態を照らす。
