---
file: LICENSES/EXAMPLES.md
audience: reviewers, adopters, legal, ai, human
last-updated: 2026-12-03
canonical-ref: LICENSES/ACD-1.4.txt (例が読む本文) / LICENSES/ACD-1.0.txt (§4 が比べる公開討議版) / LICENSES/FAQ.md
---

# LICENSES/EXAMPLES.md

## What

ACD-1.4 の本文を架空の事実に当てた**短い例 42 本**（英語）。§1 は配布で ACD を当てる例、§2 は個別の事実の例、§3 は本文がどこで止まるかの例、§4 は `license-discuss` へ出した 1.0 と 1.4 の対照。各例は自分が頼る条を名指し、その条の頭の行へ相対 link を持つ。

## Why

- 別の AI の 62 本（#6728〜#6779・#6820〜#6829）は、それぞれ `LICENSES/examples/<名>.md` に 1 file ずつ足す形で届いた。合議（2026-12-03・発議 = ドシエ・乙）で、**外向きの file を 62 増やさず**（審査者の読む費用 = B13）、1.0 / 1.4 だけを引く 42 本をこの 1 冊にまとめた。1.5 草案と比べる 20 本は外向きに置かず、本文役の作業場 `ACD-1.5-EXAMPLES-MATERIAL.md` へ（議題 2′・5）。
- 採掘が 62 本の主張を 1 文ずつ 1.0 / 1.4 の本文に当て（2026-12-03）、食い違い 0・閉じるべきもの 0 だった。冒頭の 1 段はそれを述べる。読み方の例であることを先に、法的な助言ではないことを後に書く（承認されるべき理由を先に）。

## How

- 各例は元の PR の文のまま（見出しを `#` から `###` へ、`../` を外す、固定 sha の絶対 link を相対 link へ、だけ）。作者と説明は各 commit で保った（`git commit -C`）。
- 例を足すときは型の節の末尾へ。条への link は凍結版の本文への相対の `#L`（凍結版は Check 453 が byte を固定するので行は動かない）。

## Constraints

- 非規範。例と本文が食い違えば本文が勝つ。法的な助言ではない。
- 1.5 草案と比べる例はここに置かない（`ACD-1.5-EXAMPLES-MATERIAL.md`）。試作の T 番号も書かない。
