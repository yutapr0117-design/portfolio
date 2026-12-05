---
file: LICENSES/rounds/2026-12-05-osl-3-0-warranty-of-provenance-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-05-osl-3-0-warranty-of-provenance-spdx-snapshot.txt

## What

SPDX の license-list-data が保持する OSL-3.0 の本文の 29 行目（§7 Warranty of Provenance and Disclaimer of Warranty）を、GitHub の API で byte のまま写した。最後にその file を触った commit で固定した。

## Why

台帳 LH-16（管理団体や出版社に排他的に譲渡済みの著作者は、献呈しても何も与えない）の読み手の案は、「献呈者が権利を持ち、排他的に与えていない」ことの表明である。承認済みの OSL-3.0 は、権原の保証を 1 文で置き、その他の保証を同じ節で否む。1.6 草案の 8.1 は、その例外なしに保証を否む。

## How

`gh api` で raw の内容を取った（モデルを通さない）。議題 88 の 7 本の写しと同じ取得である。

## Constraints

SPDX の写しで、steward 自身の file ではない。OSL-3.0 の保証は許諾者が受け手に与える契約上の保証で、ACD の 8.1 と 4.1（条件を置かない）の形にそのまま移せるかは、この写しからは決まらない。

## Change impact

LH-16 の法源の欄と、本文役が表明の試作を書くときの前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: OSL-3.0 の保証の範囲は Original Work の著作権と許諾された特許の権利で、管理団体への委任を名指してはいない。
