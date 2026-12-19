---
file: .github/scripts/add_round.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-19
canonical-ref: LICENSES/rounds/README.md (置き方の規約) / .github/scripts/sync_stated_counts.py (runbook §9 の数を書き直す)
---

# .github/scripts/add_round.py

## What

公開アーカイブの月の写しから通を切り出し、`LICENSES/rounds/` に受領文を 1 ファイル置く一式を 1 回で行う手回しの道具。

1. 月の写し（`DOSSIER_ARCHIVE_CACHE`、既定 `~/osi-archive-cache`）を pipermail の区切り行で通に分ける。件名・差出人・Date・本文の決め手（`--needle`・引用と添付を除いた本文の部分一致）で通を選ぶ。
2. ヘッダ（Source / Retrieved / Messages / Senders / Position）と `----- begin verbatim -----` を書き、選んだ通をそのまま続ける。Retrieved の日付は月の写しの更新日時。
1. 月の写し（`DOSSIER_ARCHIVE_CACHE`、既定 `~/osi-archive-cache`）を pipermail の区切り行で通に分ける。件名・差出人・Date・本文の決め手（`--needle`・引用行を除いた本文の部分一致）で通を選ぶ。
2. ヘッダ（Source / Retrieved / Messages / Senders / Position）と `----- begin verbatim -----` を書き、選んだ通をそのまま続ける。Retrieved は全入力の月の写しの更新日（UTC）の単一日または最古..最新の範囲。Source-copy-mtimes-UTC に各ファイル名と UTC の更新日時を残す。先頭の月の更新日で他の月を代表させない。mtime は HTTP 取得日時を証明する記録ではない。 同じ行の「read」の日と mirror の last-updated も UTC の日で書く（2026-12-19 から。それまでは手元の日で、JST の 0〜9 時には 1 行の中で時刻帯が混ざり、UTC でまだ来ていない日を書いていた）。
2. ヘッダ（Source / Retrieved / Messages / Subject-filter / Selected-subjects / Senders / Position）と `----- begin verbatim -----` を書き、選んだ通をそのまま続ける。Messagesは件名条件に一致した通の母数と選んだ通の数、Subject-filterはliteral/regexと条件、Selected-subjectsは選んだ通の件名一覧（いずれもJSONの文字列/配列）を記録する。部分一致の先頭の題名と日付を、後で絞った通すべての会話の来歴として転記しない。Retrieved の日付は月の写しの更新日時。
3. 1,000 行を越えるなら止め、800 行を越えるなら警告する。
4. `docs/files/` の mirror の雛形を `--what` / `--why` で書く。
5. `rounds/INVENTORY-*.md` の年の帯に合う在庫表へ、日付の位置で 1 行差し込む。
6. 新しい 2 file を `git add` し、`sync_stated_counts.py --apply` でドシエの語数・件数を同期する。
5. `rounds/README.md` の在庫表に、日付の位置で 1 行差し込む。
6. 新しい写し・mirror と、行を追加した在庫表の分冊を `git add` し、`sync_stated_counts.py --apply` で runbook §9 の追跡ファイルの数を書き直す。

`--dry-run` は何も書かない。

`--sender` は MIME encoded-word の表示名を復号してから照合する。保存済みの curl の通の
`Christoph_R=C3=B6th` と Open Logistics の通の Q / B 符号化表示名は、そのままの文字列では
本人の名前に一致しなかった。照合にだけ `census_decision_statements.decode_sender` を使い、
記録へ保存する通のヘッダ・本文は変更しない。アドレスと平文名の部分一致も保つ。
`python3 .github/scripts/add_round.py --sender-self-test` は架空の差出人ヘッダだけでこの境界を確かめ、
Check 489 が毎回実行する（書込み・原典の取得は行わない）。

2026-11-15 の 2f の検証で 3 点を直した。

- `--subject` は文字どおりに照らす（空白の違いは無視）。正規表現として読んでいたので、"BSD + Patent" が 0 通で止まった。正規表現が要るときは `--subject-regex` を使う。
- `--date` は Date を日付として比べる。部分一致の "2 Sep 2015" は "12 Sep 2015" にも当たっていた。
- `--count N` で、選ばれた通の数が N でなければ止まり、候補を日付・差出人・本文の頭で並べる。同じ人・同じ日に 4 通ある会話（Rosen 氏 2016-01-21）で確かめた。

## Why

2f は受領文を 1 日に 15 回ほど手で置き、2 回ずれた（2026-11-15）。落とし穴は次の 6 つ。

- 件名の折り返し（"PPPL\n BSD-3"）で照合が外れた。
- Date の 1 桁の日は先頭が空白（" 2 Sep"）になる。
- 同じ人・同じ日に複数の通がある。
- 件名が MIME 符号化（=?utf-8?q?…）されている。
- 引用で長くなった通がある。
- 会話が月をまたぐ。

道具は、件名の折り返しをつなぎ、MIME を復号し、`[License-discuss]` と `Re:` を外してから照らす。Date は空白をつぶしてから照らし、`--needle` で 1 通に絞る。`--month` は複数指定できる。

ヘッダと `--needle` の照合だけは改行・空白を正規化する。字下げされた `>` の引用行も本人の決め手に使わない。保存する通は LF / CRLF、末尾の改行の有無と本数、UTF-8 で復号できない bytes を保つ。`python3 -m doctest .github/scripts/add_round.py` で CRLF の折り返しヘッダと字下げ引用の対照を実行できる。

`--needle` の照合には `census_decision_statements.own_text` と同じ抽出を使う。空白付きも含めた `>` / `|` の引用行を除き、Outlook の `-----Original Message-----` と MIME の `next part` 以降を照合しない。以前は行頭ぴったりの `>` しか除かず、引用された他人の文にだけ決め手がある通を `--count 1` で選べていた。CLI の 9 対照で、これら 4 形の偽選択を止め、本人の文・引用の後に書いた本人の文・通常の `>` の除外を保つことを確かめた。抽出は選択だけに使い、保存する通は引用・添付を含めたままにする。

## How (usage)

```bash
python3 .github/scripts/add_round.py --list license-review --month 2025-February \
  --subject "ModelGo Zero License" --sender Berkus --slug modelgo-zero-berkus \
  --position "Not addressed to us. Observed. The message is kept whole." \
  --what "…" --why "`ACD-1.0.review-readings.md` §1.N の一次資料として置く。" --row "**観測（…）**" --dry-run
```

## Constraints

受領文と mirror の両方が新規作成できることを、最初の書込み前に確認する。既存の mirror だけが残る場合も上書きしない。切れた symlink、ディレクトリを出力ファイルに使う形、親ディレクトリの欠落でも止まる。既存の注記と在庫を保持したまま、出力先を確認してから再実行する。`--output-self-test` はこれらの出力状態を一時ディレクトリで対照し、Check 489 から毎回実行する。

- 件名が途中で変わった同一会話もあるので、異なる件名を理由に通を除外しない。選ぶ条件・順序・母数は維持し、複数件名を1件名の会話と名乗らない。各通の日付・件名・References等は保存する原文のヘッダで確認する。`--selection-self-test` はこの来歴表示の合成対照を実行する。
通の封筒行は `_lib_mbox_envelope.ENVELOPE` で照らし、通常アドレスと Mailman の `at` 形式、混在・時差・水平空白・CRLFで選択対象が欠けないようにする。これは境界を見つけるだけで、選ぶ件名・差出人・日付・本文の条件や保存bytesを正規化しない。`read_messages` が返す各通は元のbyte列と照合する。
`--row` は在庫表の1セルに入る。セル内の `|` は `\|` と書き、改行は含めない。不正な行は下見で停止し、受領文・mirror・在庫を書き始めない。`--dry-run` も同じ条件を確かめる。

- 複数の通を保存するとき、最後以外の選択通は LF で終わっている必要がある。無ければ次の From 区切りが本文へ連結されるので、dry-run を含めて保存前に対象の通番号・Date を示して止まる。原本へ LF を足さず、別ファイルとして保存する。最後の通だけ、または 1 通だけの場合は、末尾の改行が無くても原本のまま保存できる。
- Check 489 の `_selftest_round_boundary.py` は合成の実 CLI 15 条件で、通数、原本 byte 列、拒否時の出力と index の不変を照合する。正式な資料の読了や取得は行わない。

- 通は丸ごと置く（`kept whole`）。引用も末尾の空白も切り詰めない。選んだ通の byte 列をそのまま連ねて保存する。既存の受領文は書き換えない（2026-11-15 の時点で、既存 61 件の約半数は末尾の長い引用を切り詰めて置いていた。道具が置く通と形が違うのはそのため）。
- `--self-test` は一時gitで写し・mirror・在庫行が同じindexに入り、無関係な変更をstageせず、dry-runが保存しないことを確認する。外部取得なしで Check 489 でも実行する。
- `--self-test` は一時gitで写し・mirror・在庫行が同じindexに入り、他ファイルの無関係な変更をstageせず、dry-runが保存しないことを確認する。外部取得なしで Check 489 でも実行する。

- `--self-test-source-dates` は一時ファイルの更新日時を 5 条件で照らす。複数月・指定順の逆転・UTC の日境界を含み、アーカイブの取得や正式な受領文の保存はしない。
受領文・mirror・在庫を書いた後の `sync_stated_counts.py --apply` が失敗したら終了コード1で止め、完了とは表示しない。途中の成果物を残してそのパスを案内するので、`git diff` / `git diff --cached` を確認し、同期を直してから verify する。Check 489 は一時gitと実際の子プロセスで成功・同期exit7・dry-runの3対照を確認する。

- 通は丸ごと置く（`kept whole`）。引用を切り詰めない。既存の受領文の約半数は、末尾の長い引用を切り詰めて置いている。道具が切り出す通は、末尾の空白を除けば月の写しの通と同じである（既存 61 件のうち、通が丸ごとの 30 件で照合した）。
- 置く先が既に在れば止まる。上書きしない。
- 引用の印が無い文の帰属までは機械では決めない。選んだ通と前後の文脈を読んで出典にする。
- 引用で 1,000 行を越える通は、置かずにアーカイブの月を引く（rounds/README 規則 6）。その判断は人が行う。

## Change impact

- `rounds/INVENTORY-*.md` の在庫表の行の形（`| YYYY-MM | \`list\` | … | \`file\` |`）を変えると、差し込みの位置がずれる。

## Audience-specific notes

### For AI agents（次担当）

- 置いたあとに、引く節（`review-readings.md` など）へ § と逐語を書き、verify を回す。

### For human engineers（新卒レベル）

メーリングリストの過去ログから特定のメールを抜き出して、記録用のフォルダに決まった形で保存する道具。

### For third parties / auditors

`----- begin verbatim -----` より下は、元のアーカイブの月の写しの通と同じ byte 列である。

**2026-12-01・月の入力の一意性:** 同じ `--month` を複数回渡すと、同一キャッシュの通が重複して保存され、件名一致の母数と選択通数も膨らむため、キャッシュの読取り・保存の前に exit 2 で拒否する。`--count` や `--dry-run` の有無に依らず同じ規則で、異なる月の指定順と原文bytesは保つ。異なる月にある同じ本文や Message-ID の通を、この検査で一つにまとめることはしない。`--month-self-test` を Check 489 から実行する。

**2026-12-01・空の選択条件:** `--subject` / `--subject-regex` / `--sender` / `--needle` に空文字または空白だけの値を渡すと、引数解析で終了2となり、写しの読取りや保存へ進まない。空条件を常に一致する条件として扱わず、有効な sender/needle に空の追加条件を混ぜて全通へ広がる形も止める。省略した任意条件は従来どおりで、非空の値は書き換えない。全件を件名の正規表現で明示する `--subject-regex ".*"` も保持する。`--selector-self-test` を Check 489 から実行する。
