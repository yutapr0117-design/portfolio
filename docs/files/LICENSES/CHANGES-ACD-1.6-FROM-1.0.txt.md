---
file: LICENSES/CHANGES-ACD-1.6-FROM-1.0.txt
audience: ai, human (新卒), 監査人, OSI license-discuss / license-review participants
last-updated: 2026-12-04
canonical-ref: LICENSES/CHANGES-ACD-1.6.txt (1.4 からの差) / LICENSES/ACD-1.0.txt (比べる版) / LICENSES/ACD-1.6-DRAFT.txt (草案) / LICENSES/REASONS-1.0-TO-1.4.md (1.0 → 1.4 の版ごとの理由)
---

# LICENSES/CHANGES-ACD-1.6-FROM-1.0.txt

## What

ACD-1.6 草案と ACD-1.0（2026-08-26 に OSI の license-discuss へ投稿した版）の効果の差を、**正味で**（1.1〜1.5 の版ごとの変更を連ねず、2 つの本文の差として）並べた英文の一覧。項は 1.6 草案の条の順で、各項に 1.0 の逐語、1.0 に対する向き（Wider / Narrower / Heavier / Lighter for …）、1.4 からの一覧（`CHANGES-ACD-1.6.txt`）の何番に当たるか、入った版を書く。1.4 からの一覧と向きが逆になる項を冒頭で先に挙げる。末に、1.1〜1.4 で入って 1.6 に無いもの・一部だけ残るもの。

## Why

議題 78（2026-12-04・段 6b の差の基準は 1.0 —— list に出ているのは 1.0 だけ）と議題 80（1.4 と比べる読み〔門・束ごとの比べ読み〕に渡す一覧から 1.0 からの差を外すため、別 file にする —— 門の 1 回きりの経路に切り取りの論理を足さない）。1.5 の門は一覧の向きの書き方で落ちたので、比べる版ごとに一覧を 1 対 1 にした。

## How (usage)

項を足す・直す PR は本文（単独編集者）。ドシエが 1.0 の本文に手で当てた下書きを本文が写す（議題 78）。1.0 との比べ読みは `prepare_effect_reading.py --from ACD-1.0 --changes LICENSES/CHANGES-ACD-1.6-FROM-1.0.txt` で、門の前に 1 回。

## Constraints

- 1.0 → 1.4 と 1.4 → 1.6 を連ねて書かない（同じ条の向きが 2 回書かれて打ち消し合い、向きの書き損ねが最も起きやすい形になる）。
- 拾い方の限り: 1.4 からの一覧の項を 1 つずつ当てたので、その一覧に名の無い 1.1〜1.4 の追加で黙って消えたものは見えない —— 冒頭に書いた。全体は 1.0 との比べ読みが受け持つ。

## Change impact

- 1.6 を確定する日に、確定の道具がこの file も凍結・付録に写す（機械層）。
- 470b はこの file の *"…"* も引用の源に含む。

## Audience-specific notes

### For AI agents（次担当）

- 向きは 1.0 に対して書く。1.4 からの一覧と逆になる項は冒頭の段落にも名指す。

### For human engineers（新卒レベル）

最初に OSI のリストへ出した 1.0 から、いまの 1.6 草案で何が変わったかを、まとめて読むための一覧。
