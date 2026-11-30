---
file: .github/scripts/measure_citation_drift.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.2-CHANGELIST.md (条項の対応表) / LICENSES/ACD-1.0.submission.md (SUBMISSION-TARGET) / .github/scripts/checks_license_dossier.py (Check 472)
---

# .github/scripts/measure_citation_drift.py

## What

**提出側の文書が引く条が、版をまたいで意味を変えていないかを測る道具。**
条番号ごとに 2 つの版の本文を比べ、**消えた / 番号は在るが本文が変わった / 実質同一**に分ける。
**定義の写像は番号ではなく定義語（`"X" means`）で引く。**

## Why

**Check 472 は「引いた条が提出対象の版に*存在するか*」しか見ない。**
**存在するのに意味が違う場合を、それは捕まえられない。**

2026-09-19 の実測で、**§1 の定義は並べ替えで番号が入れ替わっていた** ——
`§1.4`（*You* のつもりで引いている）は次版では *Dedicator* を指す。**番号は在るので 472 は通る。**
**その朝に書いた対応表は「§1 は番号を動かしていない」と述べており、誤りだった** ——
**比べたのが「番号の集合」で、動いたのは「中身」だったから。**

## How

- 対象は外向きの文書（`measure_clause_overlap.py` の `_OUTWARD` から導出・`measure_quote_drift.py` と同じ走査先）。4 面の決め打ちだった間は想定問答と申請日の 1 枚が引く条を見ていなかった。引数なしは 1.0 → 現行草案
- 本文は `moved_clauses.clauses` で条だけを切り出し、`difflib` の一致度で分類（0.97 超を実質同一）。条番号・次章の見出し・終端の語は比較に含めない。1.3 → 1.4 で §11 の見出しが変わっても、本文が同一の §10.5 を変更扱いにしない。`python3 -m doctest .github/scripts/measure_citation_drift.py` でこの凍結本文の対照を実行できる。
- 条番号は識別子全体を読む。ドシエの `§1.104` の先頭を ACD `§1.10` として数えず、英字の接尾辞や追加の小数部も途中で切らない。小文字の `section N.M` と小項目つきの `§N.M(a)`、文末の `See §1.10.` は読める。`python3 -m doctest .github/scripts/measure_citation_drift.py` で境界例を確認できる。
- **定義は語で照合**する ——番号で推測すると**並べ替えの向きを間違える**

`cited_lines()` は別の条と無い条を引く行を返す。`prepare_version_freeze.py --report` がそれを面ごとに出す。

`rewritten_lines()` は同じ番号のまま大きく書き直した条を、比較する版の名なしに引く行を返す。版の名は `measure_quote_drift.names_version()` と共有する。`§1.4` や `Section 1.4` の条番号だけで「版 1.4 の説明」と見なして読み直し候補から外さない。明示的な版名を持つ行の扱いは変えない。

## Constraints

- `--self-test` は条番号・本文境界の doctest を実行する。Check 489 が実測コマンドに加えてこの対照を回し、凍結本文の同一条を次章見出しの差で変更扱いにしないことを確認する。

条番号の抽出は `measure_section4c.internal_references` と共有し、列挙の先頭だけでなく Oxford comma の末尾や範囲の中間も読む。`Section(s)` と `§` の参照を扱い、節をまたぐ範囲は比較元にある条で照合する。逆向きなど読めない範囲を未参照として落とさず、未測定として止める。`CITE` は表示する文脈の先頭位置に使い、列の抽出には使わない。

- **Check にしない。** 「意味が変わった」の閾値は判断であり、**正当な改訂まで RED にする**
  （E4 が §6.4 の文言を直したような場合）。**道具として手で回し、出た一覧を人が当たる。**
- 公開アーカイブの取得は不要（リポジトリ内で完結する）

## Change impact

**版を確定させる日に必ず 1 回回す**（`ACD-1.1-CHANGELIST.md` §0.13 の確定手順）。
**出力の「別の条」印（一致度 0.15 未満）は、引用を書き換えないかぎり必ず誤りになる。**

## Audience-specific notes

- **審査者**: 我々が提出前に自分の引用を機械で当て直していることの証跡である
- **後任 AI**: **「番号が同じ」を「同じことを指す」と読まないこと。** それがこの道具の存在理由である
