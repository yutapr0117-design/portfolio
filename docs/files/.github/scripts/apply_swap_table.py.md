---
file: .github/scripts/apply_swap_table.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-27
canonical-ref: docs/architecture/acd-1.7-trials/swap-to-1.7/README.md (その日の順と限り)
---

# .github/scripts/apply_swap_table.py

## What

出す版を 1.4 から 1.7 へ替える日に、外向きの 25 冊の文を対応表（3,201 か所）で書き替える道具。それまでは予行だけに使い、いまの冊に表の何割が当たるかを出す。

## Why

1.7 は条の番号も中身も 1.4 と違う。番号の付け替えだけでは、番号が正しく文が偽になる。表は替えた後の文まで持つが、冊は毎日動くので、当たらなくなった行を早く知る必要がある（2026-12-27・統合の頼み）。

## How (usage)

```bash
python3 .github/scripts/apply_swap_table.py                      # 予行（何も書かない）
python3 .github/scripts/apply_swap_table.py --list               # 人が読む行を並べる
python3 .github/scripts/apply_swap_table.py --map <path> --apply # 書く（ACD-1.7.txt が在る日だけ）
python3 .github/scripts/apply_swap_table.py --refresh            # 動いた冊に表を合わせ直す（冊は書かない）
python3 .github/scripts/apply_swap_table.py --self-test          # 架空の冊での対照
```

終了コード: 0 = 人が読む行が無い、1 = 在る、2 = 読めない・まだ書いてはいけない。

## Constraints

- 元の字が 1 か所だけ在る行だけを当てる。無い・2 か所以上・重なる行は、当てずに並べる。
- `--refresh` は、冊の側の変更と替える側の変更が別の所に在る行だけを合わせ直す。重なる行は変えずに並べる。行の `at` は最後に当たった main の commit。
- 件数や採用の事実を言う行（数を測り直す）は当てない。表の値は、表を作った日の物だから。
- 番号の付け替えは、表を当てる前の字の上で決める。表が直した番号を、もう 1 度付け替えないため。
- `--apply` は、`LICENSES/ACD-1.7.txt` と `--map` が無ければ止まる。

## Change impact

`renumber_refs.py` の `classify` と `spans_to_skip` をそのまま使う。あちらの分類を変えたら、自己検査と予行を回し直す。

## Audience-specific notes

- 統合: 冊を大きく直した後に予行を回し、当たる割合が下がっていれば、直した人に表の行の直しを頼む。

## Touch points

- `docs/architecture/acd-1.7-trials/swap-to-1.7/`（表と読む冊）・`.github/scripts/_lib_clause_map.py`（対応表の読み）・`.github/scripts/_lib_swap_refresh.py`（合わせ直し）

## Related

- `docs/files/.github/scripts/renumber_refs.py.md`
- `docs/files/.github/scripts/compose_clause_map.py.md`
