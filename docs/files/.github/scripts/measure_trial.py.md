---
file: .github/scripts/measure_trial.py
audience: ai, human, auditors
last-updated: 2026-12-12
canonical-ref: .github/scripts/measure_clause_overlap.py (語数・重複・guard) / .github/scripts/scan_draft_integrity.py (候補の欄の判定)
---

# .github/scripts/measure_trial.py

## What

試作の置き換え（JSON の一覧）を草案に当て、測りを 1 つの報告にまとめる: 語数の差（条の本文の split）・重複・先行詞の無い指示語・比較と照応の句・許可の声・文が変わった所の代名詞と時の指示語（*that time* ほか）・変更された条を参照する箇所・そろえ残し・全称の句・外した文に依拠する外向きのドシエ・条ごとの効果の語の増減（以上は measure_clause_overlap --compare の行で、見出しごとに 12 行まで）・guard の消え（前から消えていた句は数えない）・468u の目印の消え（前からある句だけ）・mutation の錨の消え（作業中の草案に錨を置く consistency の mutation のうち試作で当たらなくなるもの —— 採用の PR で Check 362 が赤・2026-12-17）・scan_draft_integrity --compare の候補の欄の判定。

2026-12-05: 報告は --compare の 5 つの見出しの 1 行目だけを拾っていて、代名詞の行を落としていた（議題 90 の T213 の *that time* と T225 の *them* の先行詞に答える行）。guard は AFTER だけを照らしていたので、道具と草案の版が違うと試作に関係の無い消えが出た（T225 (a′) を #7912 の草案で測って 2 件）。両方を直した。

## Why

本文の試作の測り（議題 85〜91）を機械層が毎回手で組み、大文字の条（8.2）や読点つきの形の取りこぼし、大文字小文字を区別しない file 名の上書き（B.txt が b.txt を消した）を踏んだ。同じ手順を道具にし、本文も自分で回せるようにする。

## How (usage)

- 入力: `[{"old": "…", "new": "…", "clause": "7.2", "nocase": true, "count": 1}, …]`（clause・nocase・count は任意）
- `python3 .github/scripts/measure_trial.py --edits trial.json [--draft X] [--out AFTER]`
- `python3 .github/scripts/measure_trial.py --self-test` —— 4 対照（Check 489 の表）

## Constraints

- old は空白を均して当てる。当たる回数が count と違えば STOP（取りこぼしと当てすぎを止める）。
- 測りは読む候補で、採否は合議が決める。

## Change impact

measure_clause_overlap / scan_draft_integrity の出力の行の形を変えたら、report() の拾う行を合わせる。

## Audience-specific notes

- 本文: 試作の節の「測定」の欄に、この報告の行をそのまま写せる。

2026-12-09: 報告に「閉じた行の根拠の引用が試作で消える行（再開の候補）」を足した —— 台帳の閉じた行の「**根拠**:」の後の引用が、試作の後の草案から新しく消える行（前から消えていた行は数えない）。4 回目の読みの A の 3 つ（6.1・10.2・10.4）は閉じた行 LH-75・72・79 の根拠の語を直すので、試作を測った時点で再開の候補が出る。

2026-12-12: 報告に「試作が持ち込んだ、同じ列を持つ条の組の片落ち」を足した（compare_parallel_clauses.new_asymmetries）—— 6 回目の読みの 7.2(b) と 7.5 の限りの句の片落ちと、議題 112 の *describes* / *reaches* の揃いの型。
