---
file: LICENSES/rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-05-approved-licences-transfer-covenant-beneficiary-spdx-snapshot.txt

## What

SPDX の license-list-data が保持する承認済みのライセンス 7 本（CAL-1.0・EPL-2.0・MPL-2.0・Apache-2.0・OSL-3.0・UPL-1.0・GPL-3.0-only）の本文から、受益者の文（CAL-1.0 §2.3・§5.2・§7.4、EPL-2.0 §7）を GitHub の API で byte のまま写した。7 本の全文での語の数え（assign・transfer・successor・security interest・beneficiar・enforce）も載せた。数えはスクリプトで行い、モデルは通していない。各 file は最後にそれを触った commit で固定した。

## Why

議題 88 は、1.6 草案の 7.2 の最後の文を新しい 7.5 の約束に分けた（献呈者は、Covered Right と 2.3 の届く Patent Claim を、献呈に服させてのみ譲渡し、排他的に許諾し、担保に入れる）。そして 7.4 の受益の列に加えた。問いは、承認済みの本文に次の 2 つの型があるかだった。(a) 許諾者が「後の譲渡を許諾に服させる」と約束する型、または承継人を縛る型。(b) 受け手を第三者の受益者と明示する型。答えは、(a) は 7 本に無い。(b) は CAL-1.0 に在り（受け手どうしで、ライセンスを You に対して主張する向き）、EPL-2.0 は明示して否む。

## How

`gh api` で raw の内容を取った（モデルを通さない）。先に web-fetch の agent が 6 本を読んで同じ答えを返していたので、この写しはその答えを、モデルなしで確かめ直したものでもある。

## Constraints

SPDX の写しで、各 steward 自身の file ではない。7 本は承認済みの一覧の全部ではない。ほかの承認済みの本文は、ここでは読んでいない。ACD を扱っていない。

## Change impact

議題 88 の一覧の逆側（前例の欄）と、readings-9 §1.535 の引用は、この file で確かめる。

## Audience-specific notes

- **監査人**: 「型が無い」は 7 本の範囲での 0 である。substring の数えなので、"enforce" は "enforceable" も含む。
