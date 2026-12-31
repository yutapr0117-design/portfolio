---
file: .github/scripts/measure_clause_overlap.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSES/ACD-1.4-DRAFT.txt (測る対象) / LICENSES/ACD-OSI-BOTTLENECKS.md (B3 / B13)
---

# .github/scripts/measure_clause_overlap.py

## What

ACD の草案と試作文について、条の重複と「効果を運ぶ語」の差分を数える道具。

- 単体: 条（`  N.M  …` の形）ごとの語数・全体の語数、条をまたいで 6 語以上一致する言い回しの全数（条の組・語数・本文）、言い回しごとの族
- `--compare BEFORE AFTER`: 条ごとの語数の差と、効果を運ぶ語（主体 / 許諾の動詞 / 範囲 / 除外・限定 / 条件・時点）の出現回数の増減
- 比較では、先行詞の無い指示語（those / these / that / such + Section(s) / provision(s) …）の Before / After も出す。同じ条の中で、それより前に条番号が無ければ宙に浮いている（2026-11-04、§2.8 の理由の文だけを外した私の試算版で末文の "those Sections" が先行詞を失ったのを、25 が読んで見つけた —— 道具は見ていなかった）

- 比較では、**外した語に依拠するドシエの箇所**も出す（`LICENSES/*.md`。`rounds/` と CHANGELIST / CLARITY-TRIAL / ADVERSARIAL-TRIAGE の作業記録は除く）。本文の中の参照だけを見ると、§6.5 の前半を外す試作 h1 は通るが、提出文 `submission.md` §B.0 はまさにその前半を根拠に *"for the reason §6.5 gives"* と引いていた（2026-11-04、bb の提案・25 が同意）。審査者向けの文書（submission* / review-responses* / clause-reference / faq / comparison / against / objection-map / REVIEWERS / SUBMISSION-MATERIALS / READY-TO-SUBMIT / QUESTIONS-FOR-COUNSEL / README）は「その版を対象にするなら書き換えが要る」として、errata / BLIND-SPOTS* / SELF-AUDIT / discussion-log / review-corpus などの記録は「当時の本文を引く」として分けて出す（記録を書き換えると履歴を偽る）。`against.md` はファイル単位で外向き: 入口が審査者に読ませる全ラウンド通しの一覧で、版を付けない現在形の行は出す版が変わると偽になる。日付の有無で行を分けると、日付を含む #133 を落とす

- **そろえ残し**（2026-11-15）: `--compare` は、試作が「the A」を「the A and the B」/「neither the A nor the B」へ増やしたとき、変わった条を参照する文や、A を含む 3 つ以上の列挙で、A だけが残り B が無い文を出す。T67（§12.2 に consent）で 9b と 30 が人の目で見つけた §12.3 と §2.4 の 2 件を出し、1.3 → 1.4 草案の全差分では 0 件（冠詞を両方に持つ対に絞る前は 23 件の誤検知）。語を 1 か所だけ揃えると、揃えていない場所との対比が「B は含まれない」と読ませる。

- **--sync の読み直す候補**（2026-11-15）: 変わった条を名指す、いまの草案を述べる外向きの文書（SUBMISSION-MATERIALS・REVIEWERS・READY-TO-SUBMIT・QUESTIONS-FOR-PRACTITIONERS・ADOPTING・OSI-APPROVAL-PLAN・ACD-OSI-BOTTLENECKS*）の行を出す。T67 の後に材料 §1b の「§12.2（放棄できない法域での不行使）」が古いまま残り、50 が手で拾った（#3144）。条の中身の言い換えは機械で正誤を決められないので、候補として出す。

## Why

2026-11-04、オーナーが共有した別の AI の見解（B3 / B13 —— 法的な明瞭さ・解釈の負荷を、許諾の範囲・主体・効果を保ったまま、重複と読みの分岐を減らして下げる）を材料に 3 人が判断して進めた検証の分担のうち（課題設定は別の AI のもので、オーナーの指示ではない）、5a の受け持ち（KPI を機械で数える / 試作への反例探しの起点を作る）。人の目は「同じ働きを言い直している」箇所を拾うが、拾い漏れを数えられない —— この道具はその**対照**である。

## How

```
python3 .github/scripts/measure_clause_overlap.py LICENSES/ACD-1.5-DRAFT.txt
python3 .github/scripts/measure_clause_overlap.py --min 8 LICENSES/ACD-1.5-DRAFT.txt
python3 .github/scripts/measure_clause_overlap.py --compare LICENSES/ACD-1.5-DRAFT.txt <試作>
python3 .github/scripts/measure_clause_overlap.py --guard <試作>          # 468u の目印（効果を運ぶ句）が残っているか・468r の状態の語が無いか
python3 .github/scripts/measure_clause_overlap.py --uses <草案> Work "Computational Use"   # 定義語を使う条と回数
python3 -m doctest .github/scripts/measure_clause_overlap.py   # 節見出し・後書き・実際の条文変更の対照
```

比較では、内容が変わった条を参照している箇所（`Section N.M`）も全件を文脈つきで出し、参照先の内容を述べる形（前後に purpose / states / explains / why など）に ⚠ を付ける。文を外すと、その文を「理由」や「目的」として指していた参照が宙に浮く（2026-11-04、F3 の T3 で §9.4 "Section 11.3 explains why …" が、外す候補の理由の文そのものを指していると分かった）。括弧の指し先も中身に依拠しうるので、全件を読む前提。

`--guard` の目印の一覧は `_lib_draft_markers.py` の `EFFECT_MARKERS_468U` だけに置き、Check 468u と同じものを読む（2 か所に持つと食い違う・2026-11-12 に `checks_license_draft.py` から移した）。`--uses` は、定義を狭める試作（例: B15 の検証で §1.3 の "Work" を狭める）の前に、到達範囲が変わりうる条を一覧にする。

族は「同じ言い回しを共有する条の集合」で数える。条を言い回しで結んだ連結成分も参考に出すが、汎用の言い回しが数珠つなぎにする（1.4 草案では 37 条が 1 つになる）ので族の数には使わない。

短い一致を長い一致へまとめるときは、正規化した**単語の列**と、その句を共有する条の集合を照らす。文字列の部分一致ではないため、`use` で始まる句を `reuse` で始まる別の句の切れ端として消さない。正常な部分句の統合とこの非同一語の対照は `--self-test` で実行し、Check 489 でも毎回確かめる。

## Constraints

- 2026-12-23: 文の単位の分析 16 個（`changed_sentences`・`pronoun_shift`・`dangling`・`coordination_gaps`・`universal_scope`・`universal_mark` と、`_SENT` ほか正規表現の定数 10）は `_lib_clause_sentences.py` へ無改変で移した（935 → 788 行）。ここは同じ名前で import し直すので、`--compare` の出力と、`_lib_sentence_occurrences` の `from measure_clause_overlap import _SENT, changed_sentences, pronoun_shift` は変わらない。
- `refs_to` は `Sections 8.1 to 8.4` の途中の条、`Sections 3 to 5 and 8` の節全体も読む。実在する条の集合へ展開し、表示する文脈は範囲全体を含める。`--self-test-references` は Check 489 から外部取得なしで実行する。

- **測っていないもの: 法的効果。** 語の一致は同じ働きの証拠ではなく、語の消失は効果の消失の証拠ではない。出すのは「人が読んで確かめるべき箇所の一覧」まで。
- 効果を運ぶ語の語彙は網羅ではない。ここに無い語の消失は拾わない。
- 品詞は見ない。許諾の動詞の語が名詞として使われる形（直前が the / these / those / its / any / every / each / a）は数えないが、それ以外の名詞用法は数えてしまう（2026-11-04 に §2.8 の試算で「the grants themselves」を動詞と数えた誤検出から足した）。
- 語数は条の本文だけで、見出しや冒頭の変更一覧を含まない（草案が冒頭で申告する語数とは別の数）。条の切り出しは `moved_clauses.clauses` と共用し、最後の条も `END OF TERMS` の手前で止め、その後の説明を含めない。後書きだけの変更を条文変更に数えず、実際の条文変更は比較する。条を1つも読めない入力は exit 2 で止まる。

- 文書をまたぐ照合は、外した **5 語の連なり**（空白・大小・引用符と `*` `_` を正規化）と、理由を本文に帰す形（"§N.N gives" / "Section N.N's own text" / "§N.N 自身が述べ" 等）だけを見る。**言い換えは拾わない** —— `faq.md` A8 の *"because Covered Rights exclude patents"* は構造を自分の言葉で述べるだけで、理由の文を外しても真のままなので、拾わないのが正しい。
- 照合する句は 2 段: 変更後の本文の**どこにも**無い句は常に出し、その条からは消えたが他の条や PREAMBLE に残る句は**行がその条番号を名指すときだけ**出す。段を分けたのは実測による —— 文単位では残った後半まで拾って 29 件中ほぼ全部が誤検出、本文全体だけで差し引くと試作 f の誤検出 8 件は消えたが `clause-reference.md` の 8.4 行（本物の依拠・句は他の条にも在る）を落とした。偶然 5 語が一致するだけの行（試作 e で `review-responses-clauses.md` の §15.7 の説明が §2.8 の句と一致）は残るので、出た行は全件を読む。
- 同じ 5 語の連なりが複数の条から消えたときは、元の条番号をすべて保持する。本文の他所に残る句でも、その行が消えた元の条を名指していれば候補に出す。最後に調べた条の番号で前の条を上書きしない。表示は従来どおり文書の 1 行につき最初の一致 1 件である。
- 同じ句を複数の条から外したときは、削除元の条をすべて照合候補として保つ。句を最後の条だけに結び付けると、それより前の条を名指す説明を見逃すため。表示は従来どおり文書の 1 行につき 1 件で、その行に合う条を示す。
- 語数は条の本文だけで、見出しや冒頭の変更一覧、`END OF TERMS` とその後の注記を含まない（草案が冒頭で申告する語数とは別の数）。終端の3語を最終条へ加えていた旧集計とはその分が異なる。過去の実測表は再測定した値として読み替えない。
- 残存を調べる本文も、状態ブロックの後から `END OF TERMS` の前までに限る。変更一覧や末尾の注記が旧文を引用していても、本文に残るとは数えない。同じ句を複数の条から外したときは、全ての元の条番号を保持して行の依拠先と照合する。
- `ACD-1.4.clause-reference-2.md` のような番号付き分冊も外向きの逐条説明として扱う。分冊だから過去の記録へ分類されることはない。
- 5 語の連なりは文の中だけで作る。文をまたぐと、文末に語を足しただけの試作 i（§2.7）で "holds. Where" の連なりが「外した」と数えられ、語を足す案の対照が誤検出になった。
- 通常段落と同じ深さの blockquote では、soft wrap を越える5語一致も追加する（`_lib_reliance_wrap.py`）。空行・見出し・表・list・code・hard breakの境界は越えず、最初の語の元行を報告する。単一行の結果は保持し、同じ開始行を重ねない。`--self-test-reliance-wrap` の34対照を Check 489 で実行する。
- ドシエの条番号は 1.0 の番号で書かれていることがある（1.0 §1.2 = 1.4 §1.3 など）。番号の形の一致は「版の条番号に注意」として出す。
- 外向きの定義には、旧名の `ACD-1.0.faq.md` と改名後の `FAQ.md` の両方を含める。大小文字の変更で FAQ を記録扱いにしたり、この定義を借りる引用・条番号の drift 測定の走査先から外したりしない。

## Change impact

- 草案の条の書式（2 空白 + `N.M`）が変わると条を切れなくなる。
- 変更文と代名詞は `_lib_sentence_occurrences.sentence_alignment()` で同文を出現順に一度ずつ対応させる。重複を集合に縮めず、二度目の文を最初の出現へ戻さない。対応しない同文は追加・移動の候補として出し、変更された先行文とともに人が読む。Check 489 が追加・削除・移動・無変更・二度目の代名詞の対照を実行する。

## Audience-specific notes

- **AI**: 試作が出たら比較モードを回し、減った「効果を運ぶ語」を反例探しの起点として渡す。数字は Before / After の両方を同じ道具で出す（片方だけ別の数え方にしない）。

**`--guard` は 1.8 の trials の草案にも 468 系の字の照らしを当てる（2026-12-28・機械層）**: 1.8 の草案は `docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt`（LICENSES/ の外）に置くので、作業中の草案だけを読む 468 系の Check を受けない。字だけで決まる 3 つ —— 使われない定義語（`_lib_draft_counts.defined_term_uses`・468 と同じ関数）・Section の参照の欠け（2026-12-29 から `unresolved_references` が列挙の各番号・範囲の両端と順序・同じ条の小項目の見出しを確認）・区切り線より下の 80 桁を越える行 —— を `--guard` が出し、どれかが在れば exit 1。1.7 の草案と本文の 1.8 の草案は 0 件、参照を 2.95 にし定義語を Wurk にし 1 行を伸ばした変異は 3 種とも出た。 **同じ日に 468 の残りの字の照らし 3 つも足した**: 本文側の義務語（468g の型・一覧は `_lib_draft_markers.DEONTIC_468G` を Check 468g と共有）・非 ASCII・節番号の連番。shall を入れ・節番号を飛ばし・é を足した変異で 3 つとも出た。

**`--guard` は 468r も当てる（2026-11-12）**: 468u の目印に加えて、作用の条の「いまの状態」の語と、条から消えた除外の句を出す（一覧は `_lib_draft_markers.py`・Check 468 と共有）。どれかが在れば exit 1。

**`--compare` の代名詞の段（2026-11-12・portfolio-aa の依頼）**: 文そのものが変わったか、直前の文が変わった文の代名詞（they / them / their / it / its / those / these / such）を挙げる。T56 は、E71 で直前の文を複数形（*either licence*）にした結果、§8.6 の *them* の先行詞が「許諾」と読める側へ動いた型だった。その変更の commit（15d5eb76・2026-11-01）の前後に当てると、§8.6 の *them* を「直前の文が変わった」として挙げる。先行詞を決めるのは読む人で、道具は読む場所を絞るだけ（形式主語の *it* も出る）。

**`--sentences` / `--sync` と代名詞を解いた言い換え（2026-11-12・portfolio-aa の依頼・オーナーの「草案をどんどん良くし続けて」を受けて）**: `--sentences DRAFT [N]` は作用の条の文を語数の多い順に出す（長文を分ける試作の起点・いまは §16.4 の 89 語が最長）。`--sync BEFORE AFTER` は採る commit で直す場所を出す（冒頭の This draft・逐条の下書きの該当行・変更前の総語数を書いた行。CHANGELIST の主表と内訳は常に直す）。`--compare` の依拠の探索は、外した句の代名詞（them / it / those / they / these）を、直前の語 + 冠詞 + 変更前の条の語（単数・複数とも）に置き換えた言い換えも拾う（T56 で aa が grep で拾った "alongside the licences" の型。日本語の訳語は拾わない）。

**`--compare` の比較・照応の句と許可の声（2026-11-12・portfolio-00 の報告）**: 変わった文の中の比較・照応の句（*the same / such / similar / likewise / equally / to the same extent / thereof* など）を挙げ、相手が書かれているかを読ませる（T59 の *to the same extent* は相手が書かれず 2 通りに読めた）。条ごとの許可の声（*is permitted / is allowed / is entitled / is authorised / may*）の数が増えた条に印を付ける（T57 の *Such distribution by the Steward is permitted* は制限の例外から許可の付与へ声が変わった）。T57〜T59 の写しに当てると両方を挙げる。

**`--it-subject` と言い換えの段の機能語（2026-11-12・portfolio-aa の T60）**: `--it-subject DRAFT` は、主語が条や文書（Section N / This Section / This Dedication / Nothing in …）の文の中の *it / its* を全数出す（文の主語と違うもの —— Dedicator や Work —— を指す *it* の型）。1.4 草案で 14 件（T60 を当てると 11 件）。代名詞を解いた言い換えの段は、代名詞の直前が機能語（*which / that / with* など）のとき当てない（T60 の *through which it* で 25 件の雑音が出た。T56 の 2 件は残る）。

**2026-12-01・最小一致語数:** `--min N` は1以上の整数だけを受理する（既定6）。0以下・非整数・値の欠落は本文を読む前にexit 2で停止する。0語の空列を全ての条に共通する句として扱い、無関係な条に重複を作る経路を閉じる。正の整数表記（`1`・`06`・`+8`）と既定の出力を保ち、`--min-self-test` を Check 489 から実行する。

**使用例の入力（2026-12-01）:** 上の例は現在の作業草案1.5を測る。確定版1.4を測る場合は `LICENSES/ACD-1.4.txt` を渡す。`ACD-1.4-DRAFT.txt` は本文ではなく、凍結後の案内だけを置くpointerである。`<試作>` は実際の試作本文のパスへ置き換え、同じ版の本文を比較する。0条の案内を入力して得た0件を、重複や変更がない証拠にしない。

**2026-12-01・計測できない入力:** report/compare/guard/uses/sentences/sync/it-subjectは、対象から条を一つも読めないとき、結果を表示する前に入力名つきの診断・exit 2で止まる。空file、空白、本文でないpointerを0条・変更0件として扱わない。正常な1条以上の本文と、同一本文を比べた正常な差0は保持する。計測用の入口で検証し、他のscannerがimportする低水準の `clauses()` の契約は変えない。`--input-self-test` を Check 489 から実行する。
