---
file: .github/scripts/submission_gate.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/REVISION-PROTOCOL.md (§3.6 の 6b・6c) / LICENSES/FROZEN.md (POSTED-VERSION marker) / .github/scripts/prepare_version_freeze.py (gate_6b・gate_6c)
---

# .github/scripts/submission_gate.py

## What

凍結済みの版 (`ACD-1.4` など) を license-review へ出す日に、段 6b (license-discuss に届いてから 30 日) と 6c (未読 0・反映・写しの鮮度) を確かめる。6b は `FROZEN.md` の `<!-- POSTED-VERSION: ACD-x.y <届いた日> <公開アーカイブの URL> -->` から数え、拒否の道 (`POSTING-REJECTED` と `STAGE-6B-DECISION proceed`) も読む。6c は `prepare_version_freeze.gate_6c` をそのまま使う。適用の版との食い違いは知らせるだけ (`NOTE:`)。何も書き換えない。`posted_problems` は Check 453c が毎回使う。

## Why

1.4 は list に出す前に `--not-for-submission` で確定したので、1.4 そのものを出す日には確定の道具 (gate_6b) が回らず、6b を見る機械が無かった (2026-11-23・6d の指摘)。

## How (usage)

引数全体が `ACD-N.M` の版 1 個であることを、origin や投稿条件を見る前に検証する。不明なオプション、余分な値、不完全な版番号を捨てて別の版の結果へ変換せず、終了 2 と使い方を返す。

```sh
python3 .github/scripts/submission_gate.py ACD-1.4
```

## Constraints

`ACD-1.0.submission.md` の独立した行にある唯一の `SUBMISSION-TARGET` を、添付生成と共通の `prepare_submission_attachment.declared_target` で読む。提出日の引数と違えば停止する。たとえば宣言だけを新版に替えた日には、旧版の引数と旧版の添付欄が一致していても通さない。同じ版の宣言が二つある場合も、正しい宣言の後に壊れた宣言がある場合も、Check 472p と提出日の両方で止める。

`POSTED-VERSION` と `POSTING-REJECTED` は版ごとに一つの現行証拠だけを許す。複数の投稿、複数の拒否、投稿と拒否の混在は、古い投稿で段6bを通せるため停止する。過去の試行は `LICENSES/rounds/` に残し、FROZEN.md の marker は一つにする。

添付の `Canonical text` 欄は1行だけとし、先頭の code span が提出版の `LICENSES/ACD-N.M.txt` を完全な path で名指す。後ろの URL や再現コマンドに正しい版があっても、先頭の別版・接尾辞付きの別ファイル・重複する欄を補わない。同じ判定を Check 472p でも使い、実測の行数・語数・SHA-256とともに照合する。一時ファイルで欄の10例と、欄を正しいまま宣言だけを変える8例を確認する。

#5102 の対照をこの実装へ統合した。Check 453c が判断の重複・実在しない日付・未来の日付など12例を実行し、投稿・拒否の壊れたmarkerは停止理由として返す。`POSTED-VERSION` は版ごとに1件だけ許し、同じ版の複数markerで最新の投稿日だけを採用しない。単一・同じ版の重複・別版併存の合成資料を `posted_marker_selftest_errors()` で対照する。

投稿日・拒否日・決定日と30日の待期の判定日は、明示 `today` が無ければ UTC とする。`gate`・確定時の `gate_6b`・Check 453c の投稿日検査が同じ基準を使う。Check 453c は合成資料と固定時計による5場面×UTC/JSTの10条件も照合し、両入口の既定日付と明示 `today` の動作を確認する。実資料や正式な読みは実行しない。アーカイブの取得日には別の記録基準があり、この時計対照の対象には含めない。

届いたことは公開アーカイブで確かめてから marker を書く (送信控えでなく・ゲート 10)。投稿の文はオーナーが書く (B14)。30 日は助言 (Chestek 氏 2026-01-23) であって規則ではない。

拒否の道では、stub が通常の file として存在し `rounds/` の在庫表にも載ること、拒否と決定の日が判定日より未来でないこと、拒否以後の有効な `STAGE-6B-DECISION proceed` がちょうど 1 つあることを確かめる。複数の決定から最初の `proceed` だけを拾わない。確定前の `gate_6b` も同じ `rejection_problems` を使う。
拒否の道では、stub の file と在庫表への記載を、確定時の `gate_6b` と同じ関数で確かめる。
`OSI-APPROVAL-PLAN.md` §4 段 6b (3) に従い、`proceed` の後を空白で区切り、進む理由を書く。Check 453c の追加の 6 例では、理由の欠落・空白だけの理由・記入例のままの `…` と `<理由>`・`proceed-later` を止め、複数行の理由を通す。理由の中身の妥当性は判定しない。
複数の `STAGE-6B-DECISION` を先頭の一件だけで判断しない。過去の判断を記録する場合も、有効な marker は一つにする。
未来の日付・存在しない日付・未在庫の stub は、証拠が整ったこととして通さない。
投稿 marker の不正な日付・形も、例外で落ちたり黙って無視したりせず停止理由として返す。

出す版と、このリポジトリが適用している版 (root の `LICENSE` の SPDX tag・`_lib_applied_license` が読む) が違うとき、または一意に読めないときは `NOTE:` の 1 行を出す (2026-12-24・issue 13570)。終了コードは変えない —— 止める項目にするかは合議で決める。承認は特定の字に付くので、違う日に「使っているプロジェクトは 1 件」と書けば、承認を求める字については偽になる (`REVISION-PROTOCOL.md` §2 の 2026-12-23 の追記・register の B2)。

## Change impact

添付欄の行と実測値は `prepare_submission_attachment.py` の共通関数で確かめる。従来の欄の10例に、値の違う二組・同じ二組・不正な数と訂正値の併記・字下げした重複行・桁区切りの誤りの5例を加えた。提出日と Check 472p のどちらでも、正しい組が一つ見つかっただけでは通さない。

marker の形を変えたら `POSTED` / `REJECTED` の正規表現と Check 453c を同じ commit で直す。

`frozen_text_problems` の全文検証は、読み合わせ資料の `previous.txt` を準備する道具からも使う。提出用の本文と同じく、一意の完了した FREEZE-DATA 表・その表の一意の行と実物の bytes を照らしてから比較元を渡す。二重の表や未閉じの追記を無視して先頭の表だけを採用しない。正常・二重表・未閉じ表・重複行・説明だけの pin・本文変更を doctest で対照する。

## Audience-specific notes

- **統合**: 提出の日はこの道具が OK を出してから、オーナーへ文面の材料を渡す。
