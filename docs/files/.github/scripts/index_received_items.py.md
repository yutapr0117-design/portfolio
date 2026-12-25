---
file: .github/scripts/index_received_items.py
audience: ai, human, auditors
last-updated: 2026-12-24
canonical-ref: docs/architecture/acd-1.7-trials/INDEX-RECEIVED.md / LICENSES/ACD-1.6-CHANGELIST-5.md (議題 157)
---

# .github/scripts/index_received_items.py

## What

来た issue と PR の全部を、branch の頭（PR）か題の頭（issue）で「波」に分け、波ごとの数の表（markdown）と、どの波にも入らない番号（漏れ）を出す道具。1 件ずつの一覧（番号・種類・波・状態）も `--items` で書く。

## Why

議題 157 の集大成の索引は、1 行 1 件にすると 14,784 行になり冊に置けない。冊は波ごとの行にし、1 件ずつの対応は GitHub から作り直せる形にした。漏れを「黙ってその他に入れる」のでなく、名指すための道具。

## How

分け方の表 `WAVES` を上から当て、最初に合った波に入れる。ACD-1.0 を置いた日（2026-08-24）より前の PR は、branch の型に依らずサイトと検査の増分に入れる。`--fetch <dir>` は gh で全部を取る（網・Mac だけ）。`--self-test` は分け方の doctest（Check 489 の表）。

## Constraints

行き先（束の PR・採否）は持たない —— 冊の索引に人が書く。CI は gh の認証を持たないので、CI が回すのは `--self-test` だけ。どの波にも入らない番号が在れば、終了コードは 1。

## Change impact

`docs/architecture/acd-1.7-trials/INDEX-RECEIVED.md` の「波ごとの数」の表がこの道具の出力。分け方を変えたら、冊の表を出し直す。

## Audience-specific notes

- **AI**: 新しい波が来たら、`WAVES` に行を足し、doctest に 1 例足す。より狭い型を、より広い型の上に置く（順に当てるため）。
- **監査人**: 数は取得の時点のもの。取得の file（prs.json・issues.json）と時刻を、冊の頭と照らす。
- 2026-12-24（追い）: `codex/acd17-<型>` の PR を、型ごとの波に分ける（`codex_wave`・`CODEX_KINDS`）。型が 48 に増え、1 つの波に 1,229 本をまとめていた。表に無い型は「ほかの型」に入る。doctest は 11 例。
- 2026-12-24（追いの 2）: `--destinations <dir> <波の名の一部> …` を足した。merge されずに閉じた PR の最後のコメントを GraphQL で 40 本ずつ取り（`last-comments.json` に置く）、字の型（`DESTINATIONS`・狭い型が先）で数えた表を出す。doctest は 14 例 —— 型の順の偏り（「台帳の行に取り込んだ」が「main に入った」に数えられる）を、足した doctest が見つけた。
- 2026-12-24（追いの 3）: `--delta <古い dir> <新しい dir>`（2 つの取得の間に増えた件を波ごとに出す —— 締めの後に来た分を冊に足す口）を足した。`CODEX_KINDS` に、12-24 の午前に出た型（AX・XR・CQ・QZ・ALT・DUO・GAPX）を足し、型の後ろに数字が直に続く名（`ax494-128`）も同じ型に入れる。doctest は 16 例。
- 2026-12-25（機械層・議題 179 の条件 1）: `--items` が 1 件ずつの行き先・入った PR・採った組・作成した者を持つ。引き方は 5 段（自分の merge → 同じ issue か「束ねた PR」の列 → main に同じ題か記号の記録 → 閉じの最後のコメント → 引けない）。字の当てで、読んだ結果ではない。1 件ごとの表は冊に置かない（議題 157）。
