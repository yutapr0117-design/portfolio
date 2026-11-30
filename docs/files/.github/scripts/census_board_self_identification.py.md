---
file: .github/scripts/census_board_self_identification.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/census_decision_statements.py / LICENSES/rounds/2026-09-13-osi-board-meeting-minutes-2025-06-to-2026-06.txt
---

# .github/scripts/census_board_self_identification.py

## What

公開アーカイブの写し（`~/osi-archive-cache`）から、送り手自身が OSI の理事・役員であると述べた行を、送り手×月で数える手で回す道具。
役名の行ごとの通数を示す。同じ通の同じ帯に同じ行が何度出ても 1 通と数え、異なる通は別々に数える。行は空白を揃えた全文で区別して表示し、同じ 120 字の書き出しで別の行を束ねない。

## Why

ドシエの「当時の理事」「当時の会長」の根拠は、repo では 2025-06〜2026-06 の議事録の名簿だけで、それより前の文は根拠を持てなかった。理事会ページの過去の写しは取得の経路で拒否された（2026-11-27）。本人の通（月の file と行）を根拠として指せるようにする。初回の全数で、ドシエが 2008-07 に「理事」と書いた人が、前後の 14 通で "OSI Board Observer" と署名していたことが分かった。

## How (usage)

`DOSSIER_ARCHIVE_CACHE=<dir> python3 .github/scripts/census_board_self_identification.py [<名の正規表現>]`

`python3 .github/scripts/census_board_self_identification.py --count-self-test` は架空の通だけで計算を照合する（Check 489）。

`python3 .github/scripts/census_board_self_identification.py --self-test-inputs` は、一時cacheと実CLIで正常な抽出・役の行0件・名前の不一致と入力の欠落・不正を12条件で対照する。実在のcacheや役職の記録を変更しない。

`python3 -m doctest .github/scripts/census_board_self_identification.py`

`python3 .github/scripts/census_board_self_identification.py --self-test` は、架空の送り手と一時cacheで本人・引用・転送を照らす28対照（元の15対照を含む）を実行する。うち8対照は `census_decision_statements.rules()` の実JSON出力まで確認する。実在の在任判定をCIの合否にはしない。

## Constraints

月次の通の境界は `_lib_mbox_envelope.ENVELOPE` の形を使う。通常アドレスと Mailman の `at` 形式が混在しても、後続の通の役の文を先行する差出人へまとめない。従来の区切り直前のLFを除く動作を保ち、末尾12行の署名帯の分け方は変えない。CIで照らすのは合成の通の境界で、実在の役の件数や在任を判定する検査ではない。

- **在任の下限の根拠だけ。否定の根拠にしない**（名乗らない月も在任でありうる）。署名は自己申告で正式な記録ではない。
- body の行の多くは理事会への言及で、自己申告ではない。読んで選ぶ。
- 実アーカイブの集計や役の在否は CI の判定に使わない（否定の根拠にできない）。CI で見るのは、合成資料による通数・行の同一性・月の範囲の計算だけ。
- 一つの通が複数の役名行や帯に現れることがある。出力行の通数の和は総通数ではなく、再収録された同一メールを識別する集計でもない。
- 対象月が1件も無い場合、月次取得物にmboxの開始が無い場合、通にヘッダと本文の境界が無い場合は、一覧を出す前に終了2で止める。空・HTML・ヘッダと本文の境界を失った通を正常な0件にしない。通が読めて役の行が無い場合や名前のフィルタに当たらない場合は正常な終了0のまま。
- 実アーカイブの役の件数はCIのCheckにしない（否定の根拠にできないので RED の基準にならない）。Check 489 には入力と終了状態の合成対照だけを接続する。取得物の完全性や役の名乗りの真偽を証明する検査ではない。
- 送り手は最初のヘッダブロックだけから読み、折り返しと MIME 表示名を復号する。pipermail の `(Name)`、RFC の `Name <address>`、名前のない宛名を保ち、本文の引用にある `From:` を本人の名として使わない。
- 本人の行の切り分けは `census_decision_statements.own_text` と共通にする。字下げを含む `>` / `|` 引用、`wrote:` の帰属行、Outlook の Original Message または引用ヘッダブロック以後を除く。通常の引用行の後の本人の返信・署名は残す。添付境界も除く。
- 送り手は最初のヘッダブロックだけから読み、折り返しを読み、アドレスの構文から表示名を取り出した後に MIME を復号する。符号化された comma や括弧をアドレスの構文として再解釈しない。pipermail の `(Name)`、RFC の `Name <address>`、名前のない宛名を保ち、本文の引用にある `From:` を本人の名として使わない。
- 本人の行の切り分けは `census_decision_statements.own_text` と共通にする。字下げを含む `>` / `|` 引用、`wrote:` の帰属行、Original Message / Forwarded message / Begin forwarded message の明示的な転送区切り、または引用ヘッダブロック以後を除く。明示的転送は To 欄がなくても除く。通常の引用行の後の本人の返信・署名は残す。添付境界も除く。未知の転送書式まで完全に識別する保証ではなく、候補行の意味は人が確認する。
- CI に入れない・Check にしない（否定の根拠にできないので RED の基準にならない）。

## Change impact

- 出力は判断の材料。ドシエの役の文を直すのは、その file の担当（readings は採掘、register はドシエ）。
- この計算の対照は実 corpus の過大集計を立証しない。既存資料の在任範囲や通数は再測定せず変更しない。
- 2026-11-30 の修正は送り手と本人の行の対応を保つためのもの。過去の役職判断、集計値、DECIDERS の人名一覧は更新していない。

## Audience-specific notes

### For AI agents（次担当）

- "wrote:" で本文を切らない（行間に答える形では署名が引用の後ろに来る）。

### For human engineers（新卒レベル）

メールの署名に書かれた肩書きを集めて、その人がいつ理事などを名乗っていたかを一覧にする道具。

### For third parties / auditors

肩書きは本人の申告で、OSI の公式の名簿ではない。
