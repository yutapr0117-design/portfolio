---
file: .github/scripts/_lib_rounds_inventory.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/rounds/README.md (在庫の入口) / LICENSES/rounds/INVENTORY-*.md (分冊)
---

# .github/scripts/_lib_rounds_inventory.py

## What

`LICENSES/rounds/` の在庫表（年の帯ごとの分冊 `INVENTORY-1999-2012.md` / `INVENTORY-2013-2019.md` / `INVENTORY-2020-onward.md`）を読み書きする小さな module。

- `BANDS` —— (最初の年, 最後の年, file 名)。帯は年で決まる。
- `inventory_files(rounds)` / `is_inventory(name)` / `band_file(rounds, date)` —— 分冊の一覧、在庫の文書か、日付の帯の分冊。
- `rows(text)` / `all_text(rounds)` —— 表の行、全分冊の本文。
- `insert_row(rounds, key, row, date_re, write)` —— 日付の位置へ 1 行差し込む。
- `self_test()` —— 一時分冊で更新の6対照を実行し、失敗の一覧を返す。Check 465 が呼ぶ。
- `reference_problems(inventory_rows, files)` —— 中身のセルが明示した具体的な受領文の実在と、1 ファイルを指す行の重複を照合する。

## Why

2026-11-23 に在庫表を README から年の帯の分冊へ移した（README が 803 行）。表を読む・書く 4 か所（Check 465・`add_round.py`・`add_law_snapshot.py`・`prepare_version_freeze.py` の拒否の stub）が同じ帯の規則を持つよう、1 か所だけに置く。

## How (usage)

```python
from _lib_rounds_inventory import insert_row
insert_row(ROUNDS, "2008-03", "| 2008-03 | `license-review` | … | `….txt` |", date_re=r"\d{4}-\d{2}")
```

## Constraints

帯の規則はここにだけ書く（Check 465 と 3 つの道具が読む）。帯の境は行の数でなく年で決める。

書込みは POSIX の `flock` が使える環境で行う（PR の検証環境は Ubuntu）。置換で inode が変わる分冊自体でなく、
同じ `rounds` ディレクトリをロックしてから本文を読み、同じ共通部品を使う並行追加を直列化する。
完成した一時ファイルを flush・fsync してから原子的に置換する。権限を保ち、通常の例外では一時ファイルも片付ける。
`flock` が無ければ書込みだけを明示的な `OSError` で拒否し、読取りと `write=False` の下見はその環境でも使える。

保証する単位は一つの在庫分冊の更新であり、原文・mirror・git index・後段同期までの一括更新ではない。
ロックを使わない手編集との排他や、強制終了後の一時ファイルの除去は保証しない。置換前に強制終了すれば元の表を保ち、
置換後なら完成した表が残る。一時ファイルが残った場合は内容を確認して片付ける。

`python3 .github/scripts/_lib_rounds_inventory.py --self-test` で、正常な差込み・読取り/下見・ロック非対応時・
置換失敗・実 OS の書込上限・並行追加を確かめる。以前は二つの追加が正常終了しても片方の行が消え、書込失敗で
既存表を truncate していた。対照は一時ディレクトリだけに書き、実在の証拠と在庫は変更しない。

受領文の名前を全行に要求しない。日付で始まる `.txt` の具体名を backtick で名指したセルだけを照らす。
`{1,2}` や `*` の略記、表の外の変更履歴は展開しない。複数ファイルを説明するセルは、参照先の実在を確かめるが
どれがその行の在庫かを推測して重複扱いしない。Check 465 は件数照合とこの参照照合を両方実行する。

追加する `row` は、`key` と同じ日付を先頭セルに持つ4列の1行に限る。セル内の pipe は `\|` と書き、改行を含めない。`write=False` の下見でも同じ検査を行い、不正な入力は `ValueError` で止める。既存の在庫行は変更しない。`add_round` と `add_law_snapshot` は下見のエラーを、写し・mirror・在庫の最初の書込み前に表示する。

## Change impact

帯を変えるときは分冊の行を移し、Check 465 の帯の外の行の照合が緑になることを確かめる。

## Audience-specific notes

- **実装者**: 新しい帯を足すときは `BANDS` の最後の帯を閉じ、新しい分冊と mirror と LICENSES/README.md の索引の行を足す。

- 2026-12-23（採掘の見つけ）: `insert_row` が同じ受領文の行かどうかを照らすのは、最後の列（中身）の名だけになった。3 つの道具（add_round・add_law_snapshot・discourse_posts）は、そこに受領文の名だけを置く。前は行の全部の列から「拡張子を持つ名」を拾っていたので、venue の `discuss.opensource.org` を file 名と読んだ。そのため discourse_posts の round は、同じ venue の 2 本目から必ず止まった。相手 / 向きの列が引く文書の名（`board-decisions.md` など）も同じ型で止めていた。自己検査に「点を持つ venue と引いた文書の名では止めない」場面を足し、直しを外す mutation（Check 465）を登録した。
