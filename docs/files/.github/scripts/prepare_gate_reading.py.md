---
file: .github/scripts/prepare_gate_reading.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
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
- `--self-test-publication`: 実際のゲートの内容を開かず、合成3文字列で資料の配置と失敗時の保持を確かめる。Check 489 もこの対照を実行する。

3つの資料を出力先と同じ filesystem の一時 dir に書き、全部が完成してから dir 全体を指定先へ置く。完了の表示・sha256・A/Bの指示文は、その配置の成功後にだけ出す。2番目や3番目の書込みが失敗しても、指定先に1つ目だけを残さない。存在しなかった指定先は存在しないまま、元から空だった dir は空のままにし、一時 dir は片付ける。

## Constraints

資料を作る前にも確定の道具と同じ履歴関数を使い、固定後の本文・一覧の変更と、過去に記録した結果を確認する。結果を消して現行 marker を `none` に戻した場合や、本文を変更後に元へ戻した場合は止める。先に `git rev-parse --is-shallow-repository` で完全な履歴を要求し、浅いcloneの先端に結果が無いだけの状態を未使用とは判定しない。Gitの実行失敗、履歴の不正・欠落も停止理由として返す。Check 504b の7対照は一時gitリポジトリだけを使い、実際の門・結果・読み手には触れない。

- 出力先は実行元だけでなく、別の Git checkout・linked worktree・bare repository・Git 管理領域の外でなければならない。存在しない出力先は最も近い既存の親から確認し、symlink は解決した先を使う。継承した Git 用の環境変数で別の場所を調べず、Git の実行失敗や壊れた管理情報も停止理由にする。これは書込み前の場所の確認であり、読み手のアクセス権限や検査後の他プロセスの変更を制御するものではない。
- `--check` と `--out` は択一。未知のオプション・余分な位置引数・引数不足・不正な `--as-of` を、資料の読込みや書込みより前に exit 2 で拒否する。`--dry-run` は対応するオプションではなく、書込まない確認には `--check` を使う。
- `--argument-self-test` はこのコマンドと `renumber_refs` の実 CLI 28対照を合成9.8/9.9資料だけで行う。正式な読み手・固定本文・読了記録には触れない。

- 読み手（agent）を起動しない。予行の読みは作らない。結果（GATE-RESULT）を書かない。
- 指示文は A / B 各 1 つで、空でなく、それぞれ `<DIR>` を持つ必要がある。欠落・重複・別の席・置換先の欠落は、`--check` でも資料の書込み前でも停止する。固定の SHA が一致しても、指示文の構造が正しいとは限らない。
- 止まる: GATE.md が無い・結果が既に在る・印が崩れている（Check 504）・固定から days 日たっていない（UTC の日付）・書く物の sha が印と違う（印と同じ空白を畳む sha で照らす）・dir が空でない・dir がリポジトリの中。
- 一時 dir の書込みや指定先への配置に失敗した場合も STOP / exit 1 とし、完了の指示文を出さない。並行して非空になった指定先は置き換えない。
- 配置は標準ライブラリの [Path.replace](https://docs.python.org/3/library/pathlib.html#pathlib.Path.replace) / [os.replace](https://docs.python.org/3/library/os.html#os.replace) による同一 filesystem の dir 置換を使う。Linux/POSIX 上で検証する。電源断への永続化、成功後の変更、他プロセスによる親ディレクトリ自体の変更を保証するものではない。

## Change impact

- 印の sha の計算（`_lib_gate_pin._sha`）を変えたら、この道具の照合も同じ関数を使っているので一緒に変わる。
- previous の版は、印と一致した CHANGES 冒頭の比較元から決める。SUBMISSION-TARGET が欠落・重複・別版なら停止し、暗黙の 1.0 を使わない。FREEZE-DATA の完了した表が一つで、追加の未閉じ marker が無く、その表の一意の行と比較元の全文 SHA-256 が一致し、区切り線の下に本文が在ることも要求する。Check 504b が正常・版違い・本文/ヘッダの破損・重複や未閉じの凍結表などの一時データ 13 例で照合する。

## Audience-specific notes

### For AI agents（次担当）

- 2026-12-04 の読み（ACD-1.5）は、統合がこの道具で dir を作ってから指示文を渡す。

### For human engineers（新卒レベル）

審査の 1 回きりの読みに渡す資料を、取り違えずに用意するための道具。

### For third parties / auditors

読み手に何を渡したかは、道具が出す 3 つの file の sha256 で後から確かめられる。
- 2026-12-25（機械層・固定の予行）: 門の読み手に渡す一覧と GATE-PIN の sha は `_lib_draft_counts.gate_list` で作る。題の行が 1.4 との差を名乗る 1.7 の一覧に、1.6 からの変更の冊 88 行が差し込まれていた（議題 173 の「比べる相手は 1.4 だけ」と食い違う）。
