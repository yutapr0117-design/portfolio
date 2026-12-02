---
file: .github/scripts/_lib_gate_output_probe.py
audience: ai, human, 監査人
last-updated: 2026-11-30
canonical-ref: .github/scripts/prepare_gate_reading.py / .github/scripts/checks_license_gate.py
---

## What

`output_location_selftest()` は、読み合わせ資料の出力先を18対照で確かめ、誤りと対照数を返す。既存 Check 504b が呼ぶ。

## Why

実行元とは違う checkout の中も、リポジトリの外ではない。正式な読みの前に、別の作業ツリーを出力先として許す退行を止める。

## How

一時 Git で通常の repository・linked worktree・bare repository を作る。空の外部ディレクトリは通し、管理領域、解決済み symlink、壊れた管理情報、既存のファイルや内容は拒否する。Git 用の環境変数が判定先を変えず、Git の失敗を正常と扱わないことも確認する。

## Constraints

3対照は架空の ACD-9.8 / 9.9 の本文で実際の `main()` まで呼び、正常時だけ3ファイルを作り、別 checkout と linked worktree では出力先も作らないことを確認する。門の判定は合成データへ差し替え、実際の固定資料・結果・読み手は扱わない。

## Change impact

本体の出力先判定を変えたら、通常の外部出力を保持しつつ、拒否対象に何も書かないことをこの対照で照らす。

## Audience-specific notes

- これは出力場所の事前確認であり、読み手のファイルアクセスを隔離する仕組みや、検査後の他プロセスの変更を防ぐ仕組みではない。
