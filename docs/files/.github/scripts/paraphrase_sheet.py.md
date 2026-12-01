---
file: .github/scripts/paraphrase_sheet.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/QUESTIONS-FOR-COUNSEL.md (2026-11-29 の言い換えの照合) / .github/scripts/moved_clauses.py (条の切り出し)
---

# .github/scripts/paraphrase_sheet.py

## What

外向きの文書（提出の材料・REVIEWERS・逐条リファレンス・FAQ・review-responses・objection-map・QUESTIONS-FOR-COUNSEL・ADOPTING・register）から、ACD の条（§X / §X.Y / Section X.Y）を名指す文を全部抜き、各文の横にその条の本文（項・後の文を含む全文）を並べた読み合わせの表を file ごとに出す手回しの道具。**判定はしない** —— 読むのは人か、文脈の無い読み手。

## Why

引用（*"…"*）は Check 470b / 470c / 472b が本文と照らすが、引用の外の言い換え（「§8.2 makes both unconditional」「§5.3 lets You … rely on them」）は誰も照らさない。2026-11-29 に 72（本文）が QUESTIONS-FOR-COUNSEL の言い換えを 1.4 の本文に当てて 15 か所を直した（PR 4413: 消えた草案の文・但し書きの落ち・強め）。そのときは文書を丸ごと読み手に渡していて、読み残しが見えなかった。言い換えを RED にする検査は精度が出ない（「だけ / 禁じ」の全数で 61 文中 35 件・本物 0）ので、漏れなく当てるための表を出す。表があれば「全文に当てた」と言え、提出対象を替える日に全部を新しい版で当て直すのにも使える。

## How (usage)

別ライセンスの参照判定は `renumber_refs.other_instrument_reference()` と共用する。OSD の基準から ACD の条への対応行、比較後に ACD が主語となる文、LIMITS 内の MIT を理由に ACD の行を落とさない。MPL-2.0・EUPL-1.2 のような版付きの他ライセンスはその本文へ読み替えず、従来どおり照合対象から外す。

```bash
python3 .github/scripts/paraphrase_sheet.py                      # 外向きの文書の全部の件数（既定は提出対象の版）
python3 .github/scripts/paraphrase_sheet.py --out <dir> LICENSES/QUESTIONS-FOR-COUNSEL.md
python3 .github/scripts/paraphrase_sheet.py --version 1.5 --out <dir>   # 1.5 の番号へ直した文書に、草案の区切り線より下を当てる
python3 .github/scripts/paraphrase_sheet.py --map 1.4-1.5 --out <dir>  # 1.4 の番号のままの文書の条を、CLAUSE-MAP で 1.5 の条へ写して並べる
```

`--out` を付けると `<dir>/<file>.sheet.md` に「行 | 文 | 条の本文」の表を書き、冒頭に文の数と、当てる版と違う版を名乗る文の数を書く。 条を名指す文が 0 になった file も「0 文」の表で更新する。同じ出力先で当て直したとき、前回の引用や版の本文を残さない。

## Constraints

- `--out` は全入力の出力名をディレクトリ作成・書込み前に照合する。`a/b.md` と `a__b.md`、先頭の点と下線、同じ入力の重複などが同じ表の名になる場合は終了2で停止する。一方の表を他方で上書きして全冊の成功としない。既存の衝突しない出力名、同じ文書の再生成、参照0行への更新、出力を伴わない件数表示は保持する。

- --version / --map / --out と対象文書を全体解釈する。未知オプション・不足値を本文や対象文書の読込み前に拒否し、--self-test と出力指定は併用しない。オプションを文書の前後に置く使い方は保つ。

- 外す参照: md の file 名の直後の節番号（ドシエの §1.23）・他のライセンスと法令の条・文書の中の節（§1 above）・本文に無い番号。番号の直後に数字が続くもの（§1.134 の 1.13）も外す。
- 当てる版と違う版（ACD-1.0・1.0 to 1.3・T○○・1.5 draft）を名乗る文には印を付ける。その文は名乗る版の本文で読む。
- `Sections 4.1 to 4.6`、`§4.1〜4.6`、ダッシュで結ぶ範囲は、実在する中間の条も全部並べる。`and` / `or` の列は範囲にしない。小項目（`§5.2(a)`）は対応表の小項目の行へ写し、条全体の行き先へ広げない。小項目の行が明示的に空なら空のまま扱う。並べる本文は前後関係を保つため親の条の全文で、見出しには小項目の番号も残す。
- 小項目の実在は本文の列挙標識（`: (a) …; (b) …; or (c)`）で確かめる。条が別の条の `Section 2.5(c)` や `Paragraph (c)` を引用しても、それだけでは親条の `(c)` を作らない。両版を読むときは、それぞれの列挙標識を保持する。文書の参照列は、先頭が長い節番号でも後続の番号を ACD の条として拾わない。
- 明示された Markdown 引用は、同じ深さの `>` の折返しをつないでから文へ切る。空の引用行・箇条・見出し・表・fence・引用の深さの変更を境界に保ち、文の始まりの原本行番号を示す。引用内の fenced code は従来どおり行ごとに扱い、散文へ混ぜない。引用記号を省略した継続行など、Markdown 全体の構文を解析する道具ではない。
- `--version` は文書の条番号をその版の番号として読む。1.5 は条を付け替えたので、1.4 の番号のままの文書に `--version 1.5` を当てると別の条が並ぶ。
- `--map 1.4-1.5` は文書の番号を 1.4 として読み、`CLAUSE-MAP-1.4-1.5.tsv` の行き先の 1.5 の条の本文を並べる（1 つの条が 1.5 の複数の条へ散れば全部・行き先が無ければそう書く・同じ条へ写る複数の条は本文を 1 度だけ）。提出対象を 1.5 へ替える前に、外向きの文書が 1.5 でも言えるかを読むため（2026-11-29 追加）。`--version` とは一緒に使わない。

## Change impact

原本の本文・説明文書は書き換えず、読み合わせ表だけを生成する。条の切り出し（`moved_clauses.clauses`）の形が変わると、条が読めず止まる。`--self-test` は範囲・列・小項に加え、引用の折返しと段落境界を対照し、既存の Check 489 から実行する。

2026-12-01: 各 `>` 行を別の文としていたため、`review-responses-clauses.md` の §6.2 回答で「Dedicator 自身の権利の限り」という後続行が、条を名指す行から落ちていた。設計根拠の OSD の説明でも同じように文の途中だけが表へ出ていた。折返しをつなぐことで、読み手が限定句を含む文を条文と並べて確認できる。参照の認識規則や本文への適合の判定は変えない。

## Audience-specific notes

- **新卒**: 「この文は、その条が言っていることを言っているか」を 1 行ずつ確かめるための表。
- **監査人**: 外向きの文書の言い換えを全部当てたかを、表の行の数で再現できる。
- **エンジニア**: 表の生成は CI では回さない。範囲・列・小項目・未知の番号・両版で異なる小項目・文書内アンカーを Check 470 が `reference_regressions()` で検査する。外す参照の型を足したら、件数の前後を比べる。
- **エンジニア**: 本文の読み合わせは手で回し、構文の自己対照を CI で回す。外す参照の型を足したら、件数の前後を比べる。

## Touch points

`LICENSES/ACD-<版>.txt`（無ければ `-DRAFT.txt`）と外向きの文書を読むだけで、書き換えない。外向きの文書の一覧は Check 470b の `_OUTWARD470B` に ADOPTING と register を足したもの。**公開面**（`LICENSE`・`llms-full.txt`・`llms.txt`・`llms_well-known.txt`・`.well-known/llms.txt`・`README.md`・`index.html`）と設計根拠（`docs/architecture/acd-license-rationale.md`）・`LICENSES/OSI-APPROVAL-PLAN.md`・`LICENSES/README.md` も既定で読む。**冊が自分の版の番号で書かれているものは `OWN_VERSION` の表（file → 版）で当てる**（72 の仕分け・2026-11-30）: 設計根拠・1.0 の逐条リファレンス・review-responses の総論 / 条項別 / meta は 1.0。1.0 と 1.4 が混ざる冊（comparison・jurisdictions・against・against-2）は `both` —— 同じ番号の 1.0 と提出対象の本文を並べ、片方の版でだけ食い違う文を「版を名乗っていない」候補として読む。表に無い冊は提出対象で当てる。`--version` か `--map` を付けたときはその指定に従う（2026-11-30・PR 4497 で LICENSE と llms-full.txt の、PR 4498 で設計根拠の言い換えのずれが見つかった・読むだけで AIO 層を書き換えない）。小文字の `section 6.4` も拾う（`section N.M` の形だけ —— 章だけの「section 2 of the Copyright Act」は拾わない）。`--out` の file 名は path の `/` を `__` にする。

## Related

- `.github/scripts/moved_clauses.py`（条の切り出し）
- `.github/scripts/verify_dossier_quotations.py`（引用の逐語の照合）
- `.github/scripts/renumber_refs.py`（1.4 の番号を 1.5 の番号へ・`load_map` を `--map` が使う）
- `LICENSES/CLAUSE-MAP-1.4-1.5.tsv`（条がどこへ動いたか）
