---
file: .github/scripts/_lib_dossier.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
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
- `counsel_question_count_misses(licenses_dir, mirror_dir)` —— Check 460 (w) の本体。QUESTIONS-FOR-COUNSEL を名指す行の問数を、見出し `## N.` の数と照らす（2026-11-15 に `checks_license_self_reporting.py` が予算 875 を越えたので移した）。

## Why

`ACD-1.0.against.md` はバイトの予算（Check 495・advisory 800,000 / BLOCKING 1,000,000）に近づいている。BLOCKING の手前で、#N の番号を続けたまま 2 つ目の file へ分けると portfolio-00 と portfolio-9b が 2026-11-12 に決めた。分ける日に読み手を何か所も直さずに済むよう、file の一覧をここだけに置く。

## How (usage)

```python
from _lib_dossier import against_text, is_against
rows = re.findall(r"^\| \d+ \|", against_text(ROOT / "LICENSES"), re.M)
```

分けた日は `AGAINST_FILES` に 2 つ目の file 名を足す（番号の範囲は file の順）。

## Constraints

- 反映の欄は、その `## 1.N` から次の同格・上位見出しまでの範囲で読む。別の `## Appendix` や `#` の節の欄を借りず、下位の `###` は同じ節に含める。
- 見出し・反映欄・反映表の行は、行頭の fenced code を文字位置・改行を保つ空白へ置き換えた同じ本文から読む。コード例の `#` / `## 1.N` を節の境界・節数・Check 500 の重複にせず、コード例の反映欄・表行も実際の反映や表の件数に数えない。[CommonMark 0.31.2 §4.5](https://spec.commonmark.org/0.31.2/#fenced-code-blocks) の backtick / tilde、0～3 space、同じ文字で開き以上の長さの閉じ、未閉じの終端を扱う。引用・list など Markdown 全体を構文解析する部品ではない。
- B を指定した反映先の grep は、B 表では先頭セルを使い、一般段落では B 祖先見出しを優先し、祖先が無い範囲だけ同じ行の明示 B を件数上限なく候補とする。本文中の他 B への言及で祖先を置き換えたり候補を増やしたりしない。`reflection_line_bs()` / `b_scopes()` を候補生成と共用し、指定した B の範囲外やコード例の引用を代用しない。B 文書名を併記しても、その経路から全文へ範囲を戻さない。名指しされた他のファイルも同じ fence mask を通し、コード例の節番号を証拠にしない。反映用の against/errata の存在照合も各ファイルを mask してからつなぎ、例示の行を登録済みとせず、未閉じの例が次の分冊の実際の行まで隠すことも防ぐ。確認するのは指定先に節番号があることまでで、反映の意味は判断しない。
- 古い節を表でなく節内の欄で記録した場合も、欄が一つ・非空・語彙と against/errata の参照が有効であることを照らす。「未定」は `BACKFILL_PENDING` へ残し、提出ゲートが完了と扱わない。専用の `_lib_reflection_probe.reflection_scope_selftest()` の62対照を Check 501 が実行する。再利用する本体と合成入力の対照を分ける。自己試験は一時入力だけを使う。実際の反映表・固定資料や引用元本文は変更しない。
- 一覧の順は #N の順と同じにする（#N の参照の解決は番号で行う）。
- `startswith("ACD-1.0.against")` で名前を見ている所（472e の除外・`find_quote_retractions.py`）は、2 つ目の file 名がその接頭辞を持つ限りそのまま働く。

## Change impact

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
