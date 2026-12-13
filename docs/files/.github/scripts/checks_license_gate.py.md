---
file: .github/scripts/checks_license_gate.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-13
canonical-ref: LICENSES/ACD-1.5-CHANGELIST-3.md (合議の記録・議題 29) / LICENSES/ACD-1.5-CHANGELIST-3.md (合議の記録・議題 31) / docs/architecture/check-repository-consistency-map.md (504) / docs/architecture/check-repository-consistency-map-2.md (509)
---

# .github/scripts/checks_license_gate.py

## What

出す版を替える前の最後の門（`LICENSES/ACD-<版>-GATE.md`）の固定が保たれていることを守る Check 504 と、本文に語を足す試作の節が「詰め直し」の段を持つことを守る Check 509（2026-12-13）を持つ split module。

## Why

議題 29 の丁 = 門を次の読みの前に固定し、7 日置き、未使用の読み手 2 体で 1 回だけ読む。動かしたのに数え直さない形・結果の後に固定し直す形・門の文を薄めた形を止める。

Check 509 は、1.5 → 1.6 草案の +2,157 語の約 9 割が、法の隙を閉じるたびに既存の文へ語を継ぎ足して詰め直さなかった分だったことへのオーナーの戒め（「杜撰な改善の結果やん」）を機械の床にする。T356 以降の試作の節に `**詰め直し` で始まる段が無ければ名指す（ADVISORY・BLOCKING へ上げるのは議題 116 の決定の後）。段の中身の正しさは見ない —— 中身が空の段でも通る。材料は Claude Duet の #8858。

## How (usage)

```bash
python3 .github/scripts/moved_clauses.py --pin          # 現行の条件で許可された読前の再固定だけ
python3 .github/scripts/check_repository_consistency.py # Check 504
```

Check 504bは一時git履歴の6ケースも検証する。正常な完全履歴、author日付の逆転、削除された過去の結果、git失敗、記録のない本文、浅いcloneを区別し、履歴を取れない状態を固定期間の検証成功にしない。

504b は HIGH の条件に加え、EFFECT-DIFF の移動診断を一時領域の 12 対照で検証する。最後の門が無い版の再読案内は保ち、門が在る版では結果の前後とも旧手順を再読の許可として返さない。結果後の本文移動は、その門で確定を続けられないと案内する。変更なしの対照も置き、実物の門や印には書き込まない。

## Constraints

確定ツールが呼ぶ consistency についても、合成の子 process 結果で失敗の伝播を確かめる。予定された RED は許し、未完了の出力は成功にしない。

Check 504b は確定CLIの実 `main()` へ11種類の日付を渡し、不正な入力がrepository処理へ到達する前に終了2となること、有効な通常日・閏日がその処理へ届くことも確かめる。正式な門や版の確定は実行しない。

Check 504b は、予行の呼出元とコピー先で草案版・適用版が異なる合成treeも通す。確定後の付録と適用履歴の検証は、確定前のコピー先から読んだ版を使う。実際の草案や固定の読みは扱わない。

504b は確定予行の時計も対照する。最小の合成 tree で、UTC より早い/遅いタイムゾーン、UTC の対照、UTC の日境界をまたぐ時計の 4 条件を実行する。確定の子プロセスの日付と、日付つき履歴の検出が同じ開始時の UTC 日によることを確認する。子の環境も UTC に揃い、元の環境の設定が保たれることを対照する。

Check 504b は報告の証拠の11対照も実行する。非空のrepo内ファイルを通し、空白・欠落・ディレクトリ・読めないテキスト・repo外へのpath/symlinkを拒否する。絶対パスでも解決先がrepo内なら通す。実際の読みは開始しない。

Check 504b は確定の予行の doctest も実行する。終了コードと最終集計が食い違う状態や途中終了を成功と扱わないことを、毎回のCIで確認する（#5033 の回帰導線を #5078 の実装へ統合）。

Check 504bは候補commitの8対照も一時Gitで実行する。正常/短縮commit・ヘッダ/空白だけの変更を通し、別候補・存在しないcommit・当該版の本文が無いcommit・記録後の本文変更を拒否する。実在のEFFECT-DIFFや読みの結果は変更しない。

Check 504b は `prepare_gate_reading.reading_history_selftest_errors()` も実行する。未使用の正常な門は通り、結果を履歴に残して削除した門、固定後に本文を変えて戻した門、履歴関数が取得失敗した門は資料作成前に止まることを、一時gitリポジトリで確認する。
Check 504b は `prepare_gate_reading.reading_history_selftest_errors()` も実行する。未使用の正常な門は通り、結果を履歴に残して削除した門、固定後に本文を変えて戻した門、履歴関数が取得失敗した門は資料作成前に止まることを、一時gitリポジトリで確認する。実際のdepth=1 cloneと、Gitの実行失敗・履歴値の不正も含む7対照で、完全な履歴を確認できない状態を未使用としない。

Check 504b は `_lib_gate_output_probe.output_location_selftest()` の18対照も実行する。実 Git の一時 repository・linked worktree・bare repository と、合成本文の実出力を使い、別 checkout 内を外部の資料置場として許さない。正常な外部出力では3ファイルと比較元の bytes を保持する。
境界11対照はGATE-TEXT / GATE-PROMPTの開閉を検査と再固定へ渡す。完成した1組に続く未閉鎖の別組を無視せず、異常な境界では固定印を書き換えない。実在の門・結果・正式な読みは変更しない。

- Check 504b は high の対応に加え、架空の固定印13対照と一時 git の履歴11対照、門/指示4対照を実行する。古い branch の後日の採用、merge 前に戻した本文、見出しだけの変更も比べる。門の文/指示文を変更して戻した採用履歴は拒否し、固定内容が不変の履歴と区切りの外の説明追記だけは許容する。固定対象を使う正式な独立読みではない。
逐語の付録を事前の草案ヘッダの全文と照らす対照も実行する。箇条が一つでも残れば成功する旧判定を使わず、変更の脱落・語の変更・字下げの変化・付録の重複を検出する。

- 門の文は 8 つの句（結果を見た後に選んだ門・落ちたら・1.4 のまま・3 つ目の門は作らない・1 回だけ・PARTLY LISTED・全員一致・別の agent）を持つ。
- 印（GATE-PIN）と結果（GATE-RESULT）は 1 個ずつ。結果が在れば数え直せない。
- Check 504b は比較元の準備も一時データ 13 例で照合する。CHANGES が固定した比較元と SUBMISSION-TARGET が一致し、比較元の全文が FREEZE-DATA に合うことを要求し、欠けた marker から 1.0 へ戻らない。

## Change impact

固定対象と印の不一致を直す前に、現行の門と合議がその変更を許すかを確認する。印の更新は、結果後の本文変更や再読を許可しない。確定の道具は、日数が残る・結果が無い・落ちた・履歴が動いた、のどれかで止まる。

## Audience-specific notes

- **新卒**: 門は GATE.md が在る版だけで働く。
- **監査人**: 数え直しは差分に必ず出る。印の since だけを昔へ書き換える形は、確定の道具が git の履歴で見る。
- **エンジニア**: 日付は UTC。履歴は author の日で見る（rebase merge は committer の日を替える）。

## Touch points

`LICENSES/ACD-*-GATE.md`・`LICENSES/ACD-*-DRAFT.txt`・`LICENSES/CHANGES-ACD-*.txt`。

## Related

- `.github/scripts/moved_clauses.py`
- `.github/scripts/prepare_version_freeze.py`
