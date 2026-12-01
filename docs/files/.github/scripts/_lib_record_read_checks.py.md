---
file: .github/scripts/_lib_record_read_checks.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/record_read.py
---

# .github/scripts/_lib_record_read_checks.py

## What

読了記録の成功と途中失敗を、実際の記録入口へ合成入力として渡す10条件。

## Why

失敗した記録から読了一覧だけが残ると、未読の数と来歴が食い違う。子処理の終了コードと、全保存先の元のbytesを対照する。

## How

`record_read.py --self-test` から呼ぶ。独立した一時ディレクトリに合成の記録と実行可能な子処理を置き、成功、censusの途中失敗、同期失敗、AS-OF/LOGの欠落、LOG保存失敗を試す。dry-run、no-thread、log-onlyの正常経路も確認する。

## Constraints

実際の読了資料・アーカイブ・固定された門を読まない。保存した合成ファイルの完全一致を確認する。強制終了や並行書込みの保証ではない。

## Change impact

記録先や正常経路を変えるときは、実行結果とファイル内容の対照を更新する。

## Audience-specific notes

- **監査人**: 件数の正しさだけでなく、失敗した操作が読了の証跡を残していないことを確認する。
