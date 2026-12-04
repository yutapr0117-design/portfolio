---
file: .github/scripts/_lib_legal_holes.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/checks_license_gate.py (Check 504 の ADVISORY の枝) / LICENSES/ACD-1.6-DRAFT.txt (照らす草案)
---

# .github/scripts/_lib_legal_holes.py

## What

束 L の台帳（`LICENSES/ACD-<草案>-LEGAL-HOLES.md`・法的な隙と矛盾）の行を読み、状態の列を数え（開いている / 閉じた / 残る・型ごと）、行ごとに照らす: 状態の語が 4 つの形のどれか、法源で閉じた行の一次の法源の欄が rounds/ の在る写しを名指すか、閉じた行が名指す試作 T<n> が試作の冊に在るか、条の欄の §N.M と (x) が草案に在るか。Check 504 の ADVISORY の枝。

## Why

オーナー（2026-12-04）「人間の法的レビューが不要になるように、法的な隙や矛盾を「５人」で無くしてください」。議題 81（甲）で台帳を全数で置き、門の前に閉じると決めた。ドシエの規律（写しの無い法源で「穴でない」と書かない・閉じ方の 2 語）を記憶に委ねず行ごとに機械が照らす。

## How (usage)

- `python3 .github/scripts/_lib_legal_holes.py` —— いまの草案の台帳の数と外れ
- `python3 .github/scripts/_lib_legal_holes.py --self-test` —— 7 対照（Check 489 の表・Check 504b の自己検査にも入る）

## Constraints

- 案の欄の T<n> は照らさない（これから出す試作を先に名指してよい）。照らすのは閉じた行の状態の欄だけ。
- 台帳が無い版では照らさない（OK で「置かれていない」と出す）。

## Change impact

状態の語の形を変えるときは、ドシエの台帳の冒頭の「状態の語」と STATE の正規表現を同じ PR で直す。BLOCKING にするかは議題 81 の精度の後に合議で。

## Audience-specific notes

- ドシエ: 行を閉じる PR の前に `python3 .github/scripts/_lib_legal_holes.py` を回す。
