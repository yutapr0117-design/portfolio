---
file: LICENSES/rounds/2026-12-11-approved-licences-rmi-numbers-codes-identifier-link-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-11
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-11-approved-licences-rmi-numbers-codes-identifier-link-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、権利管理情報（management information）の語と、情報を表す番号・符号・記号の語を数えた（どちらも 0 本）。隣の型 —— 識別子・リンク・メタデータが許諾の条件や通知の代わりに立つか運ぶ —— は 4 本（BlueOak-1.0.0 のリンク、Python-2.0 の CNRI の handle と URL、CAL-1.0 の SPDX-License-Identifier、OFL-1.1 の機械可読のメタデータ）。MPL-2.0 は通知の substance を消すことを禁じ、その Exhibit A の通知は許諾の本文の在りかを名指す。この 5 本の行を byte のまま写した。

## Why

1.6 草案の議題 112 は T332（5.2 の権利管理情報に「その情報を表す番号・符号」を含める +8 語）を扱い、試作は前例の照らしを採掘に回した。数を便だけに置かずに確かめられる形で残す。

## How

承認済み 56 本は 12-11 に  で同じ commit（cc4fe1ac）から取り直した byte に、スクリプトを当てた（モデルを通さない）。対照として、12-10 の写しが引いた承認済みの行 5 つが、この取得の同じ行と byte で一致することを確かめた。住所の型（推奨の通知が本文の在りかを名指す 10 本）は手で読んだ数で、スクリプトの数ではない。

## Constraints

数えは語の在否で、条の効果の読みではない。ライセンスが名指す識別子を裁判所が通知の一部と扱うかは、この数えでは分からない。LiLiQ-P-1.1 の I の 1 はフランス語の動詞 identifier で、識別子ではない。56 本は承認済みの全部ではない。

## Change impact

議題 112 の T332 の前例の欄は、この file と、法の定義の写し（rounds/2026-12-11-us-1202-c-wct-12-2-rmi-numbers-codes-snapshot.txt）で確かめる。

## Audience-specific notes

- **監査人**: T332 の語は承認済みに前例が無く、型は法（WCT 12 条 (2)・InfoSoc 指令 7 条 (2)）の側に在る。最も近い承認済みの型は、通知の中の住所を消させない MPL-2.0（3.4 と Exhibit A）。
