---
file: .github/scripts/_lib_spdx_population.py
audience: ai, human (新卒), 監査人, OSI license-review participants, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/measure_gap_claim.py / .github/scripts/generate_gap_census.py
---

# .github/scripts/_lib_spdx_population.py

## What

SPDX の索引から承認済みの母集団を選ぶ前に、`isOsiApproved` と `isDeprecatedLicenseId` の型を確かめる。
JSON の真偽値を持つ行だけを選び、承認済み行の順序を保って両道具へ渡す。

## Why

Python では文字列 `"false"` も真として扱われる。型を見ずに母集団を選ぶと、承認済みでないはずの行を含めたり、
非 deprecated の行を除いたりして、対象の本数が変わっても正常終了する。比較の分母を確定する時点で止める必要がある。

## How

両フラグが明示されている場合は `type(value) is bool` を要求する。数値 0 / 1、文字列、`null` は変換しない。
承認フラグの欠落は「承認済みか不明」であり、全承認済みの母集団を確定できないため停止する。
deprecated フラグを省略した場合だけ、従来の false 既定を保つ。全行を検証してから承認済み行を返すため、
不正な値を持つ行を先に対象外として隠さない。

実行すると、両道具の実 CLI 入口へ固定の HTTP 応答を渡す 28 対照を回す。外部へアクセスせず、一時キャッシュだけを使う。
不正入力では件数表・本文の取得・既存キャッシュの変更を行わず、STOP と終了コード 2 が出ることを確かめる。
Check 489 がこの対照を実行する。

## Constraints

索引 JSON の形は [SPDX のアクセス文書](https://github.com/spdx/license-list-data/blob/main/accessingLicenses.md) に従う。
両フィールドの型は [SPDX 2.3 RDF vocabulary](https://spdx.org/rdf/terms/) で boolean とされる。
省略の意味は [SPDX 3.0.1 の isOsiApproved](https://spdx.github.io/spdx-spec/v3.0.1/model/ExpandedLicensing/Properties/isOsiApproved/)
（承認について主張しない）と [isDeprecatedLicenseId](https://spdx.github.io/spdx-spec/v3.0.1/model/ExpandedLicensing/Properties/isDeprecatedLicenseId/)
（false と推定する）の説明とも区別を合わせる。これは索引を SPDX 3 文書として解釈する変更ではない。
承認フラグ欠落時の停止は、全数比較を行うこの二道具の入力方針である。

SPDX の掲載フラグを検査するもので、OSI の承認判断を独自に確定しない。本文の欠落・hash・取得版・手動分類の検証も置き換えない。

## Change impact

`measure_gap_claim.py` は deprecated を含む承認済み全件を、`generate_gap_census.py` は非 deprecated の承認済みを使う。
それぞれの母集団の定義を保ち、不正な型から比較結果を作らない。保存済みの歴史的測定値は更新しない。

## Audience-specific notes

- **後任 AI / 審査者**: STOP の行は識別子と問題のフィールドを示す。文字列を機械的に真偽値へ直して続けず、取得元を確認する。
- **監査人**: 固定応答による不正入力の再現であり、SPDX の公開索引にこの異常が存在したという主張ではない。
