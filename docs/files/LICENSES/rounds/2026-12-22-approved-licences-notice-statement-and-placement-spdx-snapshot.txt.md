---
file: LICENSES/rounds/2026-12-22-approved-licences-notice-statement-and-placement-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-22
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-22-approved-licences-notice-statement-and-placement-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 141 本で、何に適用するかを通知の言明や名指しで決める文と、通知の置き場所を受け手の見込みで決める文を数えた。数えは次のとおり。

- 権利者や許諾者が置いた通知が「言う」ことで適用を決める型（GPL-2.0 §0 ほか）: 8 本
- 通知で作品を示す型（Apache-2.0 の "Work"）: 2 本
- 書面での名指し（Apache-2.0 の "Not a Contribution"）: 2 本
- 「ほかのどの手段でも」表明する型（EUPL-1.2）: 1 本
- 受け手が探すと見込まれる場所に通知を置く型（MPL 系ほか）: 16 本

GPL-2.0・LGPL-2.1・QPL-1.0・RPSL-1.0・Apache-2.0（2 行）・EUPL-1.2・MPL-2.0 の行を byte のまま置いた。

## Why

1.6 草案 §10.2 は、他人の通知を渡す・記録する・この献呈に触れることが適用になるかを、*a reasonable recipient* の外形の基準で決める。本文がこれを「言明と名指し」の型で言い換える試作を起こしたので、その前例の欄に使う byte を先に置いた。

## How

2026-12-22 15:36〜15:37 UTC に `gh api` で、SPDX の license-list-data の main（head 8ef412df・2026-12-16）から取った 141 本の byte（`2026-12-22-approved-licences-reasonable-standard-spdx-snapshot.txt` と同じ）に、スクリプトを当てた（モデルを通さない）。型の正規表現は写しの counts の頭に全部ある。

## Constraints

型は我々が書いた正規表現で、法的な読みではない。最初の型は QPL-1.0 の *"containing a notice"* を落としていたので、*containing* を足して数え直した。言明の型の 8 本が決めるのは「権利者が置いた通知がどこに当たるか」であり、他人の通知を渡したり言及したりする場面ではない。その場面に近いのは EUPL-1.2 の広い型だけである（本文の読み・2026-12-22）。〔2026-12-22 補い（採掘）: 型は英語の正規表現なので、S の 8 本は下限である。承認済み 141 本のうち 4 本は英語でない本文で（LiLiQ-P / R / Rplus 1.1、OSC-1.0）、LiLiQ の 3 本は前文（6 行）に、同じ言明の型 *"Cette licence s'applique à tout logiciel distribué dont le titulaire du droit d'auteur précise qu'il est sujet aux termes de la Licence"* を持つ。合わせると、言明の型は少なくとも 11 本になる。OSC-1.0 は見ていない。〕

## Change impact

本文の §10.2 の試作（Y / Y′）の前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: 付録の "How to Apply These Terms"（14 本）は END OF TERMS AND CONDITIONS の後に在り、条件ではないので数えに入れていない。MPL-2.0 の文は 363〜365 行をまたぐ。
