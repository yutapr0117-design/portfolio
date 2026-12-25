---
file: .github/scripts/_lib_draft_counts.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-17
canonical-ref: .github/scripts/checks_license_draft.py (Check 468n / 468s / 定義語) / .github/scripts/checks_license_self_reporting.py (Check 460 (x))
---

# .github/scripts/_lib_draft_counts.py

## What

作業中の次版の草案について、文書に「書かれた数」を「数え直した数」と照らす関数を置く小さな module。各関数は誤りの文の list を返す。

- `bullet_components(hdr, prev, cur, changed, prev_body, cur_body, prev_ver)` —— 468n（箇条ごと）。冒頭の変更一覧の語数申告を、箇条が名指す変わった条でまとめた（union-find）まとまりごとに、本文の差と照らす。
- `changelist_table_total(path)` —— 468s。CHANGELIST の主表（「## 表」〜「## errata 由来」）の「費用（語）」列の合計。符号つき整数をセル全体で読み、3 桁ごとの comma と、整数の後の括弧注記を扱う。
- `length_sites(licenses_dir, skip, scope)` —— 草案の語数から導出する数を書いた場所の一覧（2026-11-15）。`scope="outward"` は B3 の見出しと SUBMISSION-MATERIALS の長さの行（後半の「条文では N 語長いまま」を含む）、`"all"` は草案冒頭の申告・CHANGELIST の語数の内訳と英文も含む。`apply_sites(sites)` が書き換える（`sync_stated_counts.py --apply`）。
- `word_bundles(section)` / `selected_word_bundles(bundles, names)` —— 語数内訳の同名行を辞書の上書きで失わず、本文が名指した各束を別々の1行へ対応させる。完全な名前を優先し、省略は対応先が1行のときだけ使う。
- `draft_length_claims(licenses_dir, skip)` —— 460 (x)。`length_sites(..., "outward")` の場所のうち、実測と違うものを誤りの文にする。
- `materials_0d_mismatches(materials, clauses)` —— 468（§0d）。提出の材料 §0d の表が前提にする草案の状態（外した語が無い・足した語が在る）を、草案の本文と照らす（2026-11-15）。
- `errata_list_mismatch(pre, ver, errata)` —— 468i の両向き。errata が「この草案で閉じた」とする番号が冒頭の一覧に在ること（順向き）と、変更の箇条が名乗る番号がこの草案で閉じた印を持つこと（逆向き・2026-11-15）。
- `defined_term_uses(clauses)` —— 468（定義語）。一般定義は定義した条の外、`In Section N.M` の局所定義は指定した条の内で 1 回以上使われているか。

## Why

2026-11-15 に `checks_license_draft.py`（予算 900）と `checks_license_self_reporting.py`（予算 875）が advisory を越えた。どちらも同じ日に 9b が足した面の分である。Check 468 は 1 つの `# ── 468.` 区間で、Check 460 の面は Check 469 (a) が `# (x)` と `_bad460.append` の組で数えるので、区間や面を module 間で分けられない。予算表の注記（「分けるなら面を helper 関数へ移す」）どおり、照合の本体だけをここへ移した。予算は上げていない。

## How (usage)

```python
from _lib_draft_counts import bullet_components, defined_term_uses
comps, bad = bullet_components(hdr, prev_clauses, cur_clauses, changed, prev_body, cur_body, "1.3")
uses, bad = defined_term_uses(cur_clauses)
```

## Constraints

- `clause_map` は `_lib_clause_map` と同じ構文で表全体を読み、小項を N.M へ畳む。ファイルが無い版だけ `{}` を返し、既存の空表・不正行・重複左欄は例外にして Check 468 / 490 の診断へ残す。
- `apply_sites` はすべての対象を読み、置換前の文字列と位置を検証して、全更新後の文をメモリに用意してから書く。後の文書の不一致・欠損・範囲外の行で停止しても、先の文書だけを更新しない。書込み段階のI/O障害までを巻き戻すトランザクションではない。
- Check 489 は一時ディレクトリの合成2文書で、正常な一括更新と、後続対象の不一致・欠損・範囲外の行の3失敗を対照する。実際の草案や提出資料は変更しない。

- 外向きの語数は、登録された「N.M 草案は」「確定した ACD-N.M は」「ACD-N.M has」「The N.M draft has」（英語の入口の草案の語数と条の数・2026-12-13・issue 8830）の各出現を位置順に読み、次の名乗りを越えない。同じ行の別版の語数を借りず、同じ版が再登場しても個別に照合する。
- 各範囲では最初の日付つき追記より後の通常の数を歴史として除く。「条文では N 語長いまま」は現在形のため、その版の範囲では日付の後も読む。最初の名乗りより前の修飾句は従来どおり最初の版へ当てる。任意の散文の指示関係や、未登録の名乗りを解釈するものではない。
`errata_list_mismatch`（468i）は、指定版の閉鎖印を `_lib_errata_closure.closure_matches` で読む。否定された印を、草案の変更一覧がその errata を閉じたと名乗る根拠にしない。順向き・逆向きとも同じ集合を使い、否定の対象外の印と版指定は従来どおり照合する。

- 読めないもの（区間・申告・GPL-3.0 の行・定義）は 0 にせず誤りの文にする。無いと黙る gate にしない。
- 提出材料 §0d は照合できる引用が1件以上必要で、条番号を読めない在否の主張や、提出対象に存在しない条は誤りとする。
  とくに「語を外した」という主張を、存在しない条の空文字列へ当てて確認済みにしない。`§5.2x` や `§5.2.3` を `§5.2` へ縮めず、末尾の節でも同じように照合する。
- 460 (x) は英語の "N words from the title to *END OF TERMS*" を読まない。それは 498 (j) が CHANGELIST では ADVISORY と決めた「1.0 から何が変わったか」の下書きである。
- 468n は箇条が「変更」ごとに語を数える前提に立つ。条ごとの 1 対 1 照合はしない。
- 468s の費用は整数の語数。`+1,000` は +1000 と読み、小数 `+1.5`、範囲 `+1-2`、不正な区切り `+1,00`、括弧外の接尾字を +1 として通さない。読めない行は `unread` に残し、呼び出し側が RED にする。既存の `−15（45 語超の文の数は変わらない）` のような注記は数へ足さず、そのまま受け入れる。半角・全角の対応した括弧で囲む注記を扱い、任意の文章から語数を推測しない。

- 語数内訳の束名が重複した表、曖昧または未存在の束名、同じ行を二度名指す列挙からは和を作らない。`length_sites(..., "all")` は診断を返すため、`sync_stated_counts.py --apply` は書込み前に止まる。束の分類そのものの適否や、語数が効果を表すかは判定しない。
- Check 498 は12対照を実行し、同名行の値が同じ場合・異なる場合、無名行と、一意な省略・曖昧な省略・別名で同じ行を二度選ぶ場合を照合する。Check 467d も同じ表の読取りを使う。

- 定義使用の計測は、局所定義の範囲を他の条へ広げない。指定した条が定義を置く条と同じなら定義の文だけを除き、その前後の実使用を数える。定義が意味を説明する文の中の自己参照は使用にしない。
- 同じ語を異なる範囲で定義した場合も個々に数え、辞書の上書きで一方の未使用を消さない。返す件数のキーは、語が重なるときに限り定義条と範囲を付ける。これは語の出現の検査で、定義の法的な解釈の判定ではない。
- `python3 -m doctest .github/scripts/_lib_draft_counts.py` で、範囲外の同名語、同条内の実使用、定義の自己参照、異なる局所定義を対照にできる（2026-12-01（JST））。

## Change impact

1.0 と草案の長さの比較は「N 語長い」「N 語短い」の両方を実測から照らす。1.5 の説明は短い側なので、長い側の正規表現だけではその行にある基準語数と差の 2 数値が同期道具の検出・修復から落ちていた。Check 498(k) は別の式で既に両方向を正しく検出する。方向が実測と逆の場合は数を負に書き換えず、向きの語を人が直す必要があるとして誤りにする。

- 関数の誤りの文の頭（`468n (箇条ごと)`・`468s`・`(x)`・`468 (定義語)`）は mutation の帰属に使われる。変えるなら mutation の名前と合わせる。
- 460 (x) の誤りは呼び出し側で `# (x)` の直後に append する。Check 469 (a) と 479c はその組を数える。
- `python3 .github/scripts/_lib_draft_counts.py --self-test` は一時主表の 28 対照で数値・注記・不正セル・複数行を確認し、加えて 1 対照で `merge_from_lists` が隣り合う 2 つの案内の行（議題 107 / 127 の ITEMS-<x>）と空行を挟んだ 2 つの行を、どちらも分ける前の一覧と同じ文へ戻すことを確かめる（2026-12-17・議題 127 の予行で、隣り合わせると 2 冊の項の間の空行が 1 行落ちた）。同じ対照を Check 489 が実行する。実際の草案、CHANGES、CHANGELIST は自己試験で読み書きしない。

- Check 489 は `length_claim_scope_selftest()` の 20 条件を実行する。合成の 3 本文に対し、同一行の版の順序・反復・日本語と英語・草案と凍結版・日付の境界・「長いまま」を実 reader / writer で照合する。

## Audience-specific notes

### For AI agents（次担当）

- Check の module に本体を書き戻さない（予算を越える）。面を足すときは、ここに関数を足して呼び出し側にラベルを置く。

### For human engineers（新卒レベル）

ライセンスの草案の説明文に書いた数（語数、何語増えたか、GPL-3.0 より何語短いか）が、草案そのものを数え直した結果と合っているかを確かめる関数の置き場。

### For third parties / auditors

照らしているのは数の一致であって、条文の解釈や効果ではない。

- **2026-12-22**: `stale_draft_quotes` を `_lib_draft_books.py` へ移した（850 → 792）。同じ冊（作業版の UNIQUE-READING・CLAUSE-REFERENCE-DRAFT）を読む lib に寄せた。
- 2026-12-25（機械層・固定の予行）: 門の読み手に渡す一覧と GATE-PIN の sha は `_lib_draft_counts.gate_list` で作る。題の行が 1.4 との差を名乗る 1.7 の一覧に、1.6 からの変更の冊 88 行が差し込まれていた（議題 173 の「比べる相手は 1.4 だけ」と食い違う）。
