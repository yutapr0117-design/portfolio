---
file: .github/scripts/_lib_draft_faces.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_license_draft.py (Check 468 の区間・ラベル・OK 行) / .github/scripts/_lib_draft_counts.py (468n・468s の本体)
---

# .github/scripts/_lib_draft_faces.py

## What

Check 468 の面のうち本体の長い 468y (試作で「変えない」「退けた」とした条の逐条の行が、その試作に触れていること) と 468z (次版の CHANGELIST の記述子の下書き / 候補が引く条と逐語が、草案に実在すること) を `faces_468yz(ROOT, dr, cl, t468)` に置く。返り値は (誤りの文, 468y の組の数, 468z の参照の数, 468z の異なる条)。

468z の引用は `verify_dossier_quotations.present` と同じ照合を使う。省略記号の前後にある `not` / `no` などの短い断片も、同じ本文に同じ順序・単語境界で存在する必要がある。引用内の強調記法は除き、比較時の空白・約物の正規化と角括弧の補完は共通の規則に従う。記述子の `note` / `$comment` 自身の文と、旧い文として明記した引用の除外は維持する。

照合先は、単独行の 80 個のハイフンと単独行の `END OF TERMS` の間だけ。冒頭の変更一覧や本文後の注記にしかない語を「草案に存在」としない。本文の境界を一意に読めなければ、その逐語は確認済みにしない。条文の文中で `"END OF TERMS"` を述べる場合は本文を切らない。

## Why

2026-11-23 に `checks_license_draft.py` が 933 行で Check 52 の advisory (900) を越え、BLOCKING の 1,000 行 (Check 365) に近づいた。Check 468 は 1 つの `# ── 468.` 区間なので、面の本体を helper へ移す (2026-11-15 の `_lib_draft_counts.py` と同じ手)。

## How (usage)

468z の条参照は `scan_draft_terms.reference_targets()` と構文を共有する。`Section(s)` と `§` の列・範囲を全て読み、同一節の範囲は欠番を含めて実在を照らす。`§5.2.1` や `§5.2x` を 5.2 に切り詰めず、既知の参照の後ろに続く読めない番号も停止する。文末の句点、節全体の参照と、親条を指す小項目表記は保持する。小項目自体の存在をこの面で検査したとは表示しない。

```python
from _lib_draft_faces import faces_468yz
bad, pairs, n468z, u468z = faces_468yz(ROOT, draft_path, clause_numbers, draft_text)
```

468y の逐条は作業版の `ACD-N.M-CLAUSE-REFERENCE-DRAFT.md` を優先し、無ければ同版の確定名 `ACD-N.M.clause-reference.md` と番号付き分冊を読む。どちらも無いときだけ、作業版より小さい `ACD-N.M.txt` のうち最新の版を名前から選び、その版の逐条を読む。凍結本文はこの選択には読まない。直前版の逐条が欠落しても、さらに古い版や将来版の同番号を代わりの根拠にしない。

逐条の同じ `**N.M**` 行が同一冊内または分冊間に複数あれば、内容が一致していても一意な根拠として扱わず、ファイル名と行番号を報告する。新しい試作に照合対象がまだ無い（0 組）ときは、逐条の未作成・未使用の重複行だけを理由にエラーにしない。

`python3 .github/scripts/_lib_draft_faces.py --self-test` は一時 `LICENSES` の 22 対照を実行する。対象版、将来版・古い版による穴埋め、同一冊・分冊の重複、現行名の優先、分冊、0 組、1.5 の結論表を扱う。同じ `selftest_468y()` を既存 Check 468 が呼び、退行を検出する。実際の草案・凍結本文・逐条は対照の入力にしない。

## Constraints

2026-11-23 の抽出時は本体を変えず、OK 行が同じことを確かめた。468x は `_cltxt468z` を読むので、呼び出し側で同じ値を作り直している。
2026-11-23 の移動時は変数の名だけを引数に替え、OK 行が変わらないことを確かめた。2026-11-30 に上記の逐条選択と重複検出を追加した。468x は `_cltxt468z` を読むので、呼び出し側で同じ値を作り直している。468y が確認するのは宣言された組から一意な対象版の行に T 番号等を辿れることまでで、試作の結論の意味や法的妥当性は判定しない。

468y の結論表は、試作の全冊の該当する節を読む。表が消えた場合にも、見出しに「採らない・起こさない・残す」を持つ
T147 以上の試作が表に宣言されているかを照らす。表を消して0組になっても確認済みにはしない。

表の全データ行を3列として読み、T番号・条の列・結論が欠けたり読めなかったりすれば誤りを返す。
条は `5.4`、`§1.7(a) / §7.2`、`1.7・7.2`、`1.7 and 7.2` のように列挙する。
範囲は両端だけを確認する原因になるため、各条へ展開して記録する。条番号の英字接尾や追加の小数部を切り捨てない。
Markdownの強調とエスケープした縦棒は列の内容として扱う。

結論をまだ持たない種、T147 より前の試作は、従来どおりこの表を強制しない。

2026-11-23 の抽出時は本体を変えず、OK 行が同じことを確かめた。468x は `_cltxt468z` を読むので、呼び出し側で同じ値を作り直している。

## Change impact

`python3 -m doctest .github/scripts/_lib_draft_faces.py` で、正常な行・表の欠落・不正な条・結論前の種を対照する。
保存済み1.5の表では正常10組を保持し、表削除・改名・空セル・部分番号は誤りを返す。

468y・468z を直すときはこの file を直す。mutation の file は対象の文書 (試作・CHANGELIST) なので変わらない。

`python3 -m doctest .github/scripts/_lib_draft_faces.py` と `python3 -m doctest .github/scripts/verify_dossier_quotations.py` で、本文の範囲と短い否定・順序・単語境界を対照できる。

## Audience-specific notes

- **機械層**: Check 468 の面を新しく足すときは、`checks_license_draft.py` の行数を見て、長い本体はここへ置く。
