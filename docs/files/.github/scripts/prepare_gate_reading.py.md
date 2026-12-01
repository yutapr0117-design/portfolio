---
file: .github/scripts/prepare_gate_reading.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-29
canonical-ref: LICENSES/ACD-1.5-GATE.md / .github/scripts/_lib_gate_pin.py
---

# .github/scripts/prepare_gate_reading.py

## What

出す版を替える前の門（`ACD-N.M-GATE.md`）の読みに渡す dir を作る道具。previous.txt（出している版の区切り線より下）・candidate.txt（草案の区切り線より下）・listed-changes.txt（`CHANGES-ACD-N.M.txt`）の 3 つだけを書き、A / B の指示文を `<DIR>` を置き換えて出す。

## Why

門の読みは 1 回だけで、1 文字でも読み手に届けば 1 回と数える。dir を手で作ると、区切り線より上を含めた・別の版を置いた・4 つ目の file が紛れた、のどれでも、固定した物と違う物の読みで 1 回を使い切る。

## How (usage)

- `--check`: 何も書かず、いま読めるかだけを言う。
- `--out <空の dir>`: 3 つの file を書き、指示文を出す。
- `--out <空の dir> --as-of YYYY-MM-DD`: 書く部分だけの確かめ（書いた dir は読み手に渡さない）。

## Constraints

- `--check` と `--out` は択一。未知のオプション・余分な位置引数・引数不足・不正な `--as-of` を、資料の読込みや書込みより前に exit 2 で拒否する。`--dry-run` は対応するオプションではなく、書込まない確認には `--check` を使う。
- `--argument-self-test` はこのコマンドと `renumber_refs` の実 CLI 28対照を合成9.8/9.9資料だけで行う。正式な読み手・固定本文・読了記録には触れない。

- 読み手（agent）を起動しない。予行の読みは作らない。結果（GATE-RESULT）を書かない。
- 止まる: GATE.md が無い・結果が既に在る・印が崩れている（Check 504）・固定から days 日たっていない（UTC の日付）・書く物の sha が印と違う（印と同じ空白を畳む sha で照らす）・dir が空でない・dir がリポジトリの中。

## Change impact

- 印の sha の計算（`_lib_gate_pin._sha`）を変えたら、この道具の照合も同じ関数を使っているので一緒に変わる。

## Audience-specific notes

### For AI agents（次担当）

- 2026-12-04 の読み（ACD-1.5）は、統合がこの道具で dir を作ってから指示文を渡す。

### For human engineers（新卒レベル）

審査の 1 回きりの読みに渡す資料を、取り違えずに用意するための道具。

### For third parties / auditors

読み手に何を渡したかは、道具が出す 3 つの file の sha256 で後から確かめられる。
