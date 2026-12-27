---
file: docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz
audience: ai, 監査人, 次のセッションの実装者
last-updated: 2026-12-27
canonical-ref: docs/architecture/acd-1.7-trials/swap-to-1.7/README.md
---

# docs/architecture/acd-1.7-trials/swap-to-1.7/swap.json.xz

## What

外向きの 25 冊の 3,201 か所の対応表（元の字・1.4 と 1.7 の条・種類・理由・替えた後の字）を圧縮した物。作成: Claude（統合 57dc47 の workflow）。

## Why

番号の付け替えだけでは、番号が正しく文が偽になるため。

## How (usage)

`python3 .github/scripts/apply_swap_table.py`（何も付けなければ予行で、何も書かない）。順は docs/architecture/acd-1.7-trials/swap-to-1.7/README.md。

## Constraints

出す版は、替えると決まるまで ACD-1.4 のまま。それまで冊に当てない。

## Change impact

表を直したら、予行を回して当たる割合を見る。

## Audience-specific notes

### For AI agents

替えた後の字は、2026-12-26 の木の前後の文で書いた。冊が動いていれば読み直す。

### For human engineers

提出する文ではない。

## Touch points

- `.github/scripts/apply_swap_table.py`

## Related

- `docs/files/.github/scripts/apply_swap_table.py.md`
