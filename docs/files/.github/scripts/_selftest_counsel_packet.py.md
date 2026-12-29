---
file: .github/scripts/_selftest_counsel_packet.py
audience: ai, human, 監査人
last-updated: 2026-12-30
canonical-ref: LICENSES/QUESTIONS-FOR-COUNSEL.md / .github/scripts/checks_ci_verify.py
---

# .github/scripts/_selftest_counsel_packet.py

## What

隔離した一時 Git repository に合成の質問・法側の節・凍結本文を commit し、実際の抽出 CLI を33条件で検証する。

## Why

依頼資料の前提が欠ける、違う版が混ざる、古い質問と新しい本文が同居する、既存の依頼 file を上書きする、といった問題を公開前に再現できるようにする。

## How

`python3 .github/scripts/_selftest_counsel_packet.py`。Check 489 からも実行する。質問集や凍結本文の実資料は編集しない。

## Constraints

- 共通開示・回答方針・完全な問い・他問の法側節への参照・固定本文を確認する。
- 第5問で法側の第2節を正式な見出し、第5節を短い表記で2回参照する。第5節の本文が1回だけ入り、末尾の `law_sections` が `[2, 5]` になることを照らす。第2節が読めても第5節の欠落や番号不明を見逃さない。
- 不明/重複の選択、壊れた見出し、欠けた法側節、版の矛盾、凍結hash不一致、存在しないrevisionで、出力の前に止まることを確認する。
- 過去の commit 指定と未コミット編集の除外を確認し、既存 file / symlink の bytes を守る。
- 正常な「法側分冊を参照しない問い」、fence内の見出し例、help を正負対照として残す。

## Change impact

sourceの形を変えるとき、失敗ケースを単に許可へ変えず、抽出された前提と対象版を確認する。

## Audience-specific notes

合成資料の動作検証であり、正式な法的レビューや全資料の読了を記録するものではない。
