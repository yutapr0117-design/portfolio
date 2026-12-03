---
file: .github/scripts/_lib_reasons_sheet.py
audience: ai, human, auditors
last-updated: 2026-12-03
canonical-ref: .github/scripts/checks_license_stated_counts.py / LICENSES/REASONS-1.0-TO-1.4.md / LICENSES/ACD-1.2-CHANGELIST.md / LICENSES/ACD-1.3-CHANGELIST.md / LICENSES/ACD-1.4-CHANGELIST.md
---

# .github/scripts/_lib_reasons_sheet.py

## What

Check 498 (j2) が使う読み口。英文の理由の 1 枚 `LICENSES/REASONS-1.0-TO-1.4.md` の各項が、ACD-1.1〜1.4 の変更一覧の和と 1 対 1 に当たるかを見る（議題 62・2026-12-03）。

## Why

1 枚は各版の変更一覧から写すだけで、新しい主張を足さない約束で作った。写しの抜け・余り・言い換えは、Check が数と文を照らさなければ誰も気づかない（`SUBMISSION-MATERIALS.md` の 0d の逆側）。

## How

- `change_items(header)` は草案の冒頭の "Changes in this draft, relative to ACD-1.N:" の後の `    * ` の箇条を読み、空白を畳む。箇条の後の段落は最後の項に入れない。
- 1.2〜1.4 は各 `ACD-1.N-CHANGELIST.md` の「付録: 確定時点の草案ヘッダ（逐語）」から読む。
- 1.1 の箇条は `809e66b6d^` の `ACD-1.1-DRAFT.txt` にしか無い。CI は浅い clone で履歴を読めないので、箇条の文をつないだ SHA-256 を定数に持ち、1 枚の 1.1 の項を同じ形でつないで照らす。
- `problems(licenses)` は、番号の抜け・余り・文の食い違い、在る項を指さない link、errata の表に無い E 番号、1 枚が名乗る件数と実数の食い違い、後の版を名指さない「reverted in」を返す。

## Constraints

- 文の一致を見るだけで、理由の当否や英訳の正しさは判定しない。
- 1.1 の定数は凍結した歴史の文から作った。1 枚の 1.1 の項を直すなら、源の箇条（`git show 809e66b6d^:LICENSES/ACD-1.1-DRAFT.txt`）と同じ文にする。
- ADVISORY。BLOCKING に上げるのは 1 週ほど誤検出が無いのを見てから合議で決める。

## Change impact

1 枚の項の書式（`- <a id="v14-17"></a>**1.4#17** — <逐語>`）か付録の見出しを変えるときは、この読み口と一緒に直す。1.5 を確定したら、1.4 → 1.5 の箇条を同じ形で足す（1.0 → 1.4 の行は残す）。

## Audience-specific notes

- 実装者: 項を照らす源は tree の付録と 1.1 の定数だけ。git の履歴を読む形に戻すと CI で黙る。
