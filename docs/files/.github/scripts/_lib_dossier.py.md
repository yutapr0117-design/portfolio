---
file: .github/scripts/_lib_dossier.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: LICENSES/ACD-1.0.against.md (不利な事実の register) / docs/architecture/file-size-budget.md (Check 495 のバイトの予算)
---

# .github/scripts/_lib_dossier.py

## What

ドシエの不利な事実の register（against）の file の一覧 `AGAINST_FILES` と、それを読む 3 つの関数を置く小さな module。

- `against_paths(licenses_dir)` —— register の file を順に（在るものだけ）。
- `against_text(licenses_dir)` —— 全 file の本文をつないだもの。
- `is_against(name)` —— file 名が register の file か。

Check 460（(e) の規模の申告・行数・REVIEWERS の長さの倍率・(s) と (w) の除外）、474、491、467c の除外と、`generate_status.py`（STATUS.md の件数）がここから読む。

- `dossier_counts(licenses_dir)` / `count_sites(licenses_dir)` —— ドシエの規模の実測（不利な事実の行・errata の行・worked entries の総数・閉じた errata）と、それを述べる場所の一覧。`sync_stated_counts.py --apply` が書き換える（2026-11-15・30 の依頼）。`number_word(n)` は 1〜99 の英語の数詞。
- `reviewer_map_misses(licenses_dir)` —— Check 459c の本体。審査者向けの文書が REVIEWERS.md に名前を持つか、`reachable-via:` の親から辿れるか（2026-11-15）。
  リンクは表示名でなく相対宛先で照らす。裸の file 参照は引き続き認めるが、別ディレクトリの同じ basename は借りない。
  直接の参照と親を経由する参照に同じ解釈を使う。裸名を認めるため、459c の成功だけでクリック可能な経路を保証しない。
- `counsel_question_count_misses(licenses_dir, mirror_dir)` —— Check 460 (w) の本体。QUESTIONS-FOR-COUNSEL を名指す行の問数を、見出し `## N.` の数と照らす（2026-11-15 に `checks_license_self_reporting.py` が予算 875 を越えたので移した）。

## Why

`ACD-1.0.against.md` はバイトの予算（Check 495・advisory 800,000 / BLOCKING 1,000,000）に近づいている。BLOCKING の手前で、#N の番号を続けたまま 2 つ目の file へ分けると portfolio-00 と portfolio-9b が 2026-11-12 に決めた。分ける日に読み手を何か所も直さずに済むよう、file の一覧をここだけに置く。

## How (usage)

```python
from _lib_dossier import against_text, is_against
rows = re.findall(r"^\| \d+ \|", against_text(ROOT / "LICENSES"), re.M)
```

分けた日は `AGAINST_FILES` に 2 つ目の file 名を足す（番号の範囲は file の順）。

`python3 .github/scripts/_lib_dossier.py --self-test-draft-quotes` は、468w/468a の読取り関数へ合成資料を渡す80対照と、468x の実CI入口へ読み取り時だけ合成本文・主表を渡す13対照、履歴の実 `drafts` consumer へ一時 git の日付・commit 指定を渡す26対照（計119）。Check 489 が実行する。

## Constraints

- `register_dated_addition_misses()` は日本語の追記が挙げる `§1.N` を、同じ B の英語行が完全な節番号として持つか照らす。`§1.4590`・`§1.459a`・`§1.459.1`・file 名 `1.459.txt` で `§1.459` の参照を代用しない。`§ 1.459`、英語の文末の `§1.459.`、実際に名指した英字つき節は受け入れる。
- この照合は索引の参照の有無だけを見る。翻訳や追記の内容が対応するかは人が読む。実資料の欠けは引き続き Check 503 の ADVISORY とし、BLOCKING へ変更しない。
`triage_identity_misses(text)` は敵対的仕分け表の ID を見出しの範囲から導き、全 ID が適切な見出しの下に一度ずつあるかを照合する。分類件数が同じでも、別の ID への置換、重複、欠落、範囲外や別の節への移動を検出する。範囲を道具へ写さず、分類・評価の中身は判断しない。組込みの doctest は正常配置と各不正形を対照する。

`counted_claim_misses` は数値を述べる文の全出現を実測に当てる。先頭が正しくても後の異なる申告を検出し、同じ正しい申告の繰り返しを認める。複数の数を持つ文も組として照合し、申告が一つも読めない場合は失敗を返す。Check 460(g) の入口の件数に使用し、組込みの doctest で正負・順序の両側を対照する。

`dossier_counts` と `count_sites` の閉鎖集計は `_lib_errata_closure.closure_matches` を使う。既存の最後の状態セルと閉鎖印の形式は保ち、「1.5 草案で閉じたとは言えない」など、印に直接付く定型の否定を閉鎖済み件数・番号へ加えない。対応する否定形と限界は helper の mirror に列挙する。

件数の書式は1〜99を従来の英語数詞、0と100以上を十進数字とする。`count_sites` はどちらも再読し、閉鎖0件の空のID一覧も更新できる。`count_range_regressions` は一時台帳だけで99→100→101、0→1の4欄の同期と再読の安定性を試し、Check 498(a)から毎回呼ぶ。実資料の数・状態・閉鎖の判定は変更しない。

- 反映の欄は、その `## 1.N` から次の同格・上位見出しまでの範囲で読む。別の `## Appendix` や `#` の節の欄を借りず、下位の `###` は同じ節に含める。
- 見出し・反映欄・反映表の行は、行頭の fenced code を文字位置・改行を保つ空白へ置き換えた同じ本文から読む。コード例の `#` / `## 1.N` を節の境界・節数・Check 500 の重複にせず、コード例の反映欄・表行も実際の反映や表の件数に数えない。[CommonMark 0.31.2 §4.5](https://spec.commonmark.org/0.31.2/#fenced-code-blocks) の backtick / tilde、0～3 space、同じ文字で開き以上の長さの閉じ、未閉じの終端を扱う。引用・list など Markdown 全体を構文解析する部品ではない。
- B を指定した反映先の grep は、B 表では先頭セルを使い、一般段落では B 祖先見出しを優先し、祖先が無い範囲だけ同じ行の明示 B を件数上限なく候補とする。本文中の他 B への言及で祖先を置き換えたり候補を増やしたりしない。`reflection_line_bs()` / `b_scopes()` を候補生成と共用し、指定した B の範囲外やコード例の引用を代用しない。B 文書名を併記しても、その経路から全文へ範囲を戻さない。名指しされた他のファイルも同じ fence mask を通し、コード例の節番号を証拠にしない。反映用の against/errata の存在照合も各ファイルを mask してからつなぎ、例示の行を登録済みとせず、未閉じの例が次の分冊の実際の行まで隠すことも防ぐ。確認するのは指定先に節番号があることまでで、反映の意味は判断しない。
- 古い節を表でなく節内の欄で記録した場合も、欄が一つ・非空・語彙と against/errata の参照が有効であることを照らす。「未定」は `BACKFILL_PENDING` へ残し、提出ゲートが完了と扱わない。専用の `_lib_reflection_probe.reflection_scope_selftest()` の62対照を Check 501 が実行する。再利用する本体と合成入力の対照を分ける。自己試験は一時入力だけを使う。実際の反映表・固定資料や引用元本文は変更しない。
`faq_identity_misses(text)` は FAQ の H3 質問 ID の一意性と、その頭文字が直前の H2 分類に一致することを照合する。新しい H2 が分類名でなければ前の分類を持ち越さず、未分類として質問を拒否する。通常の H3 小見出しと H4 は対象にせず、組込みの doctest で正しい分類・重複・節外の配置を対照する。

- 一覧の順は #N の順と同じにする（#N の参照の解決は番号で行う）。
- `startswith("ACD-1.0.against")` で名前を見ている所（472e の除外・`find_quote_retractions.py`）は、2 つ目の file 名がその接頭辞を持つ限りそのまま働く。


**速さ（2026-12-23・機械層）**: `reflection_line_bs` に `scopes`（`b_scopes(lines)` を 1 回だけ求めた列）を渡せるようにし、`_reflect_targets` は BOTTLENECKS の冊ごとに行と所属を 1 回だけ求める（`_b_index`・lru_cache）。`b_scopes` は行を前から順にたどり、i 行目の所属は `lines[:i + 1]` だけで決まるので、`scopes[i]` は行ごとに先頭から求め直した値と同じ。行ごとに求め直す形は file の行数の 2 乗で、`backfill_table_misses` の 1 回が 2.06 → 0.55 秒になった（結果は旧と一致・表の 200 行・RED 0・未定 0）。`scopes` を渡さない呼び方（`suggest_reflection.py`）は今までどおり。

## Change impact

- `python3 .github/scripts/_lib_dossier.py --self-test-register` は一時表の21対照を実行する。Check 489 から同じ対照を回し、別の節番号・別 B の行・同じ日付だけで追記があると扱う退行を止める。修正時の実資料では48追記の結果が変わらないことも比較した。
反映の表の grep 照合は、セルに名指した B の節内に限定する。別の B の文書に同じ引用番号があるだけでは通さない。`b_scopes` は見出しの階層と先頭の B 名から各行の所属を求め、`suggest_reflection.py` と共有する。`python3 -m doctest .github/scripts/_lib_dossier.py` で、下位節の終了・共同節・本文中の別 B・無関係な後続節を確認する。

- 2 つ目の file を足すときは、同じ PR で mirror doc（Check 108）・索引からの導線（Check 459）・バイトの予算の行（Check 495）を足す。

## Audience-specific notes

### For AI agents（次担当）

- register の file を開くときは、名前を直接書かずにここから読む。

### For human engineers（新卒レベル）

大きくなった記録の file を 2 つに分けても、読む側のプログラムを 1 か所直すだけで済むようにするための表。

### For third parties / auditors

register の中身や判断には関わらない。どの file を register として読むかだけを決める。

**草案の逐語の照合（2026-11-12）**: `errata_draft_quote_misses`（Check 468w・`checks_license_draft.py` から移した）と `dossier_draft_quote_misses`（Check 468a・ドシエが「N.M 草案 / draft」として引く逐語がいまの草案に在るか）を置く。どちらも "…" で切った断片を当てる。

両方とも "…" / "..." で切った全断片を、同じ版の本文に同じ順序・単語境界で当てる。短い否定語を捨てず、一つの出現を複数断片へ使い回さない。空の断片一覧を成功にしない。冒頭の状態の注記と END OF TERMS 後の記録は引用元から外し、必要な凍結原文が無いときは未照合の引用として報告する。採用日・過去形を明示した説明を現在形の引用と分ける既存の除外は保つ。

日付・commit を明示した履歴引用も、`verify_dossier_attribution` が正規化と省略の境界を保って同じ照合へ渡す。短い条件を捨てる `all([])` の成功を、現在形だけでなく履歴にも残さない。

468x の主表 After もこの module の照合を共有する。全断片・順序を照らし、欠けた断片を後続 Before が引く場合や明示された再改の印は保つ。削除側の短語や他条への残存を禁じる範囲は広げない。

**索引の表示と Check 503（2026-12-01）**: `register_display_text` は HTML コメントと fenced example を空白にし、`register_other_side_misses` と `register_dated_addition_misses` が同じ表示対象を読むようにする。隠れた反対の見方・固有名・語数・節参照では、英語の索引の記載を満たせない。code span 内のコメント記号と escape した記号は残す。`register_visibility_selftest` は一時ファイルの 30 対照を両 consumer に通す。索引の本文・翻訳の意味・重大度は変更しない。完全な Markdown renderer や表の構造検査を置き換えるものではない。

- 2026-12-22: CHAIR_TERMS の注を直した —— Berkus 氏の任命は議事録 2025-01-17 の動議に直接在る（効力の日は書いていない・Chestek 氏の署名は 2025-02-14 まで）。McCoy Smith 氏は委員長と名乗った記録・任命の記録が未確認（始まりは推定）。在任の値は変えていない（Check 505 の照らしは動かない）。

- **2026-12-23**: 委員長の在任の表 `CHAIR_TERMS` と根拠の注、Check 505 の本体 `chair_term_misses` を `_lib_chair_terms.py` へ逐語で移した（973/975 → 901）。ここから同じ名で re-export するので、`from _lib_dossier import chair_term_misses` と `_lib_dossier.CHAIR_TERMS` はそのまま引ける。委員長が替わった日に直すのは `_lib_chair_terms.py`。
