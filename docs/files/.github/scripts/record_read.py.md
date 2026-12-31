---
file: .github/scripts/record_read.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/READ-THREADS.txt (census の「読んだ」の唯一の源) / LICENSES/AS-OF.md (「未読スレッドの残り」) / LICENSES/READ-THREADS-LOG.md (読了の記録)
---

# .github/scripts/record_read.py

## What

スレッドを読んだ記録を 4 か所へ 1 回で通す手回しの道具。

1. `READ-THREADS.txt` に「会話の始まりの日付<TAB>件名」の行を、日付の位置へ 1 行だけ差し込む。会話を読んだときだけで、`--no-thread` なら足さない。
2. `census_decision_statements.py threads --pin` を回し、候補・読了・残りの数を得る。
3. `AS-OF.md` の「未読スレッドの残り」のセルの日付・件数・「直近の 1 件」を入れ替える。
4. 前の「直近の 1 件」を `READ-THREADS-LOG.md` の先頭（今日の見出しの下）へ下ろす。

更新は一時ツリーで先に作る。読了を足した状態でcensusを `--pin` まで回し、正常終了と件数の和を確かめ、AS-OF・LOG・行数表をすべて更新できてから原本へ反映する。途中の失敗で読了だけ、候補だけを原本に残さない。`--dry-run` も同じ計画を実行し、追加後の件数を示すが原本には何も書かない。

`--log-only`（2026-11-15・2f の依頼）は、AS-OF の直近の 1 件を動かさず、LOG の今日の見出しの下に 1 項目を足す。読んだが新しい論点の無い会話を、まとめて 1 項目にする場合などに使う。件数は直す。候補の数が変わったときは、項目の末尾に「（候補は X → Y・今回の census による再集計）」を書き足す。写しの更新だけでも候補は増えるため、差の全てを今回の読了による増加とは説明しない。候補・読了・未読の数そのものは census の出力を保持する。

## Why

2f は読了のたびに同じ 4 段を手で書き、毎回同じ python を書き直していた（2026-11-15 の依頼）。Check 498 (h) は AS-OF の件数を READ-THREADS と THREAD-CANDIDATES から導出して照らすので、1 と 3 の食い違いは RED になる。この道具は 4 段を同じ実行の中で済ませる。

## How (usage)

```bash
DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/record_read.py \
  --start 2018-06-04 --subject "Some notes for license submitters" \
  --entry '"Some notes for license submitters"（`license-review` 2018-06）を `review-readings-2.md` §1.224 へ（…）'
```

`--self-test-population` は、一時 mbox と実 census / record の実行を使う5対照。未読の新候補が増えた場合の `--no-thread`・通常読了・`--log-only` と、母数不変を照合し、Check 489 が実行する。正式な読了・AS-OF・候補の記録や過去の説明は書き換えない。

## Constraints

- READ-THREADS への追加前に、取得済みアーカイブの会話が開始日と件名の key に一意に一致することを確認する。候補一覧に無いことを、候補外の会話を読んだ証拠とはしない。誤記・省略件名・異なる開始日では書込み前に停止する。`--no-thread` は会話を追加しないためこの照合を行わない。会話の存在は、実際に読んだことの証明ではない。
- `--self-test-target` は一時 mbox の実パーサと main を 7 条件で照らす。失敗時は記録ファイルを作らず、実際の読了も増やさない。

- `--date` は実在する `YYYY-MM-DD` で、実行日以前を要求する。会話を読了に加える場合は `--start` も実在する同形式の日付で、読了日より後には置けない。書込や census の前に拒否するので、不正日付で一部の記録だけを更新しない。
- 既定の読了日は従来どおり実行環境の当日。過去の読了日を明示する用途は残す。日付の整合だけを検査し、実際に全文を読んだという証明にはしない。
- `--self-test-dates` は実 record CLI / census / 行数同期を一時資料上で実行する19対照。実在しない日付・未来日・会話開始前・形式違いの拒否と、過去日・閏日・既定日・dry-run の正常経路を照合する。読了の範囲も、分・秒の一致、存在しない秒、写しより後、明示・省略で読了日より後の6例で確かめる。Check 489 が毎回実行し、実際の読了記録は操作しない。

- `--entry` は、AS-OF の一セルと LOG の一項目へそのまま書ける一行を渡す。空欄、改行、tab、ASCII 制御文字は読了一覧や候補を書き換える前に停止する。AS-OF へ入れる `|` は code span 内も `\|` として渡す。直前の backslash が偶数なら表区切りとして停止する。`--log-only` は AS-OF の entry を置き換えないため、LOG の普通の `|` を許す。
- 本文を黙って連結・切断・escape せず、入力の修正を求める。内容の真実性や実際に読んだ事実はこの形式検査では認定しない。表の規則は [GFM §4.10](https://github.github.com/gfm/#tables-extension-) を参照する。
- `_selftest_record_read_entry.py` は一時資料上の実 record/census/sync CLI を使い、受理・拒否、元の bytes と index の保持を対照する。正式な記録を作らない。

- census を回すので、アーカイブの写しが要る（Mac の `~/osi-archive-cache`）。
- READ-THREADS の既存の行は並べ直さない。全体を並べ直すと同じ日付の行の順が動き、試しの差分が 31 行になった。
- AS-OF のセルの形（「（直近の 1 件: …）。 **それより前の」）が変わったら止まる。
- 計画中に更新対象の原本が変わったら、その編集を保存して停止する。複数fileの反映中に処理可能な書込エラーが起きた場合は、反映済みfileを戻す。復旧にも失敗した場合はそのpathを明示する（プロセスの強制停止や電源断を含む一括の原子性は保証しない）。
- `--self-test` は10の一時fixtureで成功、dry-run、censusの異常終了、件数矛盾、AS-OF/LOG欠落、行数同期失敗、部分書込、同時編集、no-threadを検証する。Check 489から毎回実行し、実際の読了記録は増やさない。

## Change impact

- AS-OF のセルの文の形を変えるときは、この道具の正規表現も直す。

## Audience-specific notes

### For AI agents（次担当）

- 書いたあとに verify で Check 498 (h) を確かめる。

### For human engineers（新卒レベル）

「どのスレッドを読んだか」の記録を、4 つのファイルへ同時に書き込む道具。

### For third parties / auditors

件数は census の出力そのもので、手で数えていない。

過去の日付で記録するときは、最後に読んだ通の Date を UTC に直して `--through` に渡す。指定した会話の中で、分指定ならその分、秒指定ならその秒の通が必要。省略時に写しの最後の通が読了日（UTC）より後なら、後から届いた返信を読了済みにしないよう停止する。同じ分の通を分指定で区別することはできない。

2026-12-07: READ-THREADS の行に任意の 3 列目「どの通まで読んだか」（UTC の時刻）。record_read が書き（`--through`・省けば写しの最後の通）、読了の後に届いた通を読んだときは行の 3 列目だけを進める。census の threads は「読了の後に届いた通のある会話」と「3 列目の無い読了の行」を数え、ゲート 6c は前者が在れば止める（§1.522 の Apertus のスレッドの 5 通目が「読んだ」に隠れた型）。

- 2026-12-22: `entry_problem` が日付から書いた `--entry` を弾く（道具が「YYYY-MM-DD に 」を頭に付けるので、「2026-12-22 に 2026-12-22 に」と 2 重になった・PR 10799）。entry の自己検査に leading-date の事例を足した（20 / 20）。
