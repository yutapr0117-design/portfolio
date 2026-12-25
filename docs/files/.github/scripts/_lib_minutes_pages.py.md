---
file: .github/scripts/_lib_minutes_pages.py
audience: ai, 監査人
last-updated: 2026-12-25
canonical-ref: LICENSES/MINUTES-PAGES.txt / .github/scripts/census_board_minutes.py / .github/scripts/checks_license_stated_counts.py（Check 498 (h3)）
---

# .github/scripts/_lib_minutes_pages.py

## What

議事録の頁の一覧を読み、読みの種類を導き、AS-OF の数の文を作って照らす。引数なしで、数と、読んだ記録の無い頁を出す。`--apply` で AS-OF の数を書き直す。

## Why

一覧を作る側（写しが要る）と、照らす側（写しの無い CI で回る）を分けるため。

## How

`snapshots` は、`rounds/` の議事録の写しの頭の file 名と URL から頁の名を取り、冊が名指す写しだけを返す。`kind_of` は、写し・年の帯（`BANDS`）・一致 0 の行の順に種類を決める。`problems` は、S と写しの食い違いと、AS-OF の数の外れを返す。

## Constraints

`BANDS` は節の方法の段の写しで、節を足したら手で直す。帯の中の 1 頁が当てから漏れていても、この lib には見えない。

## Change impact

`census_board_minutes.py` の `pin` と `scan`、Check 498 (h3) が使う。doctest は Check 489 の表が回す。

## Audience-specific notes

- **AI**: 数を手で書かず `--apply` を回す。
- **監査人**: 読んだ記録の無い頁は、道具の出力に頁の名で出る。
