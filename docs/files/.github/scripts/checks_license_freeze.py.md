---
file: .github/scripts/checks_license_freeze.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2027-01-01
canonical-ref: .github/scripts/check_repository_consistency.py (CHECK_SOURCE_FILES と run 呼び出し) / LICENSES/FROZEN.md
---

# .github/scripts/checks_license_freeze.py

## What

ライセンスの凍結と確定を守る Check 群: **453**（凍結中のライセンス提出物が動かないこと —— `LICENSES/FROZEN.md` の FREEZE-DATA が pin した sha256・表の行数・対象 path の集合）/ **453e**（FROZEN.md 冒頭の凍結版目録と FREEZE-DATA の凍結本文集合）/ **490**（確定した本文が、確定の作業で壊れていないこと —— 1 行目・題名・節の連番・冒頭の語数と条数の申告・CHANGELIST・申請する版の冒頭の時制）。

## Why

2026-12-23 に `checks_license_surfaces.py` から切り出した。862 / 900 行（advisory）で、12 月に 13 commit が入っていた。453 と 490 はどちらも版を確定する日に効く検査で、run の中の変数を 445 / 451 / 452 と共有しない（AST で数えた）。目録・helper（`draft_posting_selftest_errors`）・節は無改変で移した。

## How

`check_repository_consistency.py` が `run(_ctx)` で呼ぶ。dispatch は `checks_license_surfaces` の直後に置いたので、gate の出力の順は分ける前と同じ。単体では走らせない（scoped は `CHECK_ONLY_MODULE=checks_license_freeze`）。

## Constraints

Check 453cは草案の再投稿の選択も10個の一時ファイルで検査する。記録の順序が変わっても最新の投稿から30日を数え、別の節のURLを借りず、不正または曖昧な投稿記録を古い記録で代用しない。
- Check 490 の節数導出は、CLAUSE-MAP が無い版は直前の節数を使う。不正な既存表は490cの誤りを残し、対応先がすべて `—` の表も検査を落とさず節の不足として照合する。
- Check 453 / 453d は `_lib_freeze_data.freeze_rows` が読む一意で完了した表を使う。表外の pin で欠落を補わず、重複表・未完了表・不正行を拒否する。13条件の合成対照を Check 453 で実行し、次版の正当な追記も維持する。
#5102 の対照をこの実装へ統合した。Check 453c が判断の重複・実在しない日付・未来の日付など12例を実行し、投稿・拒否の壊れたmarkerは停止理由として返す。
Check 453c は `submission_gate.clock_selftest_errors()` の10条件も実行する。同一瞬間にUTCとJSTで日付が異なっても、提出と確定の入口が既定UTCで同じ待期・未来日付を判定し、明示 `today` は保持する。一時資料とmock時計だけを使い、正式な固定資料や読みを扱わない。

## Change impact

453 を緩めると、凍結した本文の byte が変わっても CI が止まらない（審査中の差し替え）。490 を緩めると、確定の作業の誤り（最後の節の欠け・題名の版の取り違え）が凍結の後まで残り、凍結しているので直せない。どちらの module も、変えると safe_merge が確定の予行を回す（REHEARSE_TRIGGER の `checks_license_[a-z_]+`）。

## Audience-specific notes

- **ai**: sha256 を書き換えて 453 を黙らせない。本文の欠陥は errata に記録して次版の草案で直す（CLAUDE.md §7）。
- **監査人**: 453 の対象の集合と行数も pin してあるので、対象を外す形の実質的な解除も RED になる。

- 2027-01-01（機械層・Issue #27358）: Check 453e を追加。FROZEN.md 冒頭見出しから抽出した版集合を FREEZE-DATA の ACD-*.txt 行と照合し、版の欠落・余分・重複を検出する。見出しだけを 1.6 から削る／1.7 に替える self-test と正常例を実装した。凍結本文・hash・提出対象・適用版は変更しない。

- 2026-12-23（機械層・議題 149）: Check 453d に札つきの面「凍結本文の表の行」（BLOCKING）を足した。入口の「There are <N> frozen texts」の直後の表の行の本文の名を、FREEZE-DATA の凍結本文と照らす。確定の道具は表に行を足さないので、確定の直後のこの RED は、`rehearse_version_freeze.py` の `EXPECTED_BRANCH`（`"453d": "凍結本文の表の行"`）が札で予期する。札の無い 453d（pin の数・列挙・版の数の語）は finish() が直すので、一覧の外のまま。
