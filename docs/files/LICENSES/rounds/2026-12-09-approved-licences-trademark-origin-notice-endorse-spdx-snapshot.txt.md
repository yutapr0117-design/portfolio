---
file: LICENSES/rounds/2026-12-09-approved-licences-trademark-origin-notice-endorse-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-approved-licences-trademark-origin-notice-endorse-spdx-snapshot.txt

## What

SPDX が保持する OSI 承認済み 56 本で、商標を許諾の外に置く文の例外を数えた。出所を述べる通常の使用の例外 3 本（Apache-2.0・ECL-2.0・EUPL-1.2）、表示の条件を満たすための例外 2 本（CAL-1.0・MulanPSL-2.0）、推奨・宣伝の使用だけを禁じる文 11 本、*in a trademark sense* 1 本（Python-2.0）。代表の行を byte のまま写した。

## Why

1.6 草案の議題 105 の T299 は、5.4(a)（商標の権利を約束の外に置く）に、6.2 の指名的な言及だけに基づく請求の例外を足す。承認済みの文が商標を外すときにどんな例外を置くかを数えた。

## How

12-06 に `gh api` で取った 56 本の byte（`2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt` と同じ）に、スクリプトを当てた（モデルを通さない）。

## Constraints

どの例外も「商標の許諾を与えない」文か禁止の文の例外で、商標権者が訴えない約束ではない。T299 は例外を約束の側に置くので、この点は前例が無い。56 本は承認済みの全部ではない。

## Change impact

議題 105 の T299 の前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: 推奨・宣伝だけを禁じる 11 本（BSD-3-Clause の clause 3 ほか）は、出所を述べるだけの使用を禁止の外に残す型で、指名的な言及を許す向きと揃う。
