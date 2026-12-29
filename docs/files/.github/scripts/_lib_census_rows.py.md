---
file: .github/scripts/_lib_census_rows.py
audience: ai, human, auditors
last-updated: 2026-12-29
canonical-ref: .github/scripts/census_decision_statements.py (re-export) / .github/scripts/checks_license_stated_counts.py (Check 498 (h)/(h2)) / LICENSES/READ-THREADS*.txt / LICENSES/THREAD-CANDIDATES*.txt
---

# .github/scripts/_lib_census_rows.py

## What

未読スレッドの census が使う 2 つの一覧 —— 読了（`LICENSES/READ-THREADS*.txt`）と候補（`LICENSES/THREAD-CANDIDATES*.txt`）—— の file を選び（会話の始まりの年で 2010 を境に 2 冊）、行（日付・件名）を読み、母数と読了の入力が揃って現行の定義で読めるかを確かめる関数群（`split_files`・`split_file_for`・`split_rows`・`read_rows`・`candidate_rows`・`_list_rows`・`reading_inventory_problems`）。

## Why

`census_decision_statements.py` が 978 行で Check 52 の advisory（950）を越え、BLOCKING の Check 365（1,000 行）まで 22 行だった（2026-12-03）。census は採掘と統合が毎日回し、別の AI の PR も足す道具なので、1,000 行に当たると誰の PR も止まる。一覧の読み書きの関数は会話の切り方・決める側の判定と変わる理由が違うので、まとまりとして分けた（予算表に書いてあった「次に伸びたら」の分け方の 1 つ）。

## How

- 関数の中身は census に在ったときのまま。census の `REPO`・`title_key`・`FP_LINE`・`definition_fingerprint` は呼ぶたびに `_host()` で census から引く（`_lib_census_inputs.py` と同じ形・循環 import を避ける）。census が `__main__` で走っていればその module を、そうでなければ import した module を使う。
- census は同じ名を re-export するので、`from census_decision_statements import read_rows, candidate_rows …` の利用側（Check 498 (h)/(h2)・gate_6c の `_lib_freeze_gates`・`_lib_census_inputs`）はそのまま動く。
- `candidate_rows` の source は census の定義の指紋（`definition_fingerprint`・THREAD-CANDIDATES の見出し）に入るので、1 字も変えずに移した。移した前後で指紋（`f9fd1106a4ee3996`）・読了 950 行・候補 861 行・`reading_inventory_problems()` = 空が同じことを確かめた。

## Constraints

- 一覧の点検でも `_split` を使い、開始日と正規化した件名で同じ会話を特定する。読了時刻が違う 2 行を許すと、`read_throughs` で後の行が先の行を上書きし、行の順で未読の判定が変わる。重複したときは原文と読了記録を確認して 1 行に戻す。新しい時刻を自動では選ばない。
- 時刻は省略できる。末尾の列が UTC の時刻の形（分または秒まで）なら、実在する日時かを確認する。それ以外のタブは従来どおり件名の一部として扱う。時刻だけで空の件名を補わない。
- census を単体で一時の dir へ写して回す自己検査（`_selftest_topic_wrapping.py`・`_selftest_round_boundary.py`）は、この file も一緒に写す（写す一覧に足した）。新しく census を写す自己検査を書くときも同じ。
- ここで census の名を import 時に引かない（census が import するので循環する）。

## Change impact

一覧の形（`日付<TAB>件名`・`# census-definition:` の見出し・2010 の境）を変えるときは、ここと census の `threads`（書く側）を同じ commit で直す。`candidate_rows` の source を変えると定義の指紋が動くので、`threads --pin` で一覧の見出しを書き直す（Check 498 (h2)）。

## Audience-specific notes

- 採掘・統合: 使い方は変わらない（`census_decision_statements.py threads` / `record_read.py`）。
- 機械層: census がまた 950 行に近づいたら、次は `threads`（約 200 行）と規則・レビュー不在（`rules` / `noreview`）で分ける。

2026-12-07: READ-THREADS の行に任意の 3 列目「どの通まで読んだか」（UTC の時刻）。record_read が書き（`--through`・省けば写しの最後の通）、読了の後に届いた通を読んだときは行の 3 列目だけを進める。census の threads は「読了の後に届いた通のある会話」と「3 列目の無い読了の行」を数え、ゲート 6c は前者が在れば止める（§1.522 の Apertus のスレッドの 5 通目が「読んだ」に隠れた型）。
