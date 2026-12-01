---
file: .github/scripts/_selftest_revision_draft.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/moved_clauses.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_revision_draft.py

## What

一時 Git の履歴と作業ツリーに異なる草案を置き、`moved_clauses.py` の実 CLI が過去の revision の草案を選ぶことを確かめる23条件。

## Why

現在が1.5である場合、旧 `load(<rev>)` は過去にも1.5のファイル名を使った。1.4しか無かった revision は読み取れず、過去に二つの active 草案があっても一方だけを選び、変更0と報告した。過去の入力はその時点の tree から一意に定める必要がある。

## How

`python3 .github/scripts/_selftest_revision_draft.py`。別 checkout の実装へ当てるには、その repository path を位置引数で渡す。`--json` で各条件の結果を表示し、`--require-pass` で一件でも外れたら非ゼロ終了する。引数なしの Check 489 も全件一致を要求する。

## Constraints

- 標準ライブラリと Git だけを使う。一時ディレクトリへ consumer を複写し、過去1.4、後続1.5、二つの active 草案、pointerのみ、草案なしの実commitを作る。
- commit・短縮commit・tag・branch・親参照、明示path、file入力、AFTER省略、`--refs`、合成の台帳行を実CLIに渡す。現在の未commit変更や草案の曖昧さを過去の選択へ混ぜないことも検査する。
- 各呼出しで一時入力・Git index・HEADが不変であることを確認する。元consumerのSHA-256も不変。正式な読み、保存済み台帳、凍結正文や実際のGATEを読み書きしない。
- 条番号の版間対応や、差が法的な効果を変えるかは判定しない。

## Change impact

consumerの入力仕様や出力形式を変えると、この対照も失敗する。失敗を消すために過去草案の選択や入力不変の期待を弱めない。

## Audience-specific notes

過去の判定へ戻れることを確かめる機械的な対照であり、判定の内容や法的レビューの完了を認定するものではない。

## Related

`docs/files/.github/scripts/moved_clauses.py.md`、`docs/architecture/check-repository-consistency-map-2.md`。
