---
file: LICENSES/rounds/2026-12-10-osi-code-of-conduct-both-pages-2026-12-09-revision-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-10
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-10-osi-code-of-conduct-both-pages-2026-12-09-revision-snapshot.txt

## What

OSI の行動規範の 2 頁（`/code-of-conduct` と `/codeofconduct`）が 2026-12-09 に改定された。統合の日次の取得が保った HTML の byte から、9 月の写しと同じ切り方で本文をスクリプトで取り出し、12-09 の取得との差分（*member(s)* → *participant(s)* 8 か所・*board member* → *board director* 1 か所）と数え（AI 等の語は 0）を置いた。

## Why

2026-09-09 に moderators が行動規範を AI の使い方を反映して更新すると予告した。オーナーの計画は、ルールの改定を取り込んだ版を本申請に出すこと。改定された本文と、何が変わったか（AI の文は入っていない）を確かめられる形で残す。

## How

`fetch_osi_watch.py` が保った byte（12-10 03:48 UTC と 12-09 01:03 UTC）に、スクリプトで本文の取り出しと差分を当てた（モデルを通さない）。対照: 12-09 の本文は 9 月 13 日・15 日の写しと語で一致した。

## Constraints

本文は HTML から取り出したテキストで、HTML の byte そのものではない（raw の sha256 は頭に書いた）。同じ日にほかの頁（moderation の方針・list の情報の頁）が変わったかは、この file では分からない。

## Change impact

AS-OF・REVIEWERS・OSI-EVENTS の行動規範の行と、against・B14 の「AI の規則」の記述は、この file で確かめる。`review-readings-9.md` §1.541 が読む。

## Audience-specific notes

- **監査人**: 改定は語の置き換えだけで、語数も変わらない。9 月の予告（*"We'll be updating it to better reflect the use of AI."*）の中身はこの改定に無い。
