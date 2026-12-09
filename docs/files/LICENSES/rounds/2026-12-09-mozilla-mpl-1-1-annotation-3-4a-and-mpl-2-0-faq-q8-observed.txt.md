---
file: LICENSES/rounds/2026-12-09-mozilla-mpl-1-1-annotation-3-4a-and-mpl-2-0-faq-q8-observed.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-mozilla-mpl-1-1-annotation-3-4a-and-mpl-2-0-faq-q8-observed.txt

## What

Mozilla の MPL 1.1 の注釈（3.4(a) Third Party Claims と 3.4(b) Contributor APIs）と、MPL 2.0 の改訂の FAQ の Q8 の 3 文を、WebFetch の逐語で写した。3.4(a) の本文は SPDX の byte と一致した（取りの忠実さの対照）。差分のページが 3.4(a)・(b) に注を付けていないことを注に書いた。

## Why

議題 105 は T293(b)（集管へ委ねた素材と権利を示す約束）を採った。承認済み 3 本に同じ型の義務が在る（`2026-12-09-approved-licences-third-party-claims-legal-file-spdx-snapshot.txt`）。その義務を起草者がなぜ置いたか（禁止でなく開示を選び、開発者が場合ごとに選べるように）を、UNIQUE-READING と against に書くときの根拠として残す。MPL 2.0 が落とした理由の記録が無いことも逆側として残す。

## How

web-fetch の agent で 2026-12-09 08:32:14〜08:33:06 UTC（date -u で挟んだ）に取った。curl による byte の取得はこのセッションで許されず、別の経路では取っていない。

## Constraints

byte の写しではない（モデルを通した逐語）。3.4(a) の本文は SPDX の byte と一致したが、注釈と FAQ の文は再取得して比べてから逐語として頼る。落とした理由の文は 3 ページのどれにも無い。

## Change impact

議題 105 の採用の後の against・UNIQUE-READING の T293(b) の記述は、この file で確かめる。

## Audience-specific notes

- **監査人**: 注釈は「争われ、不明で、地域が限られる主張」を禁じずに開示させる理由を述べる。集管の権利も地域ごとに割れるので、T293(b) の場面と同じ型の理由になる。
