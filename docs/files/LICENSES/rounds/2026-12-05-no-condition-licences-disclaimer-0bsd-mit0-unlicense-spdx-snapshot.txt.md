---
file: LICENSES/rounds/2026-12-05-no-condition-licences-disclaimer-0bsd-mit0-unlicense-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-05
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-05-no-condition-licences-disclaimer-0bsd-mit0-unlicense-spdx-snapshot.txt

## What

SPDX の license-list-data が保持する承認済みの 3 本（0BSD・MIT-0・Unlicense）の、条件の無い許し（Unlicense は献呈も）と、保証の否認・責任の否定の行を、GitHub の API で byte のまま写した。各 file は最後に触った commit で固定した。

## Why

1.6 草案の試作 T226（議題 90）は、§8（保証の否認と責任の制限）が §4.1（受け手に条件を課さない）・§9.1（受け手に多く与える読みが勝つ）と食い違う、という 2 回目の法域の読み（席 2 H3・席 4 H5）を扱う。承認済みの本文で、条件を課さない許しと免責を並べた例が前例の欄に要った。0BSD（2015 年に Free Public License として承認）・MIT-0・Unlicense（2020 年承認・献呈つき）は、どれもその形を持つ。

## How

`gh api` で raw の内容を取った（モデルを通さない）。readings-9 §1.536 の通知の除去の数えと同じ取得である。

## Constraints

SPDX の写しで、steward 自身の file ではない。3 本のどれも §9.1 のような「受け手に多く与える読み」の規則を持たないので、§9.1 との組み合わせの前例ではない。受け入れていない受け手に免責が法でどこまで効くかは、この写しでは決まらない。

## Change impact

T226 の前例の欄は、この file で確かめる。

## Audience-specific notes

- **監査人**: Unlicense の免責は献呈と同じ本文に在り、ACD の組み立て（献呈・許し・免責）に一番近い。
