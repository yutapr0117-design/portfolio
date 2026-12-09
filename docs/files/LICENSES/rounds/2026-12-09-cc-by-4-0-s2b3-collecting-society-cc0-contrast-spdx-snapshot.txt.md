---
file: LICENSES/rounds/2026-12-09-cc-by-4-0-s2b3-collecting-society-cc0-contrast-spdx-snapshot.txt
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-09
canonical-ref: LICENSES/rounds/README.md (置き方の規約)
---

# LICENSES/rounds/2026-12-09-cc-by-4-0-s2b3-collecting-society-cc0-contrast-spdx-snapshot.txt

## What

SPDX の license-list-data が保持する CC-BY-4.0 の 2(b)(3)（集管を通した使用料の徴収の放棄と留保）の 2 行を、GitHub の API で byte のまま写した。対照として、CC0-1.0 に collecting society の文が無いこと（collect の語は 0）をスクリプトで数えた。**どちらも OSI の承認済みではない**（CC0-1.0 は 2012 年に審査から取り下げられ、CC-BY-4.0 は提出されていない）。

## Why

1.6 草案の議題 105 は台帳 LH-93（2.5(a) が献呈の前の管理団体への委任を約束の外に置くが、委ねた部分を示す語が無い）を扱う。SPDX が保持する承認済み 56 本で集管を扱う文は 0（全冊と rounds/ にも承認済みの条文の記録は無い）。承認済みの外で、集管を語で書いた起草の前例として CC-BY-4.0 を置いた。

## How

`gh api` で raw の内容を取った（モデルを通さない）。数えもスクリプトで、モデルを通していない。

## Constraints

承認の前例ではなく、起草の前例にとどまる。CC-BY-4.0 も CC0-1.0 も、どの部分を集管に委ねたかを示す語は持たない。

## Change impact

議題 105 の LH-93 の前例の欄と、試作の 3 冊目の語は、この file で確かめる。

## Audience-specific notes

- **監査人**: 2(b)(3) は、任意の制度と放棄できる法定・強制の制度では集管を通した徴収も放棄し、それ以外（放棄できない制度）では明示に留保する二段の型。
