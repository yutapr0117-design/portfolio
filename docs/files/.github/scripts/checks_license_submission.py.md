---
file: .github/scripts/checks_license_submission.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2027-01-01
canonical-ref: .github/scripts/check_repository_consistency.py (集約器) / docs/architecture/check-repository-consistency-map.md (全 Check の一覧) / docs/architecture/total-check-runbook.md §9 (総数の権威)
---

# .github/scripts/checks_license_submission.py

Check 472 は `renumber_refs.rewrite_regressions()` も呼び、版を名乗る参照、複合参照、文書内の節、引用を自動移行で壊さないことを検査する。正常な単独参照の変換も対照に含む。

## What

**LICENSES/ のうち「審査者が直接受け取る面」だけを検査する consistency Check module。**
3 つの Check を持つ ——**463**（提出パケットの「送る文面」が OSI の要求項目を含むこと）/
**472**（提出側の文書の条項引用が、提出対象の版に実在すること。472b 版の一致・472c 入口の検証コマンド・
472d 入口の "In one screen" の位置・472e placeholder 0 の限定）/
**473**（来歴の開示が、否定の半分だけで現れないこと）。

## Why

**`checks_license_dossier.py` が 914 行になり Check 52 の advisory (800) を越えたため、
圧縮ではなくテーマ分割で出した。** 本リポジトリの規律は
「**advisory は上げて黙らせるのではなく、BLOCKING (1,000) の手前で塊を切り出す**」である。

**分ける基準は「対象が誰の手に渡るか」**。残った側（`checks_license_dossier.py`）は
**ドシエの運用記録**についての Check（投稿先 / 索引 / 鮮度 / errata↔変更リスト /
`rounds/` 在庫 / 表紙 / 発信停止）で、**壊れたときの損害は「記録が古い」**である。
こちら側が壊れたときの損害は「**審査者が誤った物を読む**」で、質が違う。

## How

- **2026-09-24: 468（次版草案）を `checks_license_draft.py` へ出した。** 801 行で advisory (800) を越えたため。
  草案は「まだ誰にも渡していない」面で、ここが守る「審査者がいま受け取る面」とは損害の質が違う

- 集約器 `check_repository_consistency.py` の `CHECK_SOURCE_FILES` に登録し、
  `_checks_license_submission.run(_ctx)` で呼ばれる（**Check 431 が実在 ⟺ 登録 ⟺ 実行を強制**）
- `run(ctx)` は `ROOT` と `check` だけを bind する。**未 bind の名前を使わないこと** ——
  Check 473 の初版が ctx の `read()` を呼んで `NameError` を投げ、
  それを裸の `except` が握り潰して **79 file すべてを読み飛ばしたまま緑を出した**
  （`against.md` #189）
- 移動は**逐語**で、条文ロジックは 1 バイトも変えていない

Check 477 は貼り付け本文の Version 行で正本を選び、凍結ファイル冒頭の管理ヘッダを除いた本文を空白正規化して比べる。全版共通の表題だけで1.0を選ばない。未知版・語の改変・途中の切断は停止し、本文のない通常の投稿は対象外とする。`python3 -m doctest .github/scripts/checks_license_submission.py` で版別の正例と異常系を検証できる。

Check 472b の過去版の明示は、`§ 1.3` や `Sections 1.2 and 1.3` の条番号列を除いてから判定する。条番号そのものを別の版の名乗りと数え、現在の提出対象にない引用を黙って許さない。切り出しは `clause_ref_lint.without_clause_numbers` と共用する。

## Constraints

- Check 463 の legal-review 行は、レビューの有無について文字を含む開示を求め、答えを `None` に固定しない。現在の不在の開示、具体的なレビューの開示、空欄・空白・記号だけの欄の6対照を、表へ適用する同じ条件で毎回実行する。開示の事実性・品質をこの条件で認定するものではなく、現存する「弁護士のレビューは無い」という資料は変更しない。

- Check 472i は `_lib_reviewer_languages.file_entries` で入口の 2 表の File 欄を読み、複数リンクの末尾も言語の照合へ含める。説明欄のリンクは追加対象にせず、見出し・区切り・コード例は数えない。空の言語欄や参照先の欠落を、他の行が下限を満たすことで見逃さない。English / Japanese の 30% と Mixed の 10〜90% の閾値は維持する。File 欄の 10 対照を同じ Check で実行する。

Check 472q は frontmatter の版とともに、`SUBMISSION-TARGET` が指す版の `UNIQUE-READING` の行の語法・根拠の記載形式を検証する。新しい草案がある場合も現申請版の台帳を読み、欠落・空の §19・必須の `根拠:` の欠損・分類ごとの根拠の記載不足を止める。法的根拠の意味や正しさの判定、草案の計測件数や未解決項目の変更をする処理ではない。

**2026-12-23（議題 146・機械層）**: 472 / 472q の面に、clause-numbers を宣言して審査者が出す版と並べて読む 4 冊（`FAQ.md`・`FAQ-2.md`・`EXAMPLES.md`・`ACD-1.0.objection-map-reasoning.md`）を足した（472 は 10 → 14 面・472q は 8 → 12 面。足す前は、出す版を替えても 1.4 の宣言のまま緑で残った）。あわせて「歴史の記録の冊」（議題 146 の B）の書き分けを入れた: frontmatter に `clause-numbers-role: record` を持ち、`clause-numbers:` が凍結した版を名乗る冊は、472 の条の実在と 472q の宣言の照らしを、出す版でなく宣言した版で行う（`_lib_applied_clause_refs.face_numbering`）。面から外さないので、記録の冊の番号の打ち間違いは引き続き止まる。`clause-numbers:` の値は変えないので、宣言を読むほかの 5 つの読み手（470d・508・quote_clause_binding・screen_pr_diff・declaration_fit）はそのまま。草案（凍結していない版）を名乗る記録は 472q が止める（番号が動く）。どの冊を記録にするかはドシエが冊ごとに決め、frontmatter に 1 行を足す。確かめた対照（写しを書き換えて戻した）: 新しい面の FAQ.md に 1.4 に無い §15.7 → 472 が FAQ.md を名指して RED。出す版を 1.5 にすると、役の無い REVIEWERS-RECORD は 472 と 472q に並び、`record` を名乗ると並ばない。`record` で `ACD-1.6`（草案）を名乗ると 472q が「凍結した版でない」で RED。

- Check 463 / 463b の材料表では、必須項目に対応する行を一つにする。同じ答えを含む重複も、空欄を含む重複も、読み手にどの行を使わせるか曖昧になるので停止する。和文の行は辞書へ畳まずに保持し、既存の項目の照合条件で数える。任意の別項目や gap (a)/(b)/(c) の補足行を一律に禁止しない。
- `requirement_row_failures()` の8対照を毎回実行する。既存の行の有無・事実欄の条件と分けて一意性を確かめ、事実の正しさや法的レビューの質を認定しない。

- root `LICENSE` の適用版は `_lib_applied_license.applied_acd_match()` から読む。一意な `SPDX-License-Identifier: LicenseRef-ACD-N.M` 行だけを受け入れ、本文・path・凍結 pin との照合には `ACD-N.M` を使う。凍結した歴史本文の識別表記は読み替えない。

- **`# ── N.` の section header と docstring inventory の bijection は Check 45 が強制する。**
  片方だけ動かすと RED
- **番号は動かさない。** 他文書が `Check 463` のように番号で参照しており、
  `Check 471(c)` が「実装の最大番号を超える参照」を見ている
- **例外を握り潰さない。** 落ちた検査と、何も見つけなかった検査は同じ出力を出す

## Change impact

Check を足すときは docstring inventory + `# ── N.` + map + runbook §9 を同じ commit で
（自己整合 Check 45 / 70 / 105 が同時に検証する）。**行数が 800 を越えたら、
また圧縮ではなくテーマで割る。**

## Audience-specific notes

- **審査者**: ここに在る 3 つは、あなたが実際に読む面（送る文面・条項引用と入口ページ・来歴の開示）を
  機械で縛っている層である
- **後任 AI**: **新しい Check の行き先はこの 2 分割で決める** ——
  審査者が受け取る面なら本 file、次版の草案なら `checks_license_draft.py`、運用の記録なら `checks_license_dossier.py`

## 2026-09-26: 472f

提出パケットの**版に紐づく欄**（識別子・Version・版付き URL・件名・SPDX 依頼の Full name）が `SUBMISSION-TARGET` と一致することを強制する。確定手順 (3) は「Check 444 が一致を強制する」と書いていたが、444 は `submission.md` を読んでいなかった。照合数の下限（10）は、欄の書式が変わって検出器が見失ったときに黙って緑になるのを防ぐ。

§A の「SPDX identifier」、§A.0 の「SPDX Identifier:」、§B.0 の「SPDX or ScanCode identifier」に `LicenseRef-` 形式の値があれば、一つずつ `LicenseRef-<SUBMISSION-TARGET の値>` と照合する。例えば提出対象が ACD-1.4 のとき、ルートの適用版を写した `LicenseRef-ACD-1.6` はその行で止まる。利用実績の行や旧版の ScanCode 申請履歴にある版番号は比べない。登録状況は判定せず、ローカル識別子の記載も必須にしない。この追加照合は既存の下限に算入しない。

## Check 463 の事実欄の空欄判定

§B.0 の事実欄は、必須の語句に加えて少なくとも一つの Unicode の文字または数字を必要とする。`—`・`…`・Markdown の装飾記号だけの欄を、回答済みの根拠へ数えない。明示的な `None` / `N/A`、日本語などの回答は保持する。14 対照を Check 463 から実行する。これは記述の有無の検査であり、書かれた事実の正しさを判断するものではない。

## 2026-11-30: 472c の実行結果

期待件数だけでなく、終了コード・stderr・digest 検証の全行を `_lib_review_commands.py` で照らす。
期待数の `OK` の後に別の `FAILED` があっても、旧判定は成功だった。`grep -c` の未一致
（終了 1・0 件）は保持し、正常・部分失敗・異常終了の doctest も同じ Check から実行する。

## Check 463 の要件表の出所

§B.0 と申請日の資料は、`_lib_submission_source.requirement_source()` で fenced example と HTML comment を除いてから読む。例・非表示の表で正式な材料の欠落を補わず、不完全な例の後にある正式な表も読めるようにする。既存の必要項目と充足条件は維持し、17 条件の合成対照を同じ Check 463 に接続する。資料自体への追記や事実の判断は行わない。
- 2026-12-24（機械層）: docstring の 472 の項に、472r（本体は checks_license_entry.py）の 2 行を足した。
