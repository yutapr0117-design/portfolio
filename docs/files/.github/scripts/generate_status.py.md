---
file: .github/scripts/generate_status.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-31
canonical-ref: STATUS.md (output) / Check 121 (freshness enforcement)
---

# .github/scripts/generate_status.py

## What

オーナー向け `STATUS.md`（root の機械生成 BLUF）を authoritative ソースから決定論的に生成する Python スクリプト。`npm run status` から呼ばれる。`build_status()` が本文を組み立て、`main()` が `STATUS.md` へ書き出す。

## Why

AI-only 自走リポジトリで、オーナーがコードを読まずに現況を一目把握する手段（STATUS.md）を drift なく維持するため。**オーナーの runtime 役割は「制御（goal/priority 提示）と監査（CI オールグリーン確認）」だが、STATUS.md には当初 URL が 1 つも無く、スマホでその監査を実行する手段が無かった**（2026-08-10 に監査導線を追加）。hand-maintain な dashboard は stale 化し誤情報になる。生成を 1 つのスクリプトに集約し、`build_status()` を Check 121 が import して regenerate-compare することで鮮度を機械強制する。

## How (usage)

```
npm run status   →  python3 .github/scripts/generate_status.py  →  main() → STATUS.md 書き出し
build_status()   →  AI2AI.md から Pipeline-Version / 最新 Session Record # を正規表現で抽出し
                    エンティティ/運用モデル/ポインタを含む BLUF テキストを返す (決定論的・volatile 値なし)\n                    ライセンスの作業場は LICENSES 直下だけでなく docs/architecture/acd-*-trials/ の\n                    ACD-*-DRAFT.txt も候補にし、版番号順で最新の未凍結 draft を表示する。
                 →  監査導線も **導出** する: CLAUDE.md の canonical URL から owner/repo を割り出し、
                    `.github/workflows/*.yml` を 2 群に分けて live badge + 実行履歴リンクにする。
                      (a) `pull_request:` で起動 = merge を守るゲート
                      (b) `schedule:` で起動 = 定期実行。**PR を止めないので赤くても誰にも届かない**
                          ため別枠 + 但し書きを付ける (安全網の自己検証 = mutation-probe / 週次 AIO
                          監視 = aio-monitoring がここに属する)
                      定期実行の直後に **AIO 監視の実測** を 1 行出す (2026-11-02): ログ
                      `docs/evidence/aio-monitoring-log.json` から「1 問でも測れた run の数・最後の日時・
                      直近の連続未測定 run 数」を導出する。workflow は engine が全部エラーでも success なので、
                      バッジの緑だけでは「29 run すべて 0 件」が見えなかった。週次 bot が同じ commit で再生成する (Check 487)。
                    全ワークフロー履歴 / 未マージ PR / 公開サイトへのリンクも出す。
                    **トリガ判定は全文からコメント行を除いた上で `on:` ブロックだけを走査する**
                    (2026-08-10 修正: 以前は先頭 800 文字しか見ておらず、33 行の WHY コメントヘッダを
                    持つ mutation-probe.yml は `on:` が窓の外に落ちて **導出から silent に消えていた**。
                    「ハードコードしないので追従する」と謳う導出そのものが実態を覆っていなかった)
Check 121        →  generate_status を import し build_status() == committed STATUS.md を検証
Check 415        →  **生成器と独立に** workflow を直接 parse し、PR ゲート ∪ 定期実行の全 workflow が
                    STATUS.md にバッジを持つことを検証 (121 は「STATUS.md が生成器の出力と一致するか」
                    しか見ないため、生成器の導出バグ自体はこの層でしか捕まらない)
```

## Change impact

- 出力フォーマット変更 → `npm run status` で STATUS.md 再生成し同コミットで同期（Check 121）
- 埋め込みソース追加時は volatile（per-commit で変わる）値を避ける（低 churn 維持）

### ライセンス・トラック節を足した理由（2026-09-09）

**オーナーが「OSI 全振り」を依頼している当のトラックが、オーナーの唯一の BLUF ページに
一行も無かった。** 制御と監査の面に優先度 1 の対象が映っていないのは、
「**宣言はあるが見ている層が無い**」class の裏返しである。

**すべて導出する** —— 凍結の有無と pin 数は `LICENSES/FROZEN.md`、投稿先は同 file の
`VENUE-DATA`（Check 458 の単一ソース）、不利な事実と errata の件数は各 file の表の行数
（Check 460 と同じ導出）。**外部の日付（審査会合・意見締切）は STATUS に書かない** ——
導出できない値を生成物へ入れると、機械生成の中に手で古くなる値が混ざる。
外部の日付の権威は `LICENSES/PEER-REVIEW-WATCH.md` である。

段6bの投稿記録は `SUBMISSION-TARGET` が指定する版で選ぶ。適用版の投稿や別の草案の投稿を
提出対象の記録として表示しない。凍結版ではその版の `POSTED-VERSION` の最新日付を表示し、
草案では同じ版の冒頭（分冊の変更一覧を含む）の節だけを読む。対象の印が無ければ未判定とする。
記録があることとゲートを通ることは別で、公開アーカイブ到達・30日・6cの判定は各ゲートに委ねる。

## Constraints

次版の草案で閉じた errata の数は、既存の行形式と閉鎖印を `_lib_errata_closure.closure_matches` で照合して導く。定型の否定が直接付いた印を閉鎖件数へ加えない。STATUS の生成試験は一時ツリーだけを入力にして、閉鎖 3 件という旧判定が肯定 1 件・未閉鎖 2 件へ戻ることを照合する。任意の文章の時制や再開状態までは判断しない。

- root `LICENSE` の適用版は `_lib_applied_license.applied_acd_match()` から読む。一意な `SPDX-License-Identifier: LicenseRef-ACD-N.M` 行だけを受け入れ、本文・path・凍結 pin との照合には `ACD-N.M` を使う。凍結した歴史本文の識別表記は読み替えない。

- **Python 3.10+ guard** 必須（Check 104。npm から呼ばれる .github/scripts/*.py の規律）
- **決定論的**であること（timestamp 等の volatile 値を出力に含めない＝Check 121 が安定）
- **Check 10**: py 構文妥当 / **Check 108**: docs/files mirror bijection（本ファイルがその mirror）

## Audience-specific notes

### For AI agents
- 役割タグ: `generator`, `owner-dashboard`, `deterministic`
- build_status() は副作用なし（純生成）。main() のみ書き込み。Check から安全に import 可

### For human engineers (新卒レベル)
- 「現況サマリを作る小さな生成器」。出力は STATUS.md、起動は `npm run status`

### For third parties
- machine-generated dashboard を regenerate-compare で drift-free に保つ generator 実装例
