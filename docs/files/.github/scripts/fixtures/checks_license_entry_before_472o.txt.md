---
file: .github/scripts/fixtures/checks_license_entry_before_472o.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_entry.py / .github/scripts/checks_ci_verify.py
---

# .github/scripts/fixtures/checks_license_entry_before_472o.txt

## What

Check 472o の時制判定を比較するための旧 consumer。#5949 commit `e7c38a253c56c92ea85755416d88e32bf266bd2c` の `checks_license_entry.py` と byte 単位で同じテキストを保存している。Git blob SHA は `37d2aadd4abee3cdd50778274cfecaf706c123fb`。

## Why

#5949 は `presents` 内の `sent` 等を履歴語と数える誤りを直したが、`will be sent` のような予定は、単語境界を正しても履歴扱いになっていた。同じ実資料・同じ合成文で旧新の `run(ctx)` を比較できるようにする。

## How

`python3 .github/scripts/checks_license_entry.py --self-test` だけが、Git blob SHA を照合してから `SourceFileLoader` でこの fixture を読み込む。8 種の対照で472l/m/n/o/pを実行し、旧版の未来文3件の誤免除と新版の拒否、過去の出来事・現在の提出対象の予定・通常の異版文を確かめる。浅い checkout やネットワークの有無に依存せず再現する。

## Constraints

これは現行検証に登録する module ではない。固定した旧版の振る舞いを対照にするテスト用資料である。旧版が誤って成功する対照も、その誤りが再現することを明示的に期待する。正式な提出資料は読取値だけを差し替え、書き込まない。

## Change impact

旧 consumer の履歴はそのまま保つ。別の旧版を比較したい場合は出典 commit と blob SHA、対照の期待値を明示して見直す。現在の root 修正は `checks_license_entry.py` 側へ行う。

## Audience-specific notes

- **実装者**: 固定した旧 fixture を現行の Check 登録へ加えない。機能の修正は現行 module に行う。
- **監査者**: 出典 commit と Git blob SHA、旧新の対照結果、正式な提出資料へ書き込まないことを確認する。
