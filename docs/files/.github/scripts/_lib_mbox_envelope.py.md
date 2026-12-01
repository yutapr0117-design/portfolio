---
file: .github/scripts/_lib_mbox_envelope.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/census_decision_statements.py / .github/scripts/find_quote_retractions.py / .github/scripts/census_board_self_identification.py / .github/scripts/add_round.py
---

# .github/scripts/_lib_mbox_envelope.py

## What

保存済み月次mboxの封筒行を見つける共通の形。

## Why

保存側の形式検査が受理する通常アドレスの封筒を、複数の読取側が `at` 形式に限定していた。通を落とすだけでなく、後続の本文を先行する差出人へ混ぜる経路があった。

## How

`ENVELOPE` は行頭の From、通常のmailboxまたはMailmanのat表記、曜日・月・日・時刻・省略可能な時差・年を照らす。文字列の位置だけを返し、入力を書き換えない。受理形は既存PR #5896 の保存前validatorの封筒式と同じで、同PRの保存ガードを再実装・件数加算するものではない。

## Constraints

- 封筒の数字・曜日・月はbytes validatorと同じASCII照合を使い、似たUnicode字形で区切らない。
- ヘッダ・本文の妥当性や取得物の完全性・真正性は呼出側の別の検査で扱う。
- 引用された `>From` と字下げした From、日付の形でない散文は区切らない。
- producerが本文の From 行をescapeしたmboxを対象とする。未escapeの本文が正規の封筒と同形なら、形式だけでは境界か本文かを判別できない。
- 日時の暦上の正しさや差出人の権限を、この形だけで認定しない。

## Change impact

5つの読取入口が同じ封筒式を使う。保存されたroundsの通の照合も含む。censusから呼ばれる会話読取や帰属照合も同じ境界を受け取る。正式な一覧・読了・過去の測定結果は更新しない。

## Audience-specific notes

- AI agents: 合成の対照を正式な取得・読了・在任の記録にしない。
- Human engineers: 通の境界と本文の意味の判定を分けて確認する。
- Auditors: 実行結果は使った入力と版の範囲に限定して読む。
