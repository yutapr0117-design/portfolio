---
file: .github/scripts/renumber_refs.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/CLAUSE-MAP-1.4-1.5.tsv (条の対応) / LICENSES/ACD-1.5-CHANGELIST.md (合議の記録・議題 20)
---

# .github/scripts/renumber_refs.py

## 参照を書き換える境界

条番号の終端を確認し、`§2.71` を `§2.7` として途中だけ書き換えない。ダッシュ・or・小項目の省略形（`§5.2(a)–(c)`）を含む範囲や列は全体を `many` として残す。折り返しの前にある版の名も同じ段落の文脈として読む。引用・コードブロック、`.md#anchor` を含む文書への参照、識別できる他の法令・ライセンスへの参照は自動変更しない。対応表の小項目に空の移行先があるときは `gone` のままにし、親条の行き先で置き換えない。

コードブロックはインラインの引用より先に全体を保護する。開きより長い閉じ fence も認め、閉じていないときはファイル末尾まで保護する。`memo.md §1.206 and §2.7` のように先頭が ACD の条番号に見えない参照列でも、後続を同じ文書の番号として保持する。ブロックや参照列の後の独立した ACD の参照は通常どおり移行できる。

Check 472 は `rewrite_regressions()` で、この保護と、単独の移行可能な条番号が変わる対照を検査する。番号を変えた後の説明の意味が正しいことまでは証明しない。

## What

提出対象を替える日に、ドシエの条番号を CLAUSE-MAP で書き換える下書き。引用を one（行き先が 1 つ）・many・gone・versioned（同じ文の手前で版を名乗る）・quoted（引用の中）に分け、`--apply` は one だけを書き換える。

## Why

1.5 は番号を総替えした。提出対象を 1.4 から 1.5 へ替えると、入口・材料・想定問答の約 2,000 の条番号が別の条を指す。手で直すと、1 対 1 の行で写し間違え、1 対 n の行で判断を落とす。

## How (usage)

別ライセンスの名は単語の境界で読む。OSD の基準から ACD の条への対応や、ACD が主語となる比較文には、その前の他ライセンス名を掛けない。共通判定を読み合わせ表も使う。実際の Apache・MPL・MIT 等の参照、別文書の節、逐語引用は移行対象にしない。

```bash
python3 .github/scripts/renumber_refs.py 1.4 1.5 LICENSES/ADOPTING.md
python3 .github/scripts/renumber_refs.py 1.4 1.5 --apply LICENSES/ADOPTING.md
```

終了コード: many か gone が残れば 1、無ければ 0、対応表を読めなければ 2。

## Constraints

- 対応表は `_lib_clause_map.read_clause_map` で全行を検証する。数字だけを部分的に読む行、重複した左欄、空の右欄、空表は終了値2で止め、引数の文書を1つも書き換えない。部分名・小項・`—` の既存の対応は保つ。
- 行頭0〜3空白で始まる backtick / tilde の fenced block は、開始・終了の文字と長さを追って quoted として保護する。短い fence・別の文字・後続の語や NBSP がある行で途中終了しない。閉じ側の後続は空白とタブだけを認める。未完のブロックは末尾まで保持する。引用内の条番号と、ブロックの前後の説明文の条番号を区別する。
- この範囲は Markdown 全体の構文解析ではない。入れ子のリストや blockquote の構造、インデントだけのコードは自動で判定しない。quoted の見本を新しい版へ更新する場合も、人が元の記録・引用か現行の説明かを確認する。
- `--self-test-fences` は一時文書14対照を実 run へ渡し、CI の Check 489 で引用保持と通常変換の両方を確認する。実資料をCIで書き換えない。

- 外部ライセンス・法令・Markdown 文書・文書内の節を指す番号は除外する。ACD の条と同じ番号でも書き換えない。
- 範囲（`to`・`through`・`〜`・`–`・`-` 等）や複数条の列はまとめて `many` として残し、片端や途中の条だけを自動更新しない。`§1.3a` や長い節番号の一部も条番号として扱わない。
- 小項目に行き先の無い専用行がある場合は `gone` を維持し、親条の対応へ戻さない。
- `python3 -m doctest .github/scripts/renumber_refs.py` で除外対象・数字の境界・列と範囲の取り込みを再現できる。
- 番号しか見ない。条の中身が変わった文（言い換え）が新しい条についても真かは、人が読む。
- 版の名乗りは同じ文の手前だけを見る（。 ; | で切る）。名乗りが前の文に在る引用は one に数えるので、下書きを読んでから `--apply` する。

- 提出対象を替える日に、読み終えた file だけ frontmatter の `clause-numbers` を新しい版にする（Check 472q が、提出側の面の名乗りを SUBMISSION-TARGET と照らす）。書き換えた file に当て直すと 2 度写すので、残りの many / gone は書き換える前の版に当てて数える（`git show <直前>:LICENSES/…`）。

## Change impact

文書を書き換えるのは `--apply` のときだけ。書き換えた後は 470・470b・470c・472・471 が条番号と引用を照らす。

## Audience-specific notes

- **新卒**: 一覧の [many] と [gone] の行だけを人が決める。
- **監査人**: 書き換えは対応表の 1 対 1 の行だけで、対応表そのものは両向きの被覆を Check 468n が BLOCKING で見る。
- **エンジニア**: 実資料への書換えは CI で回さない。Check 468 の合成対照だけが、一時ディレクトリの架空の9.8→9.9で CLI の停止と正常な書換えを確かめる。

## Touch points

`LICENSES/CLAUSE-MAP-*.tsv` を読み、引数の file を（`--apply` のとき）書き換える。

## Related

- `.github/scripts/clause_ref_lint.py`（版を名乗らない曖昧な条番号）
- `.github/scripts/moved_clauses.py`（判定した後に動いた条）
