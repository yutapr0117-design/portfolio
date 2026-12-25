---
file: LICENSES/ACD-1.6-EFFECT-DIFF.md
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt / LICENSES/ACD-1.4.txt / LICENSES/ACD-1.6-GATE.md / LICENSES/GATE-REPORTS-1.6.txt / .github/scripts/prepare_gate_reading.py
---

# LICENSES/ACD-1.6-EFFECT-DIFF.md

## What

1.4 と 1.6 草案の 2 本だけを、ドシエを持たない読み手 2 体に 1 回読ませた門（2026-12-25）で、読み手が挙げた効果の差と、その仕分けの記録。
合否を決めた 1 件、一覧に在る HIGH の 4 件、MEDIUM と LOW、一覧について 2 席が言ったこと、その 16 点を 1.6 草案の字に当てた結果（§6）を持つ。

## Why

門は不合格だった。落ちた理由（変更の一覧の 2 つの項が食い違う）と、採決しなかった HIGH の 4 件を、1.7 の草案と 1.7 の変更の一覧の材料として 1 か所に残す。
確定の道具は、落ちた門の版を確定するときにも、この file が在ることを求める（`prepare_version_freeze.py --despite-failed-gate`）。

## How

- 差の一覧を読むときは、生の報告（`GATE-REPORTS-1.6.txt`）と突き合わせる。数えの経過は `ACD-1.6-GATE.md` の「読みの結果」に在る。
- 1.7 の変更の一覧を作るときは、§6 の表を上から当てる（§4 は席の言ったことの写し、§6 はそれを草案の字に当てた結果）。
- 道具で項どうしの向きを照らすときは、§6.1 の数を先に読む。門を落とした組は、向きの語が逆かを見るだけでは拾えない。

## Constraints

- **EFFECT-DIFF の印を書かない。** 印は合格のときだけ書く。落ちた門で印を書くと、`moved_clauses.py --effect-diff` が赤くなる。
- 読み手の報告は判断ではない。読み手は模型で、法律家ではない。B1 を変えない。
- §2 の「残す」は 3 人の票で、GATE.md 5 項の全員一致の採決ではない。

## Change impact

この file を消すと、確定の道具が「file が無い」で止まる。1.6 の門は 2 度読まないので、読みの記録を作り直すことはできない。

## Audience-specific notes

- **監査人**: 2 席は互いに見せずに読んだ。席 A = opus、席 B = fable。
- **法律家**: ここの重さ（HIGH・MEDIUM・LOW）は読み手の評価で、法的な結論ではない。
