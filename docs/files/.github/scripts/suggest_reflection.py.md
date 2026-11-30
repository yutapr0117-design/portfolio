---
file: .github/scripts/suggest_reflection.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/REFLECTION-BACKFILL.md / .github/scripts/_lib_dossier.py (backfill_table_misses)
---

# .github/scripts/suggest_reflection.py

## What

§1.N の範囲を受け取り、各節の番号を review-readings 以外の LICENSES/*.md から引いて、反映先の候補（against の行の番号・
errata の番号・B の節（見出しの階層を上へ辿る）・入口の文書・1c の文書）を出す。`--rows` で REFLECTION-BACKFILL の行の下書き。条文側は ACD の版を固定せず、TRIAL・CHANGELIST・DRAFT の文書名で分類する。1.5 の試作や逐条草案が節を引いている場合も候補に残す。

`python3 -m doctest .github/scripts/suggest_reflection.py .github/scripts/count_b_topics.py` で、旧版・後継版の分類と一般資料を含めない対照を確かめる。

## Why

提出のゲート 6c（オーナーの前提「全て読んで反映してこそ出せる」・2026-11-15）で、§1.242 より前の約 170 節に反映先を
書く。30 の調べ方（番号を grep し、当たった行の種類で反映先を決める）を 5 人が手で回すと同じ grep を 170 回書く。

## How

出すのは候補で、反映の判断ではない。当たった行がその節の論点を運んでいるかは読む人が決める。当たりの無い節は
「未定」と出すので、読んで「なし（理由）」か、いまから反映するかを決める。Check 501b が表の行を照らす。

2026-11-30: B の帰属は、行を含む見出しの階層で決める。同じか上の階層で別の節へ出たら、前の B を持ち越さない。
見出しの先頭の B 項目名を使い、見出し中の別の B への言及を所属にしない。旧実装は B10 分冊の B15 小見出しを
過ぎた兄弟節（実在の §1.177 など）まで B15 に帰属させていた。
`B1 + B2` のような共有見出しは両方を候補とし、下位に単独の B 見出しがあればその範囲へ絞る。

`--rows` の根拠欄には、実際に候補へ分類した行だけを置く。1c の分類は版に依らない TRIAL / CHANGELIST / DRAFT
（What の段）であり、試作でない版の文書（EFFECT-DIFF など）の番号一致をその根拠に混ぜない。分類できない当たりも通常出力には残し、反映先は人が判断する。
見出しの探索と候補分類には `_lib_dossier._mask_reflection_fences()` の同じ本文を使う。B 表は先頭セル、一般段落は祖先 B を優先し、祖先が無い範囲だけ全ての明示 B を候補にする `reflection_line_bs()` を backfill の grep と共用する。段落中の他 B への言及で祖先 B を置き換えたり候補へ追加したりしない。fenced code の B 見出し・B 行・節番号を候補とその出典に使わず、コード例の番号も通常の raw な当たりには残す。mask は改行と文字位置を保つため、根拠欄の行番号は元の文書に対応する。
`python3 .github/scripts/suggest_reflection.py --self-test` は一時 LICENSES で、見出し境界、近い節番号、版をまたぐ出典、
既存の against / errata / B 行と、コード例の見出し・引用が候補を作らないことを対照する。実在の反映表や固定資料は書き換えない。
既存の Check 489 がこの自己試験を実行し、終了 0 と 24/24 の出力を要求する。反映内容の意味の判定は追加しない。

## Constraints

- 番号だけで引くので、床（70）の下の文書ごとの番号は同じ番号の別の節にも当たる。その範囲は file 名で絞って読む。

## Change impact

B の候補は、見出しの階層に従った所属を優先する。同じ段落の別 B への言及や、既に終わった下位の B 見出しを行き先へ取り違えない。`B1 + B2` の共同節は両方を返す。所属の計算は `_lib_dossier.b_scopes` と共有し、Check 501b の照合先と揃える。

- 行き先の種類（against / errata / B / 入口 / 1c）を足すときは、Check 501 の語彙（`_lib_dossier._REFLECT_VOCAB`）と揃える。

## Audience-specific notes

- **AI / 後任**: `--rows` の出力をそのまま貼らない。確かめ方の欄は、実際に読んで確かめた内容に直す。
