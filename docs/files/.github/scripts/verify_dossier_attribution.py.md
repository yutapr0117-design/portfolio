---
file: .github/scripts/verify_dossier_attribution.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/verify_dossier_quotations.py (入口 —— --attribution / --drafts はこちらから呼ぶ)
---

# .github/scripts/verify_dossier_attribution.py

## What

`verify_dossier_quotations.py` の 2 つの枝の本体: **--attribution**（逐語を含む通の差出人と年を、ドシエが帰属させた人名と年に当てる —— 役が述べる形・宛先の形・引用の直後の名と日付・括弧の脇の年を読み分ける）と、**--drafts**（「N.M draft as adopted on <日付>」の印つきの引用を、その日の草案の全部の版に当てる・議題 43 の例外 (1)）。

## Why

`verify_dossier_quotations.py` が 936 行で行の advisory（900・Check 52）を越えた（2026-11-30）。今日伸びたのはこの 2 つの枝なので、本文を 1 字も変えずにここへ移した。分ける前と後で、2 つの枝の出力は 1 byte も違わない（手元で両方を回して比べた）。

## How (usage)

独立行の `>>…<<` にある本人の注記は、共通の `own_text()` が転送・添付で止まる前のものだけ回収する。`> >>…<<` や三重の引用符は返信者の注記として復活させない。段落内の折り返しと注記の後の転送は区別する。

```bash
DOSSIER_ARCHIVE_CACHE=~/osi-archive-cache python3 .github/scripts/verify_dossier_quotations.py --attribution
python3 .github/scripts/verify_dossier_quotations.py --drafts      # 履歴のある clone で（浅い clone では数だけ出して 2）
python3 .github/scripts/verify_dossier_attribution.py --self-test-attribution  # 合成の通と表・本文による41対照
```

実資料を読む入口は `verify_dossier_quotations.py` で、`prepare_version_freeze.py --report` も入口の `drafts` を呼ぶ。この module の直接実行は合成入力の自己検査だけを行う。

## Constraints

- `verify_dossier_quotations.py` の norm・paragraph_quotes・quote_occurrences・load_sources ほかを import する（入口の側は、この module を関数の中で遅れて読むので循環しない）。
- 日付・commit の指定は各引用の実際の位置から読む。同じ文の最初の出現へ戻らず、行またぎも位置を保持する。版は N.M として読み、1.10 や別の主版も黙って対象外にしない。
- 不正・未来の採用日、git の失敗や読めない履歴は「照合できない」と exit 2 で停止する。その日の窓の前には草案がまだ無い場合と、存在する file の取得失敗を分ける。
- 帰属は引用の出現ごとに照合する。同じ人の同じ語でも、別の箇所で示した年を省略しない。表示の行番号と人名・年の前後関係は、その出現の位置から求める。
MIME宣言のある取得本文は`decoded_mail_body`で復号してから本人の文と引用行を分ける。否定語の`=XX`を空白へ消したり、符号化した引用行の`=3E`を本人の文として拾ったりしない。MIME宣言の無いliteralはそのまま扱う。

- `verify_dossier_quotations.py` の norm・paragraph_quotes・load_sources ほかを import する（入口の側は、この module を関数の中で遅れて読むので循環しない）。
- 日付・commit の指定は各引用の実際の位置から読む。同じ文の最初の出現へ戻らず、行またぎも位置を保持する。版は N.M として読み、1.10 や別の主版も黙って対象外にしない。
- 不正・未来の採用日、git の失敗や読めない履歴は「照合できない」と exit 2 で停止する。その日の窓の前には草案がまだ無い場合と、存在する file の取得失敗を分ける。
- 帰属の人名は差出人の完全な名前の語に照らす。`Smith` を `Smithson` や `Smith-Jones` の一部として一致させない。表示名があればそれを優先し、無ければ mailbox の local part までを照らす。ドメイン名を発言者の姓にしない。
- 表の「誰が」セルに複数人と別々の年がある場合、同じ候補の人名と年を一通が満たすことが必要。人名と年を別々の集合にして交差させない。役職・訂正などの括弧書きの人名や年は発言者・発言年にしない。日付だけの括弧、両名で共有した日付、同一人の複数日付は照らせる。
- 候補が複数あるときは一組の一致を求める。セル全体に年を述べていなければ人名だけを照らす。年が在るのに候補へ結び付けられない場合や、注記の年しか読めない場合は「年の対応未確認」を残し、年なしとして一致にしない。`（2024年）`、括弧内の複数日付、`氏、2024年`、日本語の年月日も年の条件として保つ。これは表記との照合であり、同姓の人物の同一性や引用の解釈を確定するものではない。

## Change impact

帰属と日付の草案の照合の判定が変わる。実資料の帰属照合は CI では回さず、Check 489 は合成入力41対照だけを回す（--drafts は確定の予行の --report の末で回る）。
帰属と日付の草案の照合の判定が変わる。実履歴の --drafts は確定の予行の --report の末で回る。Check 489 の `_lib_dossier.py --self-test-draft-quotes` は、一時 git の草案を日付・commit で名指す26対照も同じ `drafts` consumer へ通す。正式な読み・取得・資料の検証実績とは数えない。

履歴の引用も `_lib_dossier._draft_quote_present` へ正規化した全断片を渡す。1語・2語の条件を捨てず、空の断片一覧を成功にしない。順序と各出現を保持し、日付指定で状態ヘッダを除く範囲と、commit 指定でファイル全体を引用できる範囲は従来のまま。

## Audience-specific notes

- **新卒**: 帰属の照合の結果の区分（「人名が違う」「年が違う」ほか）は、ここの読み分けで決まる。
- **監査人**: 区分ごとの件数は出力の 1 行目に出る。
- **エンジニア**: 読み分けを足したら、前と後の出力の差（消えた行・出た行）を必ず比べる（2026-11-29 の直しの記録の型）。

## Touch points

`LICENSES/*.md` と通の写し（cache）を読むだけで、書き換えない。

## Related

- `.github/scripts/verify_dossier_quotations.py`
- `.github/scripts/prepare_version_freeze.py`（`--report` の末で `--drafts`）

- 2026-12-23（機械層・道具の遅さ）: `--drafts` は、履歴の file を 1 本の `git cat-file --batch` の子プロセス（`_HistoricalFiles`）で読む。前は file ごとに `git ls-tree` と `git show` の 2 本を起こしていた（`prepare_version_freeze.py --report 1.6` で 328 本・道具の時間の 3/4）。分け方は前と同じで、commit を読めない（無い・短い sha が曖昧）のは止め（2）、commit に file が無いのは「無い」（1）。中身は `subprocess.run(text=True)` と同じ既定の文字コードと改行の読みで返す。同じ定義が 2 度書かれていた `_history` と `_historical_file` は 1 つにした（後の定義が前を黙って上書きしていた）。旧と新で `--report 1.6` の出力（stdout と stderr）が byte で同じことを確かめ、時間は 8.3 → 2.2 秒になった。`--rehearsal` は `drafts` を呼ばない。使い捨ての worktree 2 つで回すと出力は byte で同じで、木の差は走らせた時刻（generated_at と binary の日付の欄）とそこから導く digest だけが違った。自己検査に 2 件（file absent at commit → 1、unknown commit → 2）を足し、それぞれを外す mutation を登録した。浅い clone（CI）では `--drafts` が履歴の前に止まるので、CI の 489 の時間は変わらない。速くなるのは、手元の 489 と確定の日の `--report`。
