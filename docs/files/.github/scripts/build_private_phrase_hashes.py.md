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

一覧は生成時も Check 492 も同じ `read_hashes()` で読む。空行と行頭（字下げ可）のコメントを除き、各項目は6バイトの digest を表す12桁の16進数でなければならない。英大文字は小文字へ正規化し、重複・桁落ち・他の文字を検出したら一覧全体を不正とする。途中まで読めた一覧で検査や追記を続けない。誤りには行番号と理由だけを出し、入力項目を書き出さない。

## Constraints

- 本文は repo の外に置く。一覧と誤りの文に本文を出さない。
- 新しい私信が届いたら stub を置くときに回す。
- 語を入れ替えた要約は当たらない。見るのは 8 語が同じ順で続く逐語だけである。
- Check 492 は一覧の形式・読取失敗と100件未満を失敗にする。合成値15対照も同じ Check で実行する。形式が正しいことだけでは、項目の由来・網羅性や正当な12桁値への置換を判定できない。

## Change impact

`WIDTH` を変えると一覧の全件が無効になるので、本文から作り直す。

## Audience-specific notes

- **AI**: Check 492 が RED になったら、逐語を要約へ置き換える。一覧から hash を消して黙らせない。
- **監査人**: hash から本文は読めないが、推測した文の一致は確かめられる。
