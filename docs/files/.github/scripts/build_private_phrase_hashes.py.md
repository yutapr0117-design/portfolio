---
file: .github/scripts/build_private_phrase_hashes.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/rounds/README.md (例外節) / .github/scripts/private_phrase_hashes.txt (一覧) / .github/scripts/checks_license_references.py (Check 492)
---

# .github/scripts/build_private_phrase_hashes.py

## What

私信の本文を repo に書かず、8 語の連なりの hash を一覧へ足す手動の道具。Check 492 が使う関数も持つ。

## Why

第三者との private off-list correspondence は本文を公開しない。それでも逐語引用が分析の文書へ残り、手の掃引は mirror doc を直して元の script を見落とした（2026-11-07）。語が tree へ戻ったことを機械で止める。

## How

```sh
DOSSIER_ARCHIVE_CACHE=<cache> python3 .github/scripts/build_private_phrase_hashes.py <repo の外の本文>
```

公開の一次資料と今の tree に在る連なりは足さない。steward 本人の文と公開の通知の文を止めないためである。

公開の除外は原文ごとに8語のhashを作ってから合わせる。別々の原文の末尾と先頭を継いだ連なりを、
公開済みの逐語として扱わない。無改変保存の分冊は `load_sources()` が一つの原文へ戻すので、正当な分冊境界は跨げる。
`--self-test-sources` は合成資料の一時gitとcacheで登録を実行し、その後に全文をtreeへ戻して、Check 492 が使う
`read_hashes()` / `tree_hits()` で検出する。単一原文の公開文・既存treeの除外、複数原文とcacheの境界、既存hashの保持も対照する。

対象は Git が追跡する file。既知の7拡張子に加え、UTF-8で復号できNULを含まないfileも読む。`.mjs`・CSS・XML・無拡張子などを拡張子だけで落とさず、検出と登録時の公開文除外で同じ選択を使う。公開 `LICENSES/rounds/` は除外し、名前に `offlist` を含むstubは見る。hash一覧自身と未追跡fileは見ない。
対象は Git が追跡する file。既知の7拡張子に加え、UTF-8で復号できNULを含まないfileも読む。`.mjs`・CSS・XML・無拡張子などを拡張子だけで落とさず、検出と登録時の公開文除外で同じ選択を使う。`LICENSES/rounds/` の公開原文は除外し、名前に `offlist` を含むstubと、`is_inventory()` が識別するREADME・在庫の3分冊は見る。在庫表は我々の記録であり、引用した私信を公開原文として除外しない。hash一覧自身と未追跡fileは見ない。

一覧は生成時も Check 492 も同じ `read_hashes()` で読む。空行と行頭（字下げ可）のコメントを除き、各項目は6バイトの digest を表す12桁の16進数でなければならない。英大文字は小文字へ正規化し、重複・桁落ち・他の文字を検出したら一覧全体を不正とする。途中まで読めた一覧で検査や追記を続けない。誤りには行番号と理由だけを出し、入力項目を書き出さない。

## Constraints

- 保管済みhashの語分割は `_private_norm` に固定する。逐語引用の比較で数値の符号を保持する変更を、私信hashの入力へ持ち込まない。`+2` / `-2` / `2` の約物の折畳みと、従来の軟改行・`=XX`・挿入URLの扱いは既存キーの互換形式であり、一般の本文の復号規則ではない。作成と Check 492 の `tree_hits` は同じ `keys_of` を使う。
- 合成した旧キーを使う実 tree scan と builder CLI の18条件を Check 489 から検査する。正式なhash一覧や実私信は移行・再構成せず、実一覧の内容に符号つきの句があると主張しない。
- 明示した私信の入力は UTF-8 として全件読める場合だけ登録する。読取不能・復号不能なら入力の番号だけを stderr へ示し終了2、既存 hash 一覧を変更しない。UTF-16 等は手元で内容と文字コードを確認してから UTF-8 へ変換する。公開資料や tree 走査の置換復号は維持し、既存 hash の互換性は変えない。

- 本文は repo の外に置く。一覧と誤りの文に本文を出さない。
- 新しい私信が届いたら stub を置くときに回す。
- 語を入れ替えた要約は当たらない。見るのは 8 語が同じ順で続く逐語だけである。
- 追加対象のUTF-8・非NULという判別は、バイナリや他の符号化の中身まで読む保証ではない。既知7拡張子の置換復号は保持し、不正byteやNULの周辺にある従来の検出を弱めない。
- Check 492 は `_lib_private_scan_probe.py` の32対象・3登録対照も実行する。合成資料だけを一時Gitに作り、本文を戻り値・診断・hash一覧へ出さないことを確かめる。

- Check 492 は一覧の形式・読取失敗と100件未満を失敗にする。合成値15対照も同じ Check で実行する。形式が正しいことだけでは、項目の由来・網羅性や正当な12桁値への置換を判定できない。

## Change impact

`WIDTH` を変えると一覧の全件が無効になるので、本文から作り直す。

## Audience-specific notes

- **AI**: Check 492 が RED になったら、逐語を要約へ置き換える。一覧から hash を消して黙らせない。
- **監査人**: hash から本文は読めないが、推測した文の一致は確かめられる。
