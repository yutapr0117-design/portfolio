---
file: .github/scripts/quote_clause_binding.py
audience: ai, human, auditors
last-updated: 2026-12-04
canonical-ref: .github/scripts/checks_license_quotation.py (470b の面・_OUTWARD470B) / .github/scripts/moved_clauses.py (条の切り出し)
---

# .github/scripts/quote_clause_binding.py

## What

外向きの冊が「§N.M は *"…"* と言う」と引くとき、引用がその名指した条に在るかを照らす道具。組を「結んでいる / 結び違い（同じ版の別の条に在る）/ 版違い（別の版の同じ番号に在る）/ 別の版の別の条 / 他の文書（他のライセンスや法令を名指す文）/ どこにも無い」に仕分けて出す。

## Why

2026-12-04 の機械層の献策（統合が採った・ADVISORY なので合議の外）。審査者が入口と提出の材料で最初に確かめるのは「この条はこう書いてある」の主張で、1 件でも外れると材料全体の信用が落ちる。いまの網は、引用がどの版のどこかに在るか（470b・468a）と、条が在るか（508）までで、名指した条に在るかを見なかった。初回: 審査者が最初に読む冊（REVIEWERS・submission 系・FAQ・QUESTION-INDEX・SUBMISSION-MATERIALS・ADOPTING）の 45 組で結び違い 2（ACD-1.0.submission.md:214 が ACD-1.4 §8.5 として引く文は §8.1 に在る・ACD-1.0.submission-osd.md:241 が ACD-1.4 §1.2 として引く "Work" の定義は 1.4 の §1.3）・版違い 1（QUESTION-INDEX.md:89）。外向きの全部（--all）は 89 組で結び違い 3・版違い 13。

## How (usage)

```bash
python3 .github/scripts/quote_clause_binding.py          # 審査者が最初に読む冊
python3 .github/scripts/quote_clause_binding.py --all    # 外向きの冊の全部（470b の面）
python3 .github/scripts/quote_clause_binding.py --self-test   # 9 対照（Check 489 の表）
```

## Constraints

- 文の版は、文に版の名（ACD-x.y）がちょうど 1 つならその版、無ければ冊の冒頭の clause-numbers: の宣言で決める。決まらない文は見ない。段落の前の文の版は引き継がない（粗い）。
- 発言者・草案・試作・旧版の文脈（氏・wrote・草案・T\d+・旧・前の版 …）の文は見ない。どの版にも無い番号（ドシエの節 §1.133 など）は条でないので見ない。
- 引用の中の引用符（'Work' と "Work"）と太字の印は外して比べる。
- 語が条に在っても、主張の向きが合うかは見ない。

## Change impact

精度が出たら ADVISORY の Check にする（統合の順: 道具 → 仕分け → ADVISORY → BLOCKING は合議）。

## Audience-specific notes

- 統合: 外れの行を冊の持ち場（submission 系・comparison は採掘、against・REVIEWERS・QUESTION-INDEX はドシエ）へ振り分ける。
