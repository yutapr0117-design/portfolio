---
file: .github/scripts/measure_quote_drift.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.1-CHANGELIST.md (§0.13 確定手順) / .github/scripts/measure_citation_drift.py (条番号の意味の drift を測る姉妹の道具)
---

# .github/scripts/measure_quote_drift.py

## What

**提出側の文書がライセンス本文を逐語で引いている箇所が、出す版の本文にもまだ在るかを測る道具。**
外向きの文書（`measure_clause_overlap.py` の `_OUTWARD` から導出）から 40 字以上の引用を取り、省略記号で断片に分け、**旧版の本文に在り新版の本文に
無い断片**を列挙する。

## Why

新しい版を出すなら、提出物の逐語引用は**出す版の文面と一致しなければならない** —— 引用が現物と違う
提出は、審査者が最初に気づく種類の誤りである。`measure_citation_drift.py` は「引いた条番号の意味」を
測るが、**逐語の文がまだ在るか**は見ない。確定手順 §0.13 はこれを手で回していた（portfolio-25 の依頼で
2026-11-01 に道具化）。

## How

```sh
python3 .github/scripts/measure_quote_drift.py            # 1.0 → 現行草案（導出）
python3 .github/scripts/measure_quote_drift.py 1.0 1.4    # 版を指定
```

引用の取り方は、**段落の中で隣り合う引用符の組をすべて取る**形。開閉を判定しない。以前は行単位と段落単位（40 字以上）の和集合だったが、同じ段落の短い引用（`"10.5 and 16.5"`）の閉じ引用符を開始と取り違えて対応が 1 つずれ、`submission-osd.md` の §4.3 の逐語を落としていた。本文の語が変わっているのに 1.3 → 1.4 が 0 件と報告し、2026-11-04 に `measure_clause_overlap.py --compare` の 5 語照合と食い違って判明した。隣り合う組をすべて取ると引用の外側の文も断片になるが、「旧版の本文に逐語で在る」ことを要求するので誤検出にはなりにくい。

## Constraints

- `--self-test` は別行・同じ行の重複・折り返した引用の3対照と既存の書式・引用符のdoctestを実行し、Check 489にも接続する。

- **Check ではない**。旧版の引用だと明示して残すのが正しい場合もあり、それは判断である。手で回し、出た一覧を人が当たる。
- 本文は区切り線（`-` × 80）の後を読む。区切り線が無い 1.0 は全文。
- 曲がった引用符も ASCII の引用符と同じ境界として読み、引用内の対になった強調・code 記号を表示上の文に戻してから照合する。単独の記号は削除しない。
- 同じ断片でも別の行の出現を残す。最初の行が旧版を明示していても、別の行の古い引用まで確認済みとして落とさない。同じ行・同じ断片だけを重複除去する。
- `python3 -m doctest .github/scripts/measure_quote_drift.py` で、強調・code・曲がった引用符、短い引用が先行する場合、同文の別行への出現を対照する。

## Change impact

走査先は `_OUTWARD` から導出するので、外向きの文書を足すときはそちらの定義を変える。5 面の決め打ちだった間は `SUBMISSION-MATERIALS.md` も想定問答も見ておらず、1.3 → 1.4 の 12 件中 11 件が報告に出なかった（2026-11-04 実測）。導出が壊れて `SUBMISSION-MATERIALS.md` が走査先から消えたら止まる。

## Audience-specific notes

- **AI**: 版確定の日（§0.13）に回し、出た断片ごとに「新版の文面へ直す」か「旧版の引用と明示する」かを決める。
- **監査人**: 結果は確定手順の記録に残す。件数は版と面で変わるので、ここには書かない。
