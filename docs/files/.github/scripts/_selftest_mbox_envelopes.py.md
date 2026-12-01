---
file: .github/scripts/_selftest_mbox_envelopes.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/_lib_mbox_envelope.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_mbox_envelopes.py

## What

封筒の表記によってメールが欠けたり別人の本文へ混ざったりしないことを実CLIで照らす合成対照。

## Why

正規表現だけの例では、後段の通数・発言者・受領文選択が保たれたかを確かめられない。

## How

`python3 .github/scripts/_selftest_mbox_envelopes.py [checkout] [--json]`。一時Gitにscriptと合成資料を置き、8形式×8経路を別プロセスで走らせる。rules / threads / read_thread / retractions / board / add_round dry-run と、実read_messagesの各通bytes・保存済みroundsの通数と原文照合を照らす。

## Constraints

- 8形式はMailman、通常アドレス、混在、時差、空白1個、tab、CRLF、1桁の時。
- 本文には引用・字下げ・散文と、Unicode数字/曜日字形の疑似Fromを含め、偽の通を増やさないことも確認する。
- 通数だけでなく、規則の差出人、役の文の帰属、撤回候補、候補1本の未読状態、切り出した全bytesを確認する。
- 全処理の前後で一時LICENSES/cacheとGit indexを照合し、実repoの凍結一覧・AS-OF・読了・候補一覧・indexも不変か確認する。
- 通信、実アーカイブの読了、正式pin、実在の肩書きの認定はしない。`--help` は一時fixtureを作らず終了する。

## Change impact

Check 489 は64条件と保護対象不変の成功を要求する。旧consumerの失敗と修正後の成功は同一の対照で比較する。

## Audience-specific notes

- AI agents: 合成の対照を正式な取得・読了・在任の記録にしない。
- Human engineers: 通の境界と本文の意味の判定を分けて確認する。
- Auditors: 実行結果は使った入力と版の範囲に限定して読む。
