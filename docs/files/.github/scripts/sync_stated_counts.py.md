---
file: .github/scripts/sync_stated_counts.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/_lib_draft_counts.py (length_sites・場所の一覧の単一の出所) / .github/scripts/checks_license_self_reporting.py (Check 460 (x))
---

# .github/scripts/sync_stated_counts.py

## What

実測から導ける「書かれた数」を、手で直さずに書き直す手回しの道具。引数なしで回すと、実測と違う場所を出し、違いがあれば exit 1 で終わる。書き換えはしない。`--apply` を付けると書き換える。

いま書き換える場所は、草案の語数から導出する数である。

- 草案冒頭の "ACD-前版: N words, M clauses. This draft: N words, M clauses."
- CHANGELIST の「前版の N 語から +N 語」「1.0 の N 語から見ると M 語長い / 短い」「（束名、束名の N 束で +M）」と、英文の "N words from the title to *END OF TERMS* against 1.0's N, in M clauses against M"
- B3 の見出しのかっこ
- SUBMISSION-MATERIALS の長さの行（後半の「条文では N 語長いまま」を含む）

2026-11-15 に、ドシエの規模の数も足した（30 の依頼・`_lib_dossier.count_sites`）。不利な事実の件数（against の総括・REVIEWERS・READY-TO-SUBMIT・§4c）、errata の件数（against・REVIEWERS・READY-TO-SUBMIT・errata 冒頭の英語の数詞と閉じた番号の一覧）、worked entries の総数（REVIEWERS・QUESTION-INDEX）。不利な事実を 1 行足すたびに 6〜7 か所を手で直していた。これらは file 全体の位置で読む（Check 460 (e) と同じく、語の間の改行を越える）。書き換えたあとは `npm run status` で STATUS.md も作り直す。

同じ日に、runbook §9 の「追跡ファイル総数」の行の 5 つの数と実測日（2f の依頼・rounds/ に受領文を足すたびに手で +2 / +1 していた。`git ls-files` で数えるので、新しい file は `git add` してから回す）と、「1.0 から何が変わったか」の英文の errata の数と § ごとの件数（Check 498 (j)・30 の検証から）も足した。英文は `>` の引用で行をまたぐので、引用の語をつないで照らし、数の位置を元の file へ戻す。errata 冒頭の「閉じていない行を一覧の後で名指す句」（Check 460 (v)）は判断の文なので書き換えず、名指されていない番号を「手で足す」と出す。

## Why

1c は草案の語数が変わるたびに 7 か所を手で直していた。2026-11-15 には、同じ日に 263→281 の誤りと 597 の直し忘れが起きた。Check は「書かれた数と実測が違う」と言えるが、直すのは人だった。照合（Check 460 (x)）と書き換え（この道具）は、同じ場所の一覧 `_lib_draft_counts.length_sites` を読む。別々の正規表現を持つと食い違うからである。

## How (usage)

```bash
python3 .github/scripts/sync_stated_counts.py          # 違う場所を出す
python3 .github/scripts/sync_stated_counts.py --apply  # 書き換える
python3 .github/scripts/sync_stated_counts.py --self-test-inputs  # 一時資料で計数入力と書込み境界を対照
```

試作を採る commit で、草案を直したあとに `--apply` を回す。その後に Check 468 / 498 (k) でも照らし、判断の数（箇条の語数・束の表・CHANGELIST の主表）や長短の向きなど、自動では書き換えない箇所を確認する。

## Constraints

- CHANGELIST の語数内訳に同名の束がある場合や、文の束名が一意に対応しない場合は `length_sites` の診断で exit 2 とし、`--apply` でも書き込まない。完全一致を優先し、一意な省略は引き続き使える。表の分類を自動で決め直すものではない。

- AS-OF の件数を導出する前に、候補・読了の各2分冊が通常のfileとして揃うことを確かめる。欠落・読取不能・候補母数0・計数欄不明なら exit 2 とし、`--apply` も他の件数を含めて何も書かない。空の読了一覧は有効で、未読を候補の全数として数える。日付・件名の構文やcensus定義の指紋の検査、読んだという判断は別の検証である。
- `AGAINST_FILES` / `ERRATA_FILES` が宣言する不利な事実・errataの分冊も、同期の必須入力として全て読めることを先に確認する。分冊の欠落・空ファイルを実際の件数の減少にせず、どの出力先にも書く前に止める。分冊の各行の意味や閉鎖の判断をこの確認で変更しない。
- Check 489 から19対照を実行する。候補2本の一部読了・未読のみ・全読了と、不利な事実の2分冊の合計を実際の`count_sites`から正しく同期する。候補・読了・不利な事実・errataの各必須分冊の欠落、空の母数・空のregister、通常file以外・不正UTF-8・AS-OF欠落・計数欄不明では一時資料の全bytesを保つ。実資料の読了日・件数は変更しない。
- --apply だけを変更指定として受ける。未知の --dry-run / --check、略記、余分な位置引数は計測と書込みの前に exit 2 で拒否する。指定なしの比較と --apply の同期は維持する。

- 判断の数は書き換えない。束の表の各行と、草案冒頭の箇条の (+N words.) がそれに当たる。どの変更に何語かは人が決め、Check 468n が照らす。
- 外向きの行は「N.M 草案は」から、最初の日付つきの追記の手前までを読む。後ろは当時の記録なので書き換えない。「条文では N 語長いまま」だけは現在形の主張なので、行のどこでも書き換える。
- 数の書き方（3 桁区切り・符号・全角のマイナス）は元の書き方を保つ。
- errata の閉鎖を述べる英文は CHANGELIST の分冊も読む。確定済みの版より後に閉じた行があれば、Check 498 (j) と同じく、その版までに閉じた行と英文が未解決として名指す行から件数・節ごとの数を出す。後の版の閉鎖を過去の「1.1 to 1.3」の内訳へ足さない。

## Change impact

- 場所を足すときは `length_sites` に足す。Check 460 (x) も同じ一覧を読むので、照合も同時に広がる。
- 30 の依頼（不利な事実の件数）と 2f の依頼（runbook §9 の数）も、同じ形で場所の一覧に足す予定。

## Audience-specific notes

### For AI agents（次担当）

- 数を手で直す前に、この道具を回す。

### For human engineers（新卒レベル）

文書の中に書いた「草案は何語か」「GPL-3.0 より何語短いか」を、草案を数え直して自動で更新する道具。

### For third parties / auditors

書き換える数は、同じ場所を照らす Check 460 (x) / 468 / 498 (k) の照合の対象と同じである。
