---
file: LICENSES/MINUTES-PAGES.txt
audience: ai, 監査人
last-updated: 2026-12-25
canonical-ref: LICENSES/AS-OF.md（「理事会の議事録の頁の読み」の行）/ .github/scripts/_lib_minutes_pages.py / .github/scripts/census_board_minutes.py
---

# LICENSES/MINUTES-PAGES.txt

## What

OSI の理事会の議事録の頁（2026-10-17 の掘削）の固定の一覧。1 行 1 頁で、頁の名・ライセンスの行の数・決定の行の数・読みの種類・出どころを持つ。279 頁（同じ中身の頁は 1 行）。

## Why

議題 155（B）は、議事録を提出のゲートでは数えず、固定の一覧と ADVISORY で扱うと決めた。字の一致で未読を数えると、冊が言い換えで持つ決定まで未読と出る（採掘が一致 0 の 93 行を全部読み、新しい節にする行は無かった）。だから、読みは頁ごとの種類で持つ。

## How

`census_board_minutes.py pin` が写しから書く。種類は S（頁の写しが `rounds/` に在り冊が名指す）・W（その年の帯を節が語で当てた）・L（一致 0 の行だけを読んだ）・`-`（記録なし）。S は写しの頭の file 名から導く。

## Constraints

W は頁の全体を読んだことを意味しない。頁は減らさない（`pin` は、一覧に在った頁が写しに無ければ止まる）。2026-10-17 の後の回は入らない。手で書き直さない。

## Change impact

`AS-OF.md` の「理事会の議事録の頁の読み」の行の数と、Check 498 (h3)（ADVISORY）がこの file を数える。

## Audience-specific notes

- **AI**: 記録の無い頁を読んだら、写しを置いて冊から名指すか、節の帯を `_lib_minutes_pages.BANDS` に足し、`pin` と `--apply` を回す。
- **監査人**: 頁の名は `https://opensource.org/meeting-minutes/<名>` で引ける。

## 2026-12-30 — 議事録ページ一覧の基準日と後追い補足

この一覧は単一の 2026-10-17 取得物ではなく、基準 census（2026-10-17）に 2026-12-23〜25 のスナップショット補足を加えた累積ファイルである。S 行で後日の snapshot を指す行は基準 census と分け、W/L/- の意味を広げない。2026-10-17 より後の会議は、明示的な行と不変スナップショットが無い限り対象外である。

したがって、この件数はページ単位の補助証拠であって、理事会決定の完全な census や承認の証拠ではない。基準日・補足日・source commit を確認せず、一覧全体を 2026-10-17 の一回の取得として引用してはならない。
