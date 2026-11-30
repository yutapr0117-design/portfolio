---
file: .github/scripts/measure_descriptor_carryover.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.4-CHANGELIST.md (E10 の項・記述子の作り方) / .github/scripts/checks_license_surfaces.py (Check 451d / 451e)
---

# .github/scripts/measure_descriptor_carryover.py

## What

**前版の機械可読記述子（`ACD-<版>.machine.json`）が `clause` で引く条のうち、新版で本文が変わった条を列挙する道具。**
条ごとに「新版に在るか」「本文が同じか」と、変わっていれば一致度（difflib の ratio）を出す。

## Why

新しい版の記述子は前版を下敷きに作る。**番号が同じでも内容が変わった条をそのまま持ち越すと、記述子が条文と食い違う**
（Check 451d は条の存在しか見ない）。2026-11-01 に 1.3 → 1.4 を手で当てて 4 条が該当した（portfolio-25 の依頼で道具化）。
道具で回すと、引かれている 23 条すべてを比べて **5 条**（§4.2 / §4.3 / §8.1 / §8.4 / §16.4）が出た —— §16.4 は同日に
外部レビューを受けて直した条で、手作業の後に変わったもの。

## How

```sh
python3 .github/scripts/measure_descriptor_carryover.py          # 最新の記述子の版 → 現行草案（どちらも導出）
python3 .github/scripts/measure_descriptor_carryover.py 1.3 1.4  # 版を指定
python3 .github/scripts/measure_descriptor_carryover.py --self-test  # 合成記述子の両入口対照
```

同じ JSON object に同名メンバーを持つ記述子は、共有 `loads_descriptor` で情報を捨てる前に拒む。重複名のある入力で持越し件数を出さず、stderr と非0で停止する。別 object の同じ条への参照は従来どおり条ごとにまとめる。

## Constraints

- **Check ではない**。変わった条の事実を述べ直すかは判断である。
- 本文は区切り線（`-` × 80）より後。一致度 0.5 未満は「別の条になっている可能性」として印を付ける。
- 末尾の `END OF TERMS` 以降は条文の比較へ含めない。末尾の注記の変更だけで最終条を変更扱いにしない。
- 版名・記述子の `version`・旧版の引用先の存在を照合する。空の記述子、文字列の条番号でない `clause`、
  空の本文・空の条・重複条番号・凍結pointerだけの入力は、照合不能 (exit 2) とし比較表を出さない。
- 版を省く場合は作業中の草案が1つであることを求める。複数から黙って1つを選ばない。
- 正常な比較のexit 0は測定の完了を示す。変更・削除した条の事実をそのまま持ち越せるという承認ではない。
- 記述子の版・clause の型・非空性は `_lib_descriptor_references` で検証する。共有readerは出現順と重複を
  保ち、この道具の `cited` だけが従来どおり重複を除いて番号順にする。延べ件数を使う section4c と混同しない。
- `--self-test` は架空本文・記述子で20条件を両測定入口へ通す。既存 Check 489 からも実行する。
- 一致度は引用差分と共通の `_lib_clause_similarity.clause_similarity()` を使う。文字の頻度による autojunk を無効にし、長い条の先頭の小変更を大変更と誤分類しない。数値が高くても法的効果が同じとは限らないため、変更された条は従来どおり全件を列挙する。

## Change impact

記述子の形（`clause` の key 名）を変えたら `cited()` も合わせる。

## Audience-specific notes

- **AI**: 新しい版の記述子を作る直前に回し、出た条ごとに前版の事実を本文に当て直す（451e の §6 / §8 / §9 要求と合わせて）。
