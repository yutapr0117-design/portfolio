---
file: .github/scripts/_lib_swap_refresh.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-28
canonical-ref: docs/architecture/acd-1.7-trials/swap-to-1.7/README.md
---

# .github/scripts/_lib_swap_refresh.py

## What

出す版を替える日の対応表を、動いた冊に合わせ直す部品。元の字・いまの字・替えた後の字を語の単位で突き合わせる。

## Why

冊が直るたびに表の行が当たらなくなる。手で直すと、冊を直した人の変更が、替えた後の字から落ちる。

## How (usage)

`python3 .github/scripts/apply_swap_table.py --refresh` から呼ぶ。対照は doctest（Check 512 が回す）。

## Constraints

- 2 つの変更が同じ所に触るか、接していれば決めない。人へ渡す。
- 端の字が書き替わった行、作った日の木に無い行も、人へ渡す。

## Change impact

語の切り方（TOKEN）を変えると、合わせ直せる行が変わる。

## Audience-specific notes

- 機械層: 冊の側の束が main に入るたびに回すと、外れが溜まらない。

## Touch points

- `.github/scripts/apply_swap_table.py`・`docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz`

## Related

- `docs/files/.github/scripts/apply_swap_table.py.md`
