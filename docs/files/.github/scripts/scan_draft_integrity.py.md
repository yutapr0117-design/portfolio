---
file: .github/scripts/scan_draft_integrity.py
audience: ai, human, auditors
last-updated: 2026-12-08
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt (照らす本文) / .github/scripts/scan_draft_terms.py (語の揺れの掃引)
---

# .github/scripts/scan_draft_integrity.py

## What

草案（または凍結した本文）の内部の整合の候補を全数で数える: (A) 定義した語の使用、(B) 定義していない大文字の語、(C) 参照の宙づり（条・(x)・節が無い）、(D) 名指した条にその名詞が無い参照、(E) 優先の文（notwithstanding / subject to / except as / prevails ほか）と互いに相手を名指す対、(H) 保全の文（nothing in … reduces what any other Section gives）の範囲の中の制限の文、(G) 定義した 1 語の語の小文字の普通の用法、(F) 事柄の語の束（人格・プライバシー・名前／撤回不能／法の許す限り／責任／特許／人格権／寄与／通知／保証）ごとの条と語形。

2026-12-05 に足した欄: (I) 3 項以上の並びの後ろの修飾（last antecedent か series-qualifier かが割れる候補・in each case で全部に掛けた並びは除く）、(J) 並びの包含（ある条の並びが別の条の並びの真部分集合 —— 1 項が落ちた候補・台帳 LH-5 の型）、(K) 中身を借りる参照（as Section N states / that Section N reaches / anyone Section N names を名指した条の頭と並べる・台帳 L3 の材料）、(L) 受け手に義務を課す形の文（4.1 の「課さない」と当てられない候補・1.6 / 1.4 / 1.0 とも 0）。

## Why

オーナー（2026-12-04）「人間の法的レビューが不要になるように、法的な隙や矛盾を「５人」で無くしてください」。議題 81（甲・5/0/0）で、本文の内部の整合を機械が全数で数える役を機械層が持った。決める側の型は Fontana 氏 2014-04-13 の *"different sections covering similar subject matter … subtle contradictions"*（採掘の献策）。(H) は 1.5 の門の読みの席 A が 6.1 と 6.5 で指した型（保全と制限が同じ範囲に在り、どちらが勝つかが割れる）を全数にした。

## How (usage)

- `python3 .github/scripts/scan_draft_integrity.py` —— いまの草案の全欄
- `python3 .github/scripts/scan_draft_integrity.py --summary LICENSES/ACD-1.4.txt` —— 各欄の件数を 1 行で（版の比べ）
- `python3 .github/scripts/scan_draft_integrity.py --self-test` —— 20 対照（Check 489 の表）

## Constraints

- 出すものは読む候補で、欠陥の証拠ではない。効果の違いや矛盾かは本文・ドシエ・読み手が読む。
- 大文字の語の除外（NOT_TERMS）と抽象名詞の除外（ABSTRACT）を足すときは、理由を同じ行に書く。

## Change impact

欄を足したら自己検査の対照と Check 489 の表の件数を同じ commit で直す。BLOCKING にするかは精度が出てから合議で決める（議題 81）。

## Audience-specific notes

- 本文: 試作を採る前後で `--summary` を比べ、欄の件数が増えていないかを見る。
- ドシエ: (H)・(E)・(F) の行を台帳の L1〜L3 の候補に使う。

**2026-12-05（`--compare BEFORE AFTER`）**: 試作を採る前と後を比べ、欄を 2 種類に分けて出す —— 候補の欄（使われない定義・未定義の大文字の語・参照の宙づり・名詞の無い参照・定義語の小文字の用法・保全の範囲の中の制限の文・並びの後ろの修飾・並びの包含・受け手に義務を課す形）は合議の条件「採用の前後で増えない」が掛かり、増えた欄の新しい行を並べる（増えれば rc=1）。一覧の欄（定義語・優先の文・事柄の束・中身を借りる参照）は条を足せば正しく増えるので数だけ出す。議題 86〜88 の測りで、一覧の欄の増えを欠陥と読み違えかけたため。

2026-12-06: (M) 献呈者の資格の限りの無い You の文を足した（候補の欄）。献呈者も You に入るので、(M1) 献呈者を縛る条の「You に何も課さない」と、(M2) You に有利に読む解釈の規則は、4.1 の *other than in Your capacity as a Dedicator* の限りが無いと、献呈者が自分の約束を狭く読めと言える足場になる（議題 90 の G の測りで見つけた 10.4 の型）。main の 1.6 草案で 9.1（M2）と 10.4（M1）の 2 件、議題 90 の採用の形（9.1 の G・N の文・10.4 の *anyone else*）で 0。確定した 1.4（2.6・15.1）と 1.5（9.1・10.4）にも同じ型が在る。

2026-12-08: (N) 採用が持ち込む割れ（候補の欄）を足した —— (N1) 並びの肢の一方だけが限り（*as paragraph (a) of Section N states*）を持つ、(N2) *in either case / in each case* の後の修飾の前に「, or」の群が 2 つ以上、(N3) 第 1 節で引用符つきで定めた 1 語の大小が本文の用法と違う。3 回目の読み（2026-12-08）が見つけ、measure_trial が議題 94 の束で「増えない」と出していた 3 つの型（2.5(b)・8.2(a)・1.12 の "Use"）。main の 1.6 草案で 4 件（8.2(c) の *in each case granted in breach of Section 7.5* も候補）、確定した 1.4・1.5 は 0。
