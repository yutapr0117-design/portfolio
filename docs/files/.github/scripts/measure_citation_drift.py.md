---
file: .github/scripts/measure_citation_drift.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.2-CHANGELIST.md (条項の対応表) / LICENSES/ACD-1.0.submission.md (SUBMISSION-TARGET) / .github/scripts/checks_license_dossier.py (Check 472)
---

# .github/scripts/measure_citation_drift.py

## What

**提出側の文書が引く条の、版をまたいだ本文の変更を測る道具。**
条番号ごとに 2 つの版の本文を比べ、**消えた / 番号は在るが本文が変わった / 空白正規化後の本文が同一**に分ける。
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
- 本文は `moved_clauses.clauses` で条だけを切り出し、空白正規化後の完全一致で変更の有無を分ける。一致度が 0.97 を超えても、短い否定・条件・句読点の変更は変更一覧へ残す。`difflib` の一致度は再読の目安であり、法的効果の同一性を判定しない。条番号・次章の見出し・終端の語は比較に含めない。1.3 → 1.4 で §11 の見出しが変わっても、本文が同一の §10.5 を変更扱いにしない。`python3 -m doctest .github/scripts/measure_citation_drift.py` でこの凍結本文の対照を実行できる。
- 条番号は識別子全体を読む。ドシエの `§1.104` の先頭を ACD `§1.10` として数えず、英字の接尾辞や追加の小数部も途中で切らない。小文字の `section N.M` と小項目つきの `§N.M(a)`、文末の `See §1.10.` は読める。`python3 -m doctest .github/scripts/measure_citation_drift.py` で境界例を確認できる。
- **定義は語で照合**する ——番号で推測すると**並べ替えの向きを間違える**

`cited_lines()` は別の条と無い条を引く行を返す。`prepare_version_freeze.py --report` がそれを面ごとに出す。

## Constraints

- **Check にしない。** 「意味が変わった」の閾値は判断であり、**正当な改訂まで RED にする**
  （E4 が §6.4 の文言を直したような場合）。**道具として手で回し、出た一覧を人が当たる。**
- 公開アーカイブの取得は不要（リポジトリ内で完結する）

## Change impact

**版を確定させる日に必ず 1 回回す**（`ACD-1.1-CHANGELIST.md` §0.13 の確定手順）。
**出力の「別の条」印（一致度 0.15 未満）は、引用元と現行本文を読み直す起点である。** 一致度だけで引用の誤りや法的効果の違いを確定しない。変更一覧は、本文の小さな違いも省略せずに列挙する。

`python3 .github/scripts/measure_citation_drift.py --self-test-classification` は実際の集計入口に一時資料を渡す8対照を実行する。凍結した §7.2 を基に否定の追加・除去、条件、句読点、大きな変更を残し、同一本文・空白・折返しだけの差を除くことを Check 489 から確かめる。凍結本文と過去の測定記録は変更しない。

## Audience-specific notes

- **審査者**: 我々が提出前に自分の引用を機械で当て直していることの証跡である
- **後任 AI**: **「番号が同じ」を「同じことを指す」と読まないこと。** それがこの道具の存在理由である
