---
file: LICENSES/rounds/2026-12-24-osi-licenses-page-roster-126-and-five-page-only-licences-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-24
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-24-osi-licenses-page-roster-126-and-five-page-only-licences-snapshot.txt

## What

OSI の承認済みライセンスの一覧の頁（`opensource.org/licenses`）の名と識別子 126 件と、その一覧にだけ在って SPDX に本文が無い 5 本（Jabber・MITRE CVW・Los Alamos の BSD-3 の変形・eCos 2.0・wxWindows）の頁から取った逐語の片。

## Why

ドシエは承認済みのライセンスを、SPDX が OSI 承認の印を付けた 141 本で数える（`ACD-1.0.gap-measurements.md` の 1.133）。OSI の頁は別の一覧で、141 の外に 8 本を持ち、141 のうち 23 の識別子を持たない（議題 162）。8 本のうち SPDX に本文が無い 5 本について、条件と *patent* の語についてのドシエの言明を支える字を置く。

## How

2026-12-24 に web-fetch の道具で、頁ごとに 1 回ずつ取った。道具はモデルを通して字を返すので、byte の写しではない。一覧と SPDX の `licenses.json`（commit を名指した byte）の突き合わせは、スクリプトで行った（大小文字を無視・GPL の系は -only の識別子として読んだ）。

## Constraints

- 無改変保存の場所なので本文を直さない（`rounds/README.md`）。
- byte の写しではない。件数（126 件・語の回数）は道具が数えた値で、頁の byte を数えたものではない。引く前に取り直して比べる。
- MITRE CVW の頁は、後半（Mozilla の本文の 2.2 より後）を逐語で読めていない。
- 字のまま比べると、頁の `NOKIA` と SPDX の `Nokia` で 1 件多く外れて見える。

## Change impact

OSI の頁の件数や 8 本・23 本を引く文を直すときは、この file と、対の SPDX の写しに当てる。OSI の頁は変わるので、提出の日に取り直す。

## Audience-specific notes

- **監査人**: 5 本のうち Los Alamos・eCos 2.0・wxWindows の頁は分類の印 "Non-Reusable" を持つ（道具の読み）。Jabber と MITRE CVW の頁は、steward が使うのをやめたと書く。
