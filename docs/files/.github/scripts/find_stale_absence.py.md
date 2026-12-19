---
file: .github/scripts/find_stale_absence.py
audience: ai, human, auditors
last-updated: 2026-12-19
canonical-ref: LICENSES/ACD-1.6-LEGAL-HOLES.md (台帳の本冊と分冊) / LICENSES/rounds/ (写し) / issue 9232・PR 9242 (見つけた 2 回)
---

# .github/scripts/find_stale_absence.py

## What

法の隙の台帳（`ACD-*-LEGAL-HOLES*.md`）の行の「写しは（rounds/ に）無い」のうち、その法源の写しが `LICENSES/rounds/` に在るものを候補として並べる。行・句・写しの名と、その写しを行の別の所で引いているかを出す。

## Why

台帳の「一次の法源」の欄は、写しが無いと書いた後に写しが置かれても直らない。2026-12-19 の 1 日で 2 回見つかった。1 回目は issue 9232（LH-7・33・41・48・米国の判決 4 件）、2 回目は PR 9242（LH-76・114・117・130・17 U.S.C. 201 条 (b)・豪 ACL・17 U.S.C. 101 条・特許法 33〜65 条）。開示の層（QUESTIONS-FOR-COUNSEL・known-limits）は読み手を台帳へ送る。そこで在る法源を「未確かめ」と書くと、確かめられる主張が確かめられないものとして読まれる（B1・B13）。

## How

`python3 .github/scripts/find_stale_absence.py` —— 候補を並べ、候補が在れば rc=1。`--self-test` は doctest 22 件。

- 句の直前の 1 節（160 字まで・「。」「**」「|」で切る）から、法源の鍵を取る。
- 句の直後が「:」のときと、句が見出しの括弧の中にあるときは、後ろの 1 節も読む。
- 鍵の形は、合衆国法典・著作権法・特許法・BGB / UrhG / InsO / PatG・CDPA / CRA・ACL・「X v Y」・年つきの判決の名。
- 写しの file の名の語が鍵を全部含めば、候補にする。
- 直後に日付つきの注「〔YYYY-MM-DD」（訂正・補いの印）がある句は数えない。

対照（2026-12-19）:

| 木 | 候補 | 内訳 |
|---|---|---|
| issue 9232 の直しの前（077bd8f8） | 8 行 | 9232 の 4 行と 9242 の 4 行。ほかは 0 |
| main（2580d0af） | 5 行 | 9242 の 4 行と LH-7 |
| PR 9242 を重ねた木 | 1 行 | LH-7。「5 回目 —— 写しは rounds/ に無い」の見出しの後の *Hampton v Paramount* で、写しは 12-11 に置かれ、行の別の所で引いている |

## Constraints

候補であって判定ではない。

- 句が別の条を指すことがある（LH-114 の「101 条の写しは無い」は 1201 条の写しの名に当たる）。
- 鍵の形に無い書き方（「日本の条」）は拾わない。
- 写しが在ることは、行の読みが正しいことを意味しない。

consistency の Check にはしていない。週の候補が 0 で続くなら、ADVISORY の Check にする案を合議にかける。

## Change impact

写しの名の付け方（国・法・条を `-` で並べる）を変えるなら、鍵の形を直す。台帳の印の形（〔日付 訂正 / 補い〕）を変えるなら、除外の正規表現を直す。

## Audience-specific notes

- **採掘・ドシエ**: 写しを置いた PR の後に回す。候補の行の欄に、写しの名・逐語の片・逆側を日付つきで足し、古い文に訂正の印を付ける（issue 9232 の形）。
