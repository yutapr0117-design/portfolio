---
file: .github/scripts/compare_objection_rows.py
audience: ai, human, auditors
last-updated: 2026-12-09
canonical-ref: LICENSES/ACD-1.0.objection-map.md (照らす表) / LICENSES/ACD-1.6-CHANGELIST-3.md (議題 106 の決定)
---

# .github/scripts/compare_objection_rows.py

## What

objection-map の表（### の見出しごと）を縮める前と後で、行ごとに突き合わせる: (i) 行の集合（前後の行は Objection / Statement の列の文字列で組にする —— 空白を均す・同じ文字列は表の中の順）—— 行を落とさない・表をまたいで動かない、(ii) 判定（3 列目の頭の太字）、(iii) Record の列の #N と §1.NN の集合。

## Why

議題 106 (c′)（2026-12-09）で、3 つの表の行を全部残したまま「原文の引用・誰・いつ・判定・1 文」に縮め、長い理由づけを別の file へ移す。統合の条件 (5)「判定の列の前後を機械で突き合わせる（ドシエの自己申告にしない）」を道具で持つ。

## How

`python3 .github/scripts/compare_objection_rows.py <前> <後>` —— 違いを並べ、違いが在れば rc=1。`--reasoning <理由の file>` を足すと、判定の列が理由の file の `#o<n>` へリンクする行（縮めた行）だけ、`### O<n>` の節が前の判定の列の全文を無改変で持つかを照らす（id だけの行は節を求めない）。列は見出しの名で読む（議題 106 の後の形の先頭の id の列でずれない）。`--self-test` は 6 件（縮めただけ・判定の入れ替え・記録の番号の落とし・表をまたぐ移動・id の列と理由の file の後の形・理由の節の改変）。

## Constraints

縮めた 1 文が原文の言い換えか我々の判定か（条件 (6)）は読めない —— ドシエの比べ読みと 472n。判定の太字の無い行（第 3 表の多く）は判定を照らさない。

## Change impact

表の列の名（Record）や鍵の取り方を変えるなら tables() を直す。

## Audience-specific notes

- **ドシエ**: 表ごとの PR の本文に、この道具の出力（違い 0）を貼る。
