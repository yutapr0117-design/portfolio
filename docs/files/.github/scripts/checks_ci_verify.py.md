---
file: .github/scripts/checks_ci_verify.py
audience: ai, human (新卒), 監査人, 学術研究者, 第三者全般
last-updated: 2026-12-29
canonical-ref: .github/scripts/check_repository_consistency.py (monolith / CHECK_SOURCE_FILES) / docs/incident-artifacts/decision-v80-phase4-bloat-reduction-1000-line-threshold.md (C-first split protocol) / docs/incident-artifacts/improvement-notes-claude-v80-phase4-checkpy-split-track-full-handoff.md
---

# .github/scripts/checks_ci_verify.py

2026-12-01: Check 489 は fetch_osi_watch の通信しない要約対照も実行し、同じ更新日で本文が変わった場合の検出と、生成ノイズを差にしないことを確かめる。

## What

`check_repository_consistency.py` 分割トラックの 27 個目の split module。CI 検証チェーンの配線を守る Check **345 / 346 / 347 / 437 / 486 / 487 / 488 / 489** を内包し（当初は連続クラスタ 345-347。437 / 486 / 487 / 488 は同じテーマで後から加わった）、`run(ctx)` で monolith から呼ばれる。

- 345(package.json verify が全 4 検証層を連結) / 346(CI workflow が consistency guard 自体を実行) / 347(CI behavior e2e gate が実行され BLOCKING・347b で ADVISORY screenshot の失敗を表に出す) / 437(install の step timeout が単一ソースで mirror doc と一致) / 486(CI の presence 型 advisory `grep -q X F || echo ::warning` がいまの tree で一致する ―― 対象が移ると毎回鳴り続ける形で壊れるため) / 487(bot が commit するファイルを STATUS 生成器が読むなら、その bot が STATUS.md を同じ commit で再生成する) / 488(すべての workflow job が timeout-minutes を持つ)。 / 489(版確定日に手で回す道具が今の tree で動く・`.github/scripts/*.py` 全件の構文)

Check489 は `update_binary_aio_organization.py --self-test` も実行する。MP3 の日付・Organization writer の 29 対照（実 CLI 8 条件を含む）を一時コピーのみで回し、NUL payload を padding として消す退行、音声の変化、境界不明の入力への書込みを検出する。

## Why

owner 合意 C-first の check.py 段階分割（**Phase 30**）。345-347 は「CI verification-chain wiring」テーマの **連続 self-contained クラスタ**。各 Check は package.json / CI workflow YAML を自前で読み global content 依存なし。annotation+def-aware free-var 分析で外部依存ゼロ確認。global→nonlocal 変換 0 箇所。**NOTE: 隣接の 344（style.css @layer・style glob）/ 348（`_has_pr_main_trigger348` gap）は残置。**

## How

- Check 489 は `archive_census.py` を隔離した合成2通のcacheで11回実行する。Subjectの大小文字・コロン前後の空白・折り返しで返信を落として率を膨らませないことと、`X-Subject`/本文の件名を拾わないことを確認する。実アーカイブの取得・測定は実行しない。
Check 489 は `find_quote_retractions.py --self-test-subject` で、既知の返信接頭辞を持つ同じ会話を束ねつつ、別のライセンス・版・意味のある件名を混ぜないことを両モードで検査する。

Check 345 は検証名の文字列出現ではなく、実際の `verify` script を `&&` の各段へ分割して、それぞれが単独の `npm run NAME` であること、4つの必須層が指定順でちょうど1回ずつ含まれることを検査する。追加の `npm run` 層は AND 結合に限り許可する。`||`・`;`・pipe・echo・コメント・逆順・重複は通さない。正常系と反例13件を同じ Check 345 が毎回 self-test する。


Check 347 も同じく YAML の実際の `run` から Playwright の正しい `--grep-invert 'screenshot regression'` を確認する。ステップの後ろに置いた `continue-on-error: true` や `if` による無効化、echo/pipe/OR/セミコロンによる検査結果の隠蔽を除外する。14件の正負対照をCheck 347自身で確認する。

Check 346 は YAML の `jobs[*].steps[*].run` を解析して実コマンドが `python3 .github/scripts/check_repository_consistency.py` と一致することを確認する。単なる文字列検索では、echo・ステップ名・コメント・条件で無効化した実行・`|| true` 等を見誤る。条件付き job/step、continue-on-error、追加の失敗隠蔽コマンドを拒否する。両向きの自己テスト13件を同じ Check 346 に置く。


Check 489 は `clause_ref_lint.py --self-test-declaration` で、版の宣言の空欄や否定・コード例が文書全体の照合を免除しないことと、既存の完全な宣言が免除されることを検査する。

Check 489 は Check 476 の引用除外を実行する 24 対照も持つ。第三者引用の折り返しを除外しつつ、引用外の誤った本数を元の行番号で検出することを本文と mirror の両方で確かめる。

- Check 489 は `correction_unit_selftest_errors()` で実 Check 473b の段落境界を検査し、折り返した是正史を受け入れつつ、別項目の訂正印で現在の言明を通さないことを守る。

- Check 489 は `attribution_wrap_selftest_errors()` で実 Check 470 を一時 corpus に適用し、引用を折り返しても帰属の判定と検査対象数が変わらないことを確認する。

- 2026-12-23: 489 が名で呼ぶ自己検査 6 本（`attribution_wrap_selftest_errors`・`attribution_range_selftest_errors`・`comparison_argument_errors`・`submission_argument_errors`・`reference_context_errors`・`attribution_annotation_errors`）は `_lib_ci_selftests.py` へ無改変で移した（936 → 705 行）。ここは同じ名前で import し直すので、489 の呼び出しは変わらない。

Check 489 は `attribution_range_selftest_errors()` で実 Check 470 の範囲と列を検査する。範囲の中間条を含める正常系と、単なる列・範囲外・未知の条・引用内の番号を誤って受け入れない対照を持つ。

Check 489 は引用 drift 2 道具の実 CLI を 18 対照で検査する。submission gate の実 main も合成の通過・停止条件を用いた 10 対照で検査し、不正な引数では origin・gate の判定を始めないことを確かめる。引数なし・比較元だけ・同じ版同士・help を保持し、余分な引数や不正な版指定から測定結果を作らないことを確かめる。
Check 489 は読み合わせ表と移行下書きの実 CLI へ 20 文を渡す 39 対照も実行する。OSD の対応行・ACD へ移った主語・単語の中の MIT と、実際の外国ライセンスの参照を区別し、一時 file だけで書換えを確かめる。

Check 489 は `find_quote_retractions.py --self-test-sender` で、表示名が変わった同じ mailbox の後続を拾い、別人や曖昧な From を同一差出人と扱わないことを検査する。

- Check 489 は法源 PDF の stream を合成入力で確かめる。無圧縮の本文、filter の指定順、Length による境界を `pdf_text.py --stream-self-test` へ通し、抽出不能なのに字化け 0 と見える退行を検出する。PDF 全体の読み順・フォントの正しさの保証ではない。
Check 489 は実 `--attribution` CLI に一時 mbox を与える 10 対照も実行する。本人の `>>…<<` 注記を保持しつつ、転送・添付・再引用の注記を外側の送り手へ帰属させない。

- monolith が `_ctx = SimpleNamespace(...)` を組み、**元の実行位置（Check 344 の後・348 の前）**で `checks_ci_verify.run(_ctx)` を呼ぶ（順序保存・連続ブロックゆえ reorder なし）。
- `run()` は `ROOT`/`check` を ctx から unpack し `import re, json`。
- `ctx.check`/`ctx.errors` は monolith と同一オブジェクト参照 → byte-equivalent。
- `_aggregate_check_numbers()` が `CHECK_SOURCE_FILES`（本ファイル含む）を横断集約。
- Check 489 は読了の対象照合を一時 mbox 7 条件で検査する。存在しない会話の件名・開始日から読了記録を書き始める退行を止める。実際の読了は追加しない。
- Check 489 は `_lib_dossier.py --self-test-register` の21対照を実行する。英語索引が日本語の追記の節番号を同じ B の行に持つか、番号の接頭辞だけで成功させないことを確認する。実資料の追記欠けを ADVISORY とする Check 503 の運用は変えない。
- Check 489 は不足アーカイブの年の導出を 7 条件で検査する。--fetch の実呼出経路を一時資料とモック応答で照らし、実アーカイブの取得は行わない。
- Check 489 は逐語引用の 400 字境界と長文の抽出を一時資料の 9 条件で照らす。外部取得をせず実mainの照合経路も確認する。
- Check 489 は `build_private_phrase_hashes.py --self-test-sources` で、別々の公開原文を継いだ8語を除外せず、登録したhashがCheck 492の読取りへ届くことを対照する。
- Check 489 は逐語引用の取得候補が 200 月を越える場合と cache・明示上限の境界を 8 対照で照らす。実 main から模擬 HTTP・再照合まで通し、実アーカイブへ接続しない。

Check 489 は審査写しの照合を 6 対照で毎回実行し、囲みの無い mbox・分冊の継続部分の改変・欠落した分冊を照合対象から黙って落とさないことをネットワーク無しで確認する。
- Check 489 は `pdf_text.py --self-test` の標準ライブラリだけの対照も回す。同じ code に異なる Unicode がある PDF の本文を成功出力しないことと、正常な map、既存の文字列・escape・符号幅の挙動を一緒に照らす。実際の法源 PDF は CI の入力にしない。
- Check 489 は `list_open_items.py --self-test-trials` も実行する。試作の依頼だけを回答と誤分類しないこと、
  実際の回答・同じ行への追記・節の境界・従来の先行登録を一時ファイルで対照する。
- Check 489 は `list_open_items.py --self-test-legal-sources` で、法源の欠落が計測器から残作業一覧へ届き、出典の復元で解消することを対照する。
- Check 489 は `scan_draft_terms.py --self-test-spelling` も実行し、接頭辞が同じだけの語や共通語形を綴りの併用に数えない 16 対照を検証する。
- Check 489 は `list_open_items.py --self-test-pass-fail` も実行し、合否の未充足・未審査の明示と既済・直後の否定・過去の説明を分ける 16 対照を検証する。
- Check 489 は `list_open_items.py --self-test-advisory` で、現行の中黒を含む warning ラベル・本文内のコロン・正常な旧形式・読めない annotation の 12 対照を実行する。
- Check 489 はメール密度の合成 mbox 6 対照も実行する。短い文の語を分子に入れたまま、文数から落とす退行を止める。外部アーカイブの取得・再測定は行わない。

Check 489 は引用 drift の走査先に `FAQ.md` と `SUBMISSION-MATERIALS.md` が含まれることも確かめる。FAQ の改名で共有の外向き定義から漏れても、別の文書に引用が残るだけで道具の実行検査を通さない。

- Check 489 は `moved_clauses.py --effect-stamp-self-test` も実行する。EFFECT-DIFF の重複・不完全な印を正常な印で代用しないことと、従来の条参照抽出を doctest で照らす。

Check 489c は `measure_patent_reach.py` の両モードを22対照で回す。原文の `patent` の出現回数と表の値のずれ、出現の有無と許諾分類 `0` の両方向の矛盾、条件あり・条件なし、範囲の空欄・未知の許諾分類・許諾と範囲の不整合、列の欠落・増加、明示許諾の空集合を確認する。本文とハッシュが揃っていても、分類や表の不備を比較対象 0 として主張を再現したことにしない。
- Check 489 は `_lib_draft_counts.py --self-test` も回す。一時主表の 28 対照で費用列の整数・桁区切り・括弧注記を読み、不正な数値の先頭だけを足して合計が一致する退行を止める。実際の草案・CHANGES・CHANGELIST は対照に使わない。
- Check 489 は `_lib_draft_counts.length_claim_scope_selftest()` の 20 条件で、同じ行の語数を各版へ対応させ、同期が別版の正しい数を壊さないことを実 reader / writer で確認する。

- Check 489 は `prepare_gate_reading.py --self-test-publication` を実行し、合成3文字列だけで読み資料の完成前の非公開と、書込み・配置の失敗後に部分資料を残さないことを確認する。実際のゲート本文も一回限りの読みも使わない。

- Check 489 は `_lib_quotation_faces.py --self-test` の30対照も実行する。別見出しの URL / 未読が前の判例の出典として誤って通らず、直後の本文の出典を保持することを一時文書で確かめる。
- Check 489 は gap census 生成器の `--help` をキャッシュ・外部取得なしで照らす。ヘルプが生成に進み審査資料を上書きする退行を検出する。
- Check 489 は条番号移行の fenced block 保護を一時文書14条件で照合する。引用内の番号を変えず、引用の外の通常参照は変換する。
- Check 489 の `measure_clause_clarity.py` は `--diff` で手元の確定版と草案を比較する。
  外部ライセンスのキャッシュが無い CI でも測定を完了させ、比較相手を欠いた既定の比較表を成功扱いしない。
- Check 489 は `_lib_spdx_population.py` の 28 対照も実行する。両 gap 道具の実 CLI に固定した索引・本文応答を渡し、
  JSON フラグが不正なときに件数表や取得完了を出さず、既存キャッシュを保つことを確認する。外部取得は行わない。
- Check 489 は `renumber_refs.py --read-inputs-self-test` で全入力読取りの 13 対照も実行する。後方の入力を読めないとき、前方の文書を部分更新しないことを一時文書で確かめる。
- Check 489 は `probe_draft_scanners.py` も実行する。両 scanner の作業草案の一意性と空本文の拒否を、一時入力の実 CLI で確かめる。実在の草案や正式な結果は書き換えない。
- Check 489 は受領文の全入力の更新日時を 5 条件で照合する。複数月の写しを先頭の月だけの日付に縮める退行を止め、外部取得や正式な保存を行わない。
- Check 489 は署名と本文の `--` の違いを一時 mbox 6 条件で照らす。実表示と prose 測定が審査上の条件を署名として落とす退行を止める。
- Check 489 は `measure_clause_overlap.py --self-test-reliance-wrap` も実行し、通常段落・blockquote の折り返しと、構造境界を越えない34対照を確認する。
- Check 489 は `suggest_reflection.py --self-test` も実行し、終了 0 と 17/17 の出力で、候補の見出し範囲と出典の対応を一時 LICENSES に対照する。反映済みかどうかを判定する Check 501 の範囲は広げない。
- Check 489 は `suggest_reflection.py --self-test` も実行し、終了 0 と 24/24 の出力で、候補の見出し範囲と出典の対応を一時 LICENSES に対照する。fenced code の見出し・引用は候補と出典から除き、通常の raw な当たりに残ることも照らす。本文中の他 B への言及で祖先の B が置き換わらず、祖先が無い行の 4 個目の明示 B も残ることを対照する。反映内容の意味の判定は追加しない。

Check 489 は `_lib_descriptor_json_probe.py --self-test` も実行し、raw JSON の重複名が両測定入口・Check 460 の reader・次版変換・CI 451 / 451d / 468 で停止することと、正常な延べ参照数を対照する。

Check 489 は引用アーカイブ取得の 5 対照を毎回実行し、月途中の cache を更新できることと、取得・空応答・置換の失敗で既存の証拠を失わないことをネットワーク無しで確認する。

Check 489 は `checks_license_register_structure.py --self-test-objection-progress` も実行する。反論一覧の追随番号について、純粋な形式・所属の対照と、実 register / 自己申告 / 入口の読み取り対照を通す。正式資料を書き換えず、未存在の将来番号を追随済みとする退行、相矛盾する宣言の読捨て、古い実在番号まで BLOCKING にする退行を区別する。

## Constraints

Check 489 は `find_quote_retractions.py --self-test-sources` の一時mbox11対照も実行する。引用元が複数あるときに最古の1通だけへ縮め、別の会話の撤回を失う退行を止める。

- Check 489 は 470d の front matter 境界を一時資料の10対照で検査する。メタデータの `---` によって、条番号の版を宣言した文書が引用の照合対象から消えないことを確かめる。
- `_selftest_private_hash_compat.py` の18条件は、合成した既存形式のhashを一時Gitで `read_hashes` → `tree_hits` へ渡し、builder CLIのキーと公開資料除外も対照する。引用比較での符号保持によって既存の私信検出キーを失わない。実私信を読んだり復元したりする検査ではない。
- Check 489 は `_selftest_signed_quotes.py` で実 CLI 17 条件を対照する。保存済み2012-03の条件つき賛否の正例と符号逆転・欠落、合成した数値・小数・括弧、通常の単語/版番号/日付を検査する。実資料のコピーと空cacheは一時rootだけに置き、原本・正式manifestは更新しない。
- Check 489 は `_selftest_private_input_encoding.py` の22条件で、私信hash登録の明示入力を復号できない場合の事前停止と、正常UTF-8の固定キー互換性を一時Gitと合成資料だけで照合する。

Check 489 は `verify_dossier_quotations.py --self-test-summaries` の実 CLI 5対照も実行し、逐語不一致を「正しい要約」と報告しないことを確認する。

Check 489 は `add_law_snapshot.py --note-self-test` の終了 0 と正の実行件数も確認する。法源の本文の冒頭・条内の注記を同じ行の規則で数え、注記でない引用を増やさない対照を実行する。実際の法源や取得記録は変更しない。

Check 489 は `add_law_snapshot.snapshot_write_selftest_errors()` で、写しを置いた後の同期・stage 失敗を終了コード 0 にしないこと、失敗時に途中成果物を案内すること、dry-run が書かないことを確認する。fixture は一時ディレクトリだけに作る。

- Check 489 は `check_submission_links_selftest.py` の合成 HTTP 応答と実 CLI で、提出 URL の未取得・到達不能を成功としないことを照合する。CI は外部へ接続せず、現在の URL が届くという認定には使わない。

Check 489 は `record_read.py --self-test` も回す。読了の更新計画が失敗したときの原本不変、成功とdry-runの件数、部分書込の復旧を一時fixtureで確認する。

- Check 489 は `_lib_quotation_faces.py --self-test-source-urls` の終了コードと専用成功表示を照合する。30条件×旧新の実506の60対照と、現行資料の結果一致を検査する。出典のホスト欠落を止め、通常のURL・IPv6・Markdownの表記とローカル写し・CELEX・未読の明示を保つ。検査は通信せず、実資料を書き換えない。

- Check 489 は `_selftest_cache_freshness.py` の 8 対照を実行する。同一保存原文を使う引用 CLI の警告と、引用一致数・入力 bytes / mtime の不変を確認し、外部取得や正式な読了記録の更新は行わない。
- **Check 489 のドシエ到達性対照**: `check_deployed_freshness.py --dossier-self-test` で、git の一覧取得失敗・空一覧・正常到達・到達失敗をネットワークなしで照合する。公開監視の未完了を成功扱いさせない。一時ROOTに合成bytesを置き、到達成功の応答を同じbytesにすることで、内容照合との統合でも既存9条件を維持する。

Check 489 は outOfScope の条番号移行について、24通りの配列順序と9種類の不正入力を検証する。除外の識別内容と条番号の対応を配列の位置に依存させない。

- Check 489 は `measure_clause_overlap.py --self-test` も実行する。重複句の族を単語列の境界でまとめ、別の語の途中から一致する句を削らない対照を含む。
Check 489 は `make_redline.py --self-test-duplicates` の24対照で、重複した条・節見出しを辞書の上書きで失い、差なしと報告する退行を止める。通常の redline と coverage の両方を、旧・新それぞれの入力で確認する。
同じ検査は `moved_clauses.py --self-test` の11対照も回し、変更条の比較が重複番号や空の条を「変化なし」にしないこと、正常な変更と折返しを引き続き区別できることを実 CLI で確認する。
Check 489 は `make_redline.py --input-hash-self-test` で、通常の差分と `--changed-only` の入力hashが原本のbytesに一致することを20対照で確かめる。LF・CRLF・CR・混在・末尾改行なしを旧・新それぞれに当て、改行だけの差を本文の変更としないことも見る。
Check 489 は `clause_ref_lint.py --reference-self-test` で、§とSection/Sectionsの列・範囲が警告候補になること、明示した版や数字の部分一致を候補と混同しないことを確かめる。文書そのもののadvisoryはblockingに変えない。

- Check 489 は `clause_ref_lint.py --self-test-version-owner` を実行し、比較相手の版で ACD の曖昧な参照を隠さないこと、直接に他版を指す参照と従来の ACD 版宣言を保持することを対照する。
- Check 489 は `measure_list_verbosity.py --self-test` で mailbox 同定の合成対照も実行する。公開アーカイブは取得しない。
Check489は `moved_clauses --command-self-test` の26条件で、動作の混在や余分な引数が固定の書込みを起こさないことを検査する。正常動作も合成の一時repoで実行し、実際の草案や門には触れない。
- Check 489 は `measure_quote_drift.py --input-self-test` の終了 0 と正の実行件数も確かめる。空の本文や凍結後の案内を引用0件の結果に変えず、条本文がある正常入力の正規化を保つ対照を実行する。実際の条文・提出物を書き換えない。

- Check 489 は `measure_descriptor_carryover.py --self-test` の20対照も実行する。carryover と section4c の
  両入口で不正な記述子を参照0件の成功とせず、正常時の異なる参照数・延べ参照数をそれぞれ保つことを確かめる。

- Check 489 は `_lib_sentence_occurrences.py --self-test` で重複する文の出現順と先行文の対照を実行する。

- Check 489 は `_selftest_entry_roots.py` の実CLI12条件を実行する。別rootにしか無い入口の未確認引用でmanifest更新を止め、対象内本文・cacheだけに在る正常引用と既存の対象外資料の扱いを対照する。正式な資料・manifestやHTTPには触れない。

- Check 489 は `_selftest_redline_matching.py` で、本文類似の同率を番号で裁定しないことを実 CLI と関数の合成対照で確かめる。既存凍結版との出力同一性は変更時に別途照合する。
- Check 489 は `_selftest_revision_draft.py` の23条件を実行する。一時 Git の過去/現在の草案、tag/branch、曖昧な過去、明示path、台帳のrevisionを実CLIで比べ、現在の草案名を過去の入力に混ぜる退行を止める。実際の読みや台帳の更新は行わない。

- Check 489 は `apply_sites_selftest_errors()` で、件数の同期が全対象の検証を終える前に文書を書き換えないことを、正常・不一致・欠損・範囲外の行で確かめる。

Check 489 は `checks_license_corpus.py --self-test-public-equivalent` の終了コード 0 と専用の成功表示を要求する。16 の宣言／列挙の対照と、現行資料を複写した一時ツリーでの旧判定／修正後の実 476 群 22 対照を実行し、公有等価の宣言数を読み捨てる退行を検出する。元の census・入口・材料・凍結資料には書き込まない。

- Check 489 は提出材料の版の読取りを12対照で検査する。過去の送信・投稿と、現在の主張の `present` などに含まれる部分語を区別する。

Check 489 は `_lib_draft_markers.py --self-test` の18対照も実行する。通知・本文再頒布の条と gap の目印が、冒頭の変更メモや END OF TERMS 後の付記へ誤って結び付かず、複数の候補から黙って最初を選ばないことを合成本文で確認する。

- Check 489 は `sync_stated_counts.py --self-test-inputs` の19対照で、候補・読了・不利な事実・errataの必須入力が欠けたときにAS-OFや他の件数を書き換えず、正常な0読了・0未読や分冊の合計は同期することを毎回確かめる。
Check 489 は `generate_gap_census.py --self-test` で12対照も回す。SPDX の索引と本文を同じ commit から取ること、取得元を確定できない場合に可変 URL へ戻らないことを、実ネットワークや実在の証拠キャッシュを使わずに確認する。
Check489はgap比較の手読本文hashの対照も実行する。同じIDの本文変更、集合の追加・欠落、file欠落、不正な固定値を拒否し、同一本文は通す。外部取得や実censusの書換えは行わない。

- Check 489 は `measure_citation_drift.py --self-test-classification` で、短い否定・条件の変更が一致度によって変更一覧から消えないことを実集計の8対照で確認する。
Check 489 は `measure_law_coverage.law_withdrawal_selftest_errors()` で、取り下げ済みの法源を対応済みに数えないこと、理由中に有効とする条は残すこと、別版の取り下げを同じ番号だけで当てないことを確認する。

- Check 489 は `measure_clause_clarity.py --self-test` の10例を外部取得なしで実行する。長文の同文重複の追加・削除、同数維持、長文同士の変更、短文、表示順を確かめ、集合化による差分の脱落を防ぐ。
- Check 489 は `measure_clause_clarity.py --self-test-source` の9対照を実行し、SPDX 応答の別 ID を要求したライセンス名の本文として保存・比較しないことを確かめる。ネットワーク取得はしない。
道具の自己検査には `measure_legal_uncertainty.py --self-test-submission` を含む。現在の提出版の台帳だけを壊した対照で Check 472q が拒否し、他版の破損と未解決の試作を対象の取り違えで拒否しないことを確認する。

- Check 489 は `_lib_clause_similarity.py --self-test` で、実際の凍結条本文の小変更と大変更・同一・閾値の対照を実行する。
Check 489 は `_lib_errata_closure.py --self-test` を実行し、終了コード 0 と専用の成功表示を要求する。印の否定・肯定・別文の否定・複数版の順序、実集計・STATUS・SELF-AUDIT・数値同期・Check 460(v)／468e／468i の旧判定対照を含む。旧版の checkout を実行する試験ではなく、修正版 consumer に旧来の `re.finditer` 判定を注入して比べる。一時資料への書き込みだけを行い、現行の正文・台帳・凍結状態を変更しない。
- Check 489 は条文比較の `--self-test-references` を呼び、範囲・節全体への参照が変更の依存先から脱落しないことを17例で確かめる。
- Check 489 は `_selftest_ledger_revision.py` で、台帳の正式な本文セルを根拠欄の履歴言及で置き換えないことを、一時 Git の実 CLI で対照する。hash の部分一致・壊れた引用符・複数の本文セルも拒否する。
- Check 489 は `_selftest_sheet_outputs.py` で、読み合わせ表の複数入力が同じ出力名へ潰れる場合の事前停止と、正常な再生成・参照0行への更新を一時ファイルの実入口で照合する。

- Check 489 は `_selftest_counsel_packet.py` の33条件で、質問の選択・必要な法側節・版と凍結hash・同一commit・既存出力の保護を実CLIで確認する。正式な回答や読了を生成しない。

- Check489 は `_selftest_reviewed_identity.py` の実CLI52条件を実行する。凍結全pinの健全性、版と本文範囲の一意なbyte一致、一致なし／複数一致、受領現物と公開原本の不変を確認する。

- Check 489 は `_selftest_dossier_delivery.py` の16条件で、実Git一覧と127.0.0.1のHTTP応答を使い、公開資料の照合が古い内容やHTMLの200応答を通さないことを検査する。実サイト・ネットワークの可用性はPRの合否に使わない。
- Check 489 は `add_law_snapshot.py --source-url-self-test` を呼び、取得元 URL の空欄・改行・絶対 HTTP(S) の基本形と、既存の条番号/逐語/草案選択の doctest の成功を確認する。正常な query・fragment の文字列を保持し、保存・取得・正式読みは行わない。

Check 489 は `add_round.py --selection-self-test` で、保存する通の件名と実際の選択条件がヘッダに残ることを確かめる。件名条件の先頭一致を、差出人等で絞った後の1件名の会話として表示する退行を止める。

- Check 489 は `moved_clauses.clause_boundary_errors()` の6対照も照らす。後書きの例示を本文へ混ぜず、条の上書きや追加を起こさないことを確認する。

Check 489 は添付生成器の30合成条件を実行する。正常出力のbytes一致、宣言・pinの不一致、既存出力・symlinkの保持、入力の途中変更と保存のない確認を対照する。
- Check 489 は `measure_patent_reach.py --self-test-sources` の18対照で、全数の本文が空・復号不能の場合に結論を出さず、hash と同じ bytes の本文を計測することを両モードで確かめる。
Check 489は `census_decision_statements.py --self-test-noreview` の一時mbox12対照を実行する。同件名の後年の提出を落とさないこと、継続中の会話の返信を先頭へ繰り上げないこと、日付不明では出力前に止まることを守る。全アーカイブの再集計や法的レビューの認定は行わない。
- Check 489 は `measure_quote_drift.py --self-test` も実行し、引用・条番号・提出監査・参照lintの既定対象を複数草案から黙って選ぶ退行を止める。実際の草案や凍結本文は変更せず、一時ディレクトリで候補なし・単独・複数・凍結案内の対照を作る。
- Check 489 は `_selftest_rule_length.py` の12対照を実行する。実 rules CLI の419/420/421/1600字、通常候補・非対象・引用・重複と、保存済み Randal 氏の429字の候補を一時mboxから照らす。正式なアーカイブの取得や読了は行わない。
- Check 489 の `_selftest_topic_wrapping.py` は実際の `census_decision_statements.py threads` を一時 Git 内で呼び、話題/決定の複語の折返し・空段落・引用・通の境界を JSON と順位表の 36 対照で確かめる。実資料は保存済み公開 3 通のみで、正式な候補・読了・AS-OF は書き換えない。
- Check 489 は `check_archive_groups.py` の8対照で、件名群の通数を外部の返信率と表示しないことも照らす。実アーカイブの取得は追加しない。
- Check 489 は `census_board_self_identification.py --self-test-inputs` で、空・不正なアーカイブ入力を正常な該当0件として返さず、実際に通を読んだ0件は受理することを毎回確かめる。実アーカイブの役職数は合否の条件にしない。
Check 489 は `_selftest_mbox_envelopes.py` の64対照で、同じ合成mboxを規則・会話・読取・撤回・役の集計・受領文選択へ渡す。8種類の封筒表記で通数と差出人、切り出す原文bytes、一時入力と正式記録の不変を確認する。実アーカイブの読了や役の件数は認定しない。
同じ完了条件を持つ `add_round.round_write_selftest_errors()` では、受領文保存後の同期について実git・実子プロセスの成功/exit7とdry-runを比べる。法源4対照と受領文3対照で、同期できなかった一式を完了として渡さない。
Check 489は凍結後のmutation分類の合成対照も実行する。次版の資料・既知の修復対象・無関係のLICENSE・別版・別Check・別anchorを分け、無関係の破損が正常な退役候補と混在しても停止することを確かめる。実際の版確定はこの自己対照では行わない。
Check 489は凍結時の裏面テンプレートの対照も実行する。合成版で確定物・次版・pointerの役割、参照版、日付、XMLの--versionが合い、存在しない旧一覧の裏面を作らないことを確認する。
Check489は引用正規化の実入力対照も実行する。MIME本文の符号化した否定語を消した引用は拒否し、正しい復号結果は確認する。MIME宣言の無いliteralと等号末尾の行は勝手に復号・結合しない。

Check 489 は `record_read.py --self-test-dates` の13対照を実行する。実 CLI と実 census を一時資料で通し、不正な読了日を拒否したときの記録・候補・cache・行数表のbyte不変と、正常な日付の更新を照合する。

- Check 489 は `_selftest_record_read_entry.py` の実 CLI 対照で、読了メモの空欄・改行・表区切りを保存前に停止すること、正当な Markdown と log-only を保持することを確かめる。入力・出力は一時資料だけで、正式な読了を追加しない。

- Check 489 は引用の取得年月の文脈12対照を実consumerへ通す。親節の出典が小見出しで落ちず、兄弟節や逐語の中の無関係な年月を候補へ入れないことを、一時資料とHTTP代替応答で確かめる。

- Check 489 は `measure_list_verbosity.py --self-test-voices` の9対照も実行し、本人の prose だけから引用を除いて delivered / inbox の指標を保持する。

- Check 489 は `find_quote_retractions.py --self-test-voices` の10対照も回し、引用中の原発言・撤回・譲歩を外側の差出人へ帰属させないことを照らす。

- Check 489 は書込道具7本の引数64対照も実行する。HTTP・remote・子プロセスの外部効果を代替し、正式資料へ触れず、未知の確認指定で一時資料を更新しないことと正常動作を確かめる。

Check 489 は `prepare_gate_reading.py --argument-self-test` の28対照を呼ぶ。資料生成と条番号更新の実 CLI を合成資料で実行し、未知の安全確認オプションを無視して書き込む退行を防ぐ。正常な3ファイル出力と1対1の条番号更新も確認する。

Check 489 は `_lib_archive_format.py --self-test` の36対照を実行する。HTTP応答だけを差し替えて引用取得/再照合・監視・投稿量比較の実CLI処理を通し、非mboxで正常なcacheとbaselineを置換しないこと、失敗後の再取得、通常/CRLF/各ヘッダ形式の保存を照らす。

- 489 は `verify_submission_message.py --self-test` も実行する。合成 EML により、正確な添付 bytes と filename/attachment の宣言、別版・重複・本文との区別、MIME 不備の拒否、入力ファイルの不変を照合する。私信は CI に渡さない。

- 489 は `read_archive_message_selftest.py` の実 CLI 対照も走らせる。原文 bytes と所在 metadata、ヘッダと本文の境界、
  曖昧な ID の停止、元 file の不変を合成の公開月次写しで確認し、実際の読了や全数取得とは数えない。

- Check 489 は `_selftest_round_boundary.py` の実 CLI 15 条件を実行し、複数月の通の区切りと原本 byte 列、拒否時の出力・index 不変を確認する。同期は一時 repo の成功 stub で、正式な受領文は作らない。

- Check 489 は `_selftest_case_local_sources.py` の38条件で、判例出典に挙げたローカル写しの実在と範囲、遠隔出典・未読の代替、Check 471 の射程、現在の公開資料の互換性を照合する。

- **module-global 結合なし**: 依存は全て `ctx` 経由。`re`/`json` のみ module import。`exec` 不使用。
- **自己整合（Check 45/70/105）**: docstring inventory（`  345.` / `346.` / `347.` / `437.` / `486.` / `487.` / `488.` / `489.`）と section は 1 対 1、monolith と合わせて bijection。
- **Check 489 の役の自己申告 census**: 架空の通の `--count-self-test` で、同じ通の行の反復を通数へ加算しないこと、全文で役名の行を区別すること、初回・最終月を保つことを確認する。実 corpus や在任の判断は CI に持ち込まない。
- **Check 108**: 本 mirror doc が tracked-file bijection を満たす。
- **Check 489 の帰属照合**: `verify_dossier_attribution.py --self-test-attribution` の41対照で、人名と年の組・名前の境界・差出人の表示名・役職などの注記・正常な帰属を実際の照合入口へ当てる。外部のアーカイブを読んだり書き換えたりせず、合成の通と一時文書だけを使う。
- **Check 489 の草案引用**: `_lib_dossier.py --self-test-draft-quotes` の93対照を回す。468w/468a の読取り関数に凍結原文・作業中の草案それぞれの合成入力を渡し、全引用断片・順序・単語境界・原文の欠落・本文の外を根拠にしないことを確認する。468x は実CI入口で After の短い否定語・逆順・空引用を検出し、後続 Before・再改の印・削除側の正常な例を保つ13対照を含む。
- **Check 489 の草案引用**: `_lib_dossier.py --self-test-draft-quotes` の119対照を回す。履歴側も一時 git の日付・commit 指定を実 consumer へ渡す26対照で短い条件と空の断片を確認する。468w/468a の読取り関数に凍結原文・作業中の草案それぞれの合成入力を渡し、全引用断片・順序・単語境界・原文の欠落・本文の外を根拠にしないことを確認する。468x は実CI入口で After の短い否定語・逆順・空引用を検出し、後続 Before・再改の印・削除側の正常な例を保つ13対照を含む。

- **Check 489 の表の形**: `_lib_license_tables.py --self-test` の14対照で、実際のCheck 494/496を一時的な資料へ当てる。見出しと区切り行の列数の不一致、空・不正な区切りセル、正常な省略形とエスケープ、既存の列数超過を確認する。

Check 489 は `measure_legal_uncertainty.py --self-test-trials` で、試作の分類欄の確定形と、根拠にある他の試作の言及・否定を区別する12条件を照合する。
- **Check 489 / rights writer**: `update_binary_aio_rights.py --self-test` を毎回実行する。TCOP / WCOP が両方揃うこと、重複・容量不足時の未書込、非対象 frame / 音声、実 CLI の旧移行・欠落補完・冪等性を一時コピーで検証する。公開 binary は書込先にしない。
- **Check 489 / 提出材料の版**: `checks_license_entry.py --self-test` が、部分語を履歴と誤認しない既済12対照、明示された予定表現の17対照、SHA固定の旧 consumer と現 consumer の各8対照を実行する。両 `run(ctx)` の472l/m/n/o/pを実資料で検査し、提出資料の読取値だけを差し替える。公開資料は書き換えない。

Check 489 は `record_read --self-test-population` の5対照で、写しの増分を読了したから候補が増えたと誤記録しないことも確認する。一時資料の実 consumer を使い、正式な読了記録は操作しない。

## Change impact

- Check 489 は条番号移行の同一ファイル重複指定を9条件で照合する。別名でも一度だけ変換し、別ファイルの処理・dry-run・manyの保留は維持する。
- 新規 split module ゆえ Check 108 が本 doc を BLOCKING で要求。
- monolith 行数: 6,965 → 6,840（−125・Phase 30）。

## Audience-specific notes

Check 489 は `add_round.py --output-self-test` で、受領文または mirror の既存ファイル・切れた symlink・出力先ディレクトリ・欠けた親を、最初の書込み前に検出することも確認する。
Check 489 は mutation runner の中断対照も実行する。`mutation_interrupt_selftest.py` は一時 repository の一時ソースだけを変更し、SIGTERM / SIGINT の後に子検査が停止してから復元されることを確認する。

Check 489 は在庫への追加行の doctest も回す。4列の1行、日付キーとの一致、pipe のエスケープを照合し、書込み前の下見と本書込みが同じ入力規則を使うことを守る。

### For AI agents（次担当）
- 役割タグ: `check-split`, `ci`, `verify-chain`, `phase30`
- 残ターゲット（freevars4-clean）: 341-343(3) / 349(1) / 357-359(3)。以降は ctx-enrich（style/html glob）か helper 同梱が必要（handoff §0 参照）。

### For human engineers（新卒レベル）
- 巨大 1 ファイルを役割別に切り出す 27 個目。今回は「CI が全検証層を正しく呼ぶか確かめる 3 の検査」をまとめて移した。

### For third parties / auditors
- 各 PR で `npm run verify` exit 0・自己整合 Check 45/70/105 が monolith + 27 split module 横断で緑（Phase 30 で 6,965→6,840）。抽出前後の全 check 出力 diff で byte-equivalence を実証。

## 2026-11-30: 法源を取得した日時

Check 489 から `add_law_snapshot.py --retrieval-self-test` を実行する。取得日時は明示的な入力を UTC に直し、保存時刻で置き換えない。時差で UTC の日付が変わる対照と、時差の無い入力・実在しない日付を止める対照を含む。

**Check 489 の census ヘッダ対照（2026-12-01）**: `census_decision_statements.field` の8 doctestを実行し、From / Date / Subject / Message-ID の合法な表記違いで規則・会話の入力を落とす退行を検出する。外部アーカイブは使わない。

- Check 489 は `measure_clause_overlap.py --min-self-test` で、最小一致語数が正であることを照合し、空の語列から重複を作る退行を防ぐ。

- Check 489 は `measure_clause_overlap.py --input-self-test` で、計測対象の本文が空/未抽出のときに正常0件を出さない対照を実行する。

- Check 489 は `make_redline.py --map-self-test` も実行し、1.0 → 1.1 の Markdown 対応表の部分不正・重複を正常な条の対応へ変えない対照を保つ。

- Check 489 は `make_redline.py --identity-self-test` で、本文の版と先行する注記を区別し、欠落・重複・不完全な識別子を拒否する対照を実行する。

- Check 489 は `make_redline.py --change-items-self-test` で、変更一覧の番号付き項目と箇条の境界、後続する注記の除外を対照する。

## 2026-11-30: SPDX の版の同一性

Check 489 から `generate_spdx_license_xml.py --identity-self-test` を実行する。出典のファイル名、Version、任意の Short identifier、指定した版の不一致を止め、本文中の過去の版への参照は許容する。

## 2026-11-30: 受領文の差出人照合

Check 489 は `add_round.py --sender-self-test` も実行する。Q / B / 異なるcharsetの表示名、平文名、
アドレス、別人、選択条件なしの対照で、符号化された差出人の取り落としを防ぐ。実際の保存は行わない。

- Check 489 は `add_round.py --month-self-test` で、同じ月の入力の反復を一意な受領通数に見せず、保存前に拒否する境界を照合する。

- Check 489 は `add_round.py --selector-self-test` で、空/空白の選択条件の拒否と、非空の値を変更しないことを対照する。

Check 489 は probe_scope の doctest も回し、実在する全 Check module の指定を受け、存在しない指定とパスを拒む対照を保持する。

Check 489 は mutation 退避ツールの `--self-test` も実行し、コメントを実行される mutation と誤認したり、合法な文字列・要素の境界で保全を壊す退行を止める。

- **2026-12-22**: Check 489 に `_lib_census_mail` の doctest（25 件・20 件未満か失敗で赤）を足した。census から移した doctest が 489 から外れないため。

- 2026-12-23（機械層）: 489 の OK の行の末に「重い順 (並列のときの秒): …」を出す（`run_rows` の 5 つ目の返り値）。CI の log で、次に削る行を選ぶため。括弧の中の「N 並列・M 秒」は動かさない（`_lib_defer489` が読む）。
- 2026-12-25（機械層・議題 172）: **Check 346** が、gate の job の条件として、外の AI の個別の PR（`codex/`・`acd17/`）を飛ばす 1 つの式だけを字のまま通す。対照 3 例（決めた式は通る・頭を 1 つ足すと赤・push の肢を落とすと赤）。
