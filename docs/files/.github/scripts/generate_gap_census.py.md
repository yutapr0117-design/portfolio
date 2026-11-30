---
file: .github/scripts/generate_gap_census.py
audience: ai, human (新卒), 監査人, OSI license-review participants, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.gap-census.md (この script の生成物) / .github/scripts/measure_gap_claim.py (同じ母集団で送る本文の主張を測る script)
---

# .github/scripts/generate_gap_census.py

## What

`LICENSES/ACD-1.0.gap-census.md`（ACD-1.0 の 3 つの gap を、OSI 承認済みで非 deprecated の全ライセンスに当てた全数表）を**生成する script**。
4 つの動作を持つ:

- `--fetch` —— SPDX `license-list-data` から本文を取得し、sha256 と取得時刻をキャッシュ（`GAP_CENSUS_CACHE`・既定 `/tmp/gap-census-cache`）に記録する
- 引数なし —— 完全性と sha256 を照合したキャッシュから census を書き出す
- `--check` —— 同じ入力照合を通したうえで、書き換えずに生成結果と現在の census を比べる
- `--fetch` —— SPDX `license-list-data` の main を開始時に commit SHA へ解決し、索引と全本文をその commit から取得する。上流 commit、索引・本文の sha256、取得時刻をキャッシュ（`GAP_CENSUS_CACHE`・既定 `/tmp/gap-census-cache`）に記録する
- 引数なし —— キャッシュから census を書き出す
- `--check` —— 書き換えずに、生成結果が現在の census と一致するかだけを見る
- `--self-test` —— 固定応答と一時キャッシュで取得処理の12対照を確認する

## Why

census は「承認済み N 本の全数に当てた」と主張する文書で、**誰でも同じ数を出し直せなければ主張は検証できない**（`measure_gap_claim.py` が「the command is in the repository」を真にするために在るのと同じ理由）。
2026-09-25 の初版は一時ディレクトリの生成スクリプトで作られ、リポジトリに残っていなかった。

## How

- `load_sources()` が対象数・取得数・hash の数と失敗一覧を照らし、全件の本文を記録済み sha256 に当てる。欠落・空の本文・UTF-8 として読めない本文・hash の不一致は生成と `--check` の両方を非ゼロで止め、既存の生成物を書き換えない。照合した同じ bytes から得た文字列を集計と引用に使うので、照合後に file を読み直して別の本文を混ぜない。
- 2026-11-30 の反例: 語の件数が変わらないように cache の本文を変えると、以前の `--check` は成功し、生成物には変更前の hash が残った。141 本の synthetic fixture の CLI で再現し、正常な完全取得物・新しい本文と対応する新しい hash は通し、本文と取得記録が食い違う場合は出力前に止める対照で確かめた。この fixture は法的判定の証拠ではない。
- 可変の main URL をファイルごとに読むと、取得途中の上流更新で索引の版と本文の版が混ざり、各本文の hash が合っていても一つの出典時点を再現できない。commit SHA を先に確定し、以後の全 URL を固定する。解決や索引の検証に失敗した場合は既存キャッシュへ書く前に停止し、可変 URL へ戻らない。
- 新しい取得記録には `source_commit` と `source_index_sha256` を持ち、生成文の取得行にも commit を示す。旧キャッシュから commit を推測して補うことはしない。取得中の各本文の失敗は従来どおり失敗一覧へ記録し、非ゼロで返す。キャッシュ全体の同時更新や強制中断に対する一括の原子性までは、この変更は保証しない。
- **本文中の件数はすべて表を数えて出す**。手で書いた数は無い（Check 460 / 476 の教訓: 手で書いた数は他の更新に巻き込まれて drift する）
- 生成と `--check` は、取得失敗がなく、取得対象・取得済み・SHA 記録の本数が一致することを先に確認する。各本文の bytes を記録済み SHA-256 と照合し、その一度読んだ本文を語の計数と引用に共用する。別の本文に古い SHA を添えて「同じ取得物」とは報告しない。
- **手で判定したもの**（特許許諾の分類 `明示` / `M-免責` / `M-方針` … と範囲 `S1` / `S2` / `S3`）は script 内の定数に**データとして**置いてある。判定の根拠は census 本文の「判定基準」節
- **`READ_PATENT`** は 2026-09-25 に本文を読んで分類した `patent` を含む本の全集合（3.29.0・82 本）。新しい版でここに無い本が `patent` を含んでいたら**生成を止める** —— 読まずに既定値 `明示` / `S1` に落ちるのを防ぐため
- **`READ_MISHITS`**（2026-11-11）は、語（`tdm` / `ml` / `train` / `model` / `param` / `art4`）の命中のうち本文を読んで「概念は無い」と判定した本の全集合。「誤命中」節の判定の文と (a) / (c) の結論文は、この集合を読んだ結果を**固定の文で**書くので、命中の集合が違えば**生成を止める**（読まずに同じ結論を書き続けないため）。Check 476e が census の判定の行・表の列と照合する
- 移植の証明: 一時ディレクトリの版と同じキャッシュから生成した出力が、既存の census と**バイト単位で一致**することを `--check` で確認した。安全装置は、既読集合から 1 本外すと止まる（exit 1）ことを確認した

`--check` は取得時刻だけで変わる 3 行（`last-updated` / 題 / 取得）を比較しない。含めると取り直すたびに分類が同じでも DRIFT になり、`gap-measurements.md` §1.133 の再現手順が毎回失敗した（2026-11-04・bb）。表の変更は今も DRIFT になることを実測済み。母集団は SPDX の `isOsiApproved` で、OSI の `/licenses` の頁にだけ在る 8 本は含まない（census 本文に明記・結果は §1.133）。

## Constraints

- **CI では走らせない** —— 外部取得は壊れやすい（`CLAUDE.md` §7）。`spdx.org` は一部の環境から 403 になるため、GitHub 上の同一データ（`raw.githubusercontent.com/spdx/license-list-data`）を使う
- 取得に失敗した本は 0 件として数えず `failed` に記録し、exit 1 を返す。生成・`--check` の前にも取得件数と全数、本文の存在・非空、取得時の sha256 を照合する。不完全・不一致なら census を書き換えず exit 2 で止まる
- **CI では外部取得を走らせない** —— 外部取得は壊れやすい（`CLAUDE.md` §7）。`spdx.org` は一部の環境から 403 になるため、GitHub 上の同一データ（`raw.githubusercontent.com/spdx/license-list-data`）を使う。Check 489 の `--self-test` は固定応答と一時キャッシュだけで12対照を検証する（正常取得、上流更新、commit・索引の不備、本文の取得失敗・空・不正UTF-8）。
- 取得に失敗した本は 0 件として数えず `failed` に記録し、exit 1 を返す
- 不完全な取得記録、欠落した本文、SHA の不一致では生成も `--check` も exit 1 で止め、既存の census を書き換えない。語の数が同じでも本文の同一性は別に必要。
- 取得に失敗した本は 0 件として数えず `failed` に記録し、exit 1 を返す。その不完全な取得記録から後で生成することも止める。hash の一致は保存した本文と取得記録の対応であり、配布元の真正性や手で決めた分類の正しさまで証明するものではない。

## Change impact

SPDX の新しい版を当てるときは `--fetch` → 生成 → 差分を読む。本が増えて止まったら、その本文を読んで分類定数と `READ_PATENT` に足す。語の命中が変わって止まったら、増えた本の本文を読み、概念が在れば結論文を、無ければ `READ_MISHITS` と「誤命中」節の判定の文を直す。
census 本文を手で直すと、次の生成で上書きされる（または `--check` が DRIFT を返す）。

## Audience-specific notes

- **審査者**: 分類は機械判定ではなく人が読んだもの。別の読み手なら `CECILL-2.1` の不行使約束を `明示` に入れないかもしれない —— census の「不利な材料」節がその限界を述べている
