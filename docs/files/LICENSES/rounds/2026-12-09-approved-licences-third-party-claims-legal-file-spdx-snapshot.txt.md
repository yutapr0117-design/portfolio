---
file: LICENSES/rounds/2026-12-09-approved-licences-third-party-claims-legal-file-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-approved-licences-third-party-claims-legal-file-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本のうち 3 本（MPL-1.1・SPL-1.0 の 3.4(a)、RPL-1.5 の 6.3(a)）が、許諾を行使するのに第三者の権利が要ると知っている者に、その請求と相手を示す file を頒布に添えるよう求める。その行を byte のまま写し、型の語をスクリプトで数えた（3 本・後で知ったときに直す義務は MPL-1.1 と SPL-1.0 の 2 本）。

## Why

議題 105 は T293(b)（献呈の前に集管へ委ねた素材と権利を、作品に添える形で示す約束）を採り、決定の行は「示す約束の前例は 0」と記録しかけた。集管に委ねた権利は「許諾を行使するのに要る第三者の権利」に当たるので、承認済みの文に同じ向きの型が在ることを確かめられる形で残す。

## How

12-06 に `gh api` で取った 56 本の byte（`2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt` と同じ）に、スクリプトを当てた（モデルを通さない）。

## Constraints

3 本の義務は知っていることが引き金で、寄与者・受け手の条件である。T293(b) は献呈者の約束で、知っていることを問わない。MPL-2.0 はこの条を持たない（落とした理由はこの file には無い）。56 本は承認済みの全部ではない。

## Change impact

議題 105 の決定の行・試作の §119・against-2 と UNIQUE-READING の「示す約束の前例」の記述は、この file で確かめる。

## Audience-specific notes

- **監査人**: 3 本の file は「受け手が誰に連絡すればよいかが分かる程度に」請求と相手を書く。T293(b) の「素材と権利を示す」は、相手（団体）を名指すことまでは語で求めていない —— 比べるときはこの差を見る。
