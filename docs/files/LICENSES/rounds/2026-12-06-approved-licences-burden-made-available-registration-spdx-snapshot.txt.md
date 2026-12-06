---
file: LICENSES/rounds/2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-06
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-06-approved-licences-burden-made-available-registration-spdx-snapshot.txt

## What

SPDX の license-list-data が保持する OSI 承認済みのライセンス 56 本の本文で、3 つの語の群をスクリプトで数えた。立証の負担・推定（*burden of proof*・*presum*・*onus*・*must / shall prove*）は 0 本。*made available* とその変形は 23 本で、受け身で行為者を名指すのは APSL-2.0 と Watcom-1.0 の 2 本だけ。登録・記録・署名の約束の語は、当たった 4 本がどれも別の用法（登録された事務所・商標）で、約束は 0 本。APSL-2.0 と Watcom-1.0 の 1.7 と、Apache-2.0 の "Work" の定義の行を、GitHub の API で byte のまま写した。

## Why

1.6 草案の議題 95（政策の選び）は、T247（§2.3(b) に献呈者への推定や立証の負担を置くか）、T245（§5.2・§7.1 の *made available* が誰の手で公開されたかを名指すか）、T248（登録に要る書類に署名する約束）をかける。それぞれの前例を、承認済みの本文で確かめた。

## How

`gh api` で raw の内容を取った（モデルを通さない）。数えもスクリプトで、モデルを通していない。CC-BY-4.0 と CC0-1.0 は承認済みではないので、数えに入れていない。

## Constraints

56 本は承認済みの一覧の全部ではない。0 は当てた本文の範囲の 0 である。語の数えは、言い換えた文を拾わない。

## Change impact

議題 95 の T245・T247・T248 の前例の欄と、readings-9 の §1.537 は、この file で確かめる。

## Audience-specific notes

- **監査人**: 登録の語の当たりは EUPL-1.2（準拠法を決める登録された事務所）、MPL-1.1 と SPL-1.0（裁判地の条の「米国で事業の登録をした法人」）、OLDAP-2.8（登録商標）で、どれも署名や記録の約束ではない。
