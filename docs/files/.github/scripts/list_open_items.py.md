---
file: .github/scripts/list_open_items.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.against.md / LICENSES/ACD-1.0.against-2.md / LICENSES/ACD-1.0.errata.md / LICENSES/ACD-OSI-BOTTLENECKS.md / .github/scripts/prepare_version_freeze.py
---

# .github/scripts/list_open_items.py

## What

ACD の OSI 承認に向けて「開いている項目」をドシエ全体から 1 つの一覧に集める。register の CLOSED / TRADE でない行（我々が手を
打てる TEXT・DOSSIER・OPEN・UNTRIAGED と、外部に依る EXTERNAL を分ける）、閉じていない errata、決着していない B、確定のゲート
（gate_6b・gate_6c）の満たしていない条件、AS-OF の答えていない問い、合成の文書（READINGS-SYNTHESIS.md）§6 の残り、合否の基準を書いてまだ満たしていない register の行、オーナーにしかできない行為の表、法律家と実務家への問い、候補（SELF-AUDIT の 🔴 と先に登録した反例・閉じたかは読んで確かめる）、`--advisory` で consistency の ADVISORY の警告（30 と 1c の依頼で足した）。担当の候補の列つき。

## Why

2026-11-16 のオーナーの依頼「ACD の OSI 承認に向けての全ての改善項目を洗い出し尽くした上で行い続けて」。開いている項目は文書ごとに
散らばり、人が拾うと漏れるので、拾い方を 1 つの道具に置き、5 人で分ける一覧にする。

## How

どれも現物から導く（件数を宣言しない）。register の状態は Check 474 と同じトークン、errata は prepare_version_freeze.errata_closures、
ゲートは同じ道具の gate_6b / gate_6c を呼ぶ。

試作の見出しが「反例待ち」でも、同じ節に回答ラベル（`反例（…）`、`反例の結果` と担当つきの形、
`反例の N 巡目（…）`）があれば、見出しの印を直す項目として出す。「反例の担当へ」「反例の担当に当ててほしい点」
「反例の種」は回答を名乗らないので、依頼だけの節は反例待ちに残す。同じ行に追記された回答ラベルも読む。
`--self-test-trials` は一時の冊で依頼・回答・併記・別の節を対照し、Check 489 が実行する。

`--advisory` は一覧を出す前に consistency の完了を確認する。`errata_faces.checked_output()` と共通の
終了コード・合否報告・申告件数と末尾 annotation の照合を使い、起動失敗や途中終了を「ADVISORY なし」にしない。
確認できなければ stderr に STOP を出して exit 2、一覧も出さない。正常に完了した不合格の検査からも、
末尾の `::warning::` を拾う。`--advisory` を付けなければ検査を起動しない。

## Constraints

B の英語の表は、状態欄の先頭が終結ラベル `Decided` / `Checked and kept` の行だけを閉じたものとして除く。未解決・再開した行の引用や過去の説明に同じ語が出ても閉鎖へ数えず、`Decidedly` のような部分語もラベルとしない。既存の B6 / B9 の終結ラベルはそのまま扱う。

- **載るのはドシエが自分で「開いている」と書いた項目と道具が数えられる欠けだけ**で、誰も書いていない欠陥は載らない。洗い出しの残りは、
  読み・反例・模擬委員会が見つける。担当の候補は目安。担当の候補は役の名（本文・ドシエ・統合・採掘・機械層）で出す。内部の記録はセッションの名で書かれているので、表に出す所で担当の欄だけを読み替える（セッションの名はセッションが替わるたびに古くなる・2026-11-27）。
- 反例の回答ラベルの有無は、反例の解決・正しさ・採否を判定しない。回答に反例が残っていても、回答の存在は記録済みである。
  新しい回答ラベルを導入する場合は読み方と対照を合わせる。

## Change impact

- register の状態の語彙（Check 474）や B の表の列を変えたら、ここの読み方も合わせる。
- 試作の依頼を回答と取り違えると、未回答が「印が古い」として本文担当だけへ回る。依頼のみは反例担当との待ち項目を保つ。
- consistency の報告の形を変えたら、`errata_faces` の完了確認とあわせて、無警告・警告付き・不合格で完了した
  対照、および未完了で一覧が出ない対照を確認する。

## Audience-specific notes

- **AI / 後任**: 一覧の数を外向きの文書に書き写さない（すぐ古くなる）。必要なら道具の名と日付を添えて引く。
