---
file: .github/scripts/checks_license_corpus.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2027-01-02
canonical-ref: .github/scripts/check_repository_consistency.py (monolith / CHECK_SOURCE_FILES) / LICENSES/ACD-1.0.gap-census.md (数の権威) / docs/architecture/check-repository-consistency-map.md (476)
---

# .github/scripts/checks_license_corpus.py

## What

承認済みライセンスの母集団についての申告（本数・census の表・誤命中の判定）を実測に照らす Check 476（476b〜476f を含む）だけを持つ split module。2026-11-24 に `checks_license_dossier.py` から本文を無改変で移した。

## Why

「OSI 承認済みライセンスは N 本」は、審査者が自分で数え直せる数である。2026-09-19 に、偶然同じ値だった別の件数の一括更新が、この本数まで押し上げた。元の module は 843 行で advisory（800）を越えていた。

## How (usage)

Check 476 は第三者の斜体引用を段落内の折り返しも含めて除外する。空行・表の別行を越えて引用を作らず、引用前後の自己申告は検査し、元の行番号で報告する。`quotation_count_errors()` は実 Check を本文と mirror の一時ファイルへ適用する 24 対照である。

`python3 .github/scripts/checks_license_corpus.py --self-test-public-equivalent` は、宣言数と ID 一覧の 16 対照と、11 条件を旧判定／修正後それぞれの実 `run(ctx)` に渡す 22 対照を実行する。Check 489 が終了コードと成功表示を確認する。一時ツリーには現行の census・立証表・入口・材料分冊の写しを置き、そこだけを書き換える。元の資料・正式な集計結果は変更しない。

`check_repository_consistency.py` が import し、`checks_license_dossier.run(_ctx)` の直後に `run(_ctx)` を呼ぶ。

476b は §1.133 の「組・本数・欠くもの・原文の根拠」の分割表を一つに特定してから、
P0〜P3 の各分類を一度ずつ読む。同じ分類の行を辞書で上書きせず、未知の分類、欠損列、
読めない本数を照合失敗にする。別の節やコードフェンス内の例で、立証表の欠落や誤った数を埋めない。
26 の合成対照を既存の Check 476b 内で毎回実行する。

476c は全数表の「表から数えたもの」にある許諾別件数、特許に言及する本数とその内訳、S1〜S3 の件数を 476f の行から再計算する。
明示系の合計には不行使を含め、許諾別には分ける。合計を保った振り替えや集計行の重複も止める。個々の法的分類の妥当性は読み手が判断する。

Check 476f は生成器の「全数表」だけを読み、見出し・連続した11列・一意な識別子・12桁のdigest・非負整数の語数・許諾分類と範囲を検証する。失敗した表は部分的にも集計せず、476b/c/e は同じ検証済み行を共有する。見出しの前からコードフェンスを追い、コード例や別節の表を母集団へ混ぜない。35個の合成対照を毎回実行し、重複・欠損・不正値と、異なる識別子が同じdigestを持つ正常な形を区別する。

Check 476e は `_lib_census_constants.read_mishits` で生成器のモジュール直下の定数を読む。
`set(["MIT"])` を空とせず、その要素を census の表・判定文へ照らす。関数内の同名変数でモジュールの値を置き換えない。
同 helper の正負対照も実行し、再代入・未対応式・曖昧な定義は読取り不能として BLOCKING にする（2026-12-01）。

## Constraints

- 476c の `public_equivalent_count` は「公有等価の N 本（`ID`、…）」の宣言数を読み捨てず、列挙数・一意な ID 数・全数表への所属を照合する。複数の宣言がある場合は同じ集合を要求し、その集合の大きさを REVIEWERS と材料の条件ゼロ件数へ渡す。
- 対応する ID 一覧は、バッククォート付きの識別子と読点／カンマ／空白で構成された生成器の形式。未解釈の文字を黙って飛ばして件数が合う扱いにしない。
- どのライセンスが公有等価・条件ゼロに該当するかという法的分類は、この件数検査で認定しない。比較資料の分類を変えるときは別に根拠を読み直す。

- 新しい版の SPDX を測ったら `_SPDX476` に版と値を足す。足さずに新しい数を書くと RED になるのは意図どおり。
- `READ_MISHITS` の照合は静的な定義の読取りに限る。任意のコード実行で集合を推測せず、未対応式を空集合として扱わない。
- Check の番号・docstring の項・`# ── N.` の見出しは 1 対 1（Check 45）。
- 全数表の検査は構造と記録値の形式を確かめる。公開元の集合との一致、digestと本文の一致、法的な分類の妥当性は、この検査だけでは証明しない。列や分類を生成器で変えるときは読み取り規約と対照も更新する。

- 分割表の検査は分類の一意性・形と本数の一致まで。権利範囲の分類や比較の法的結論が正しいことを認定しない。

## Change impact

旧判定対照は新 consumer の集計 helper に従来の『最初の括弧内のコード数だけ数える』処理を注入する。旧 checkout の実行とは区別する。自己検査は宣言 3→99、宣言数の過少、ID の欠落・追加・重複・全数表外、順序変更、後の相矛盾する宣言、入口側の誤数を照合し、476c 以外の 476／476b／476d／476e が止めるかも観測する。

gap-census を作り直すと 476c〜476e が入口・材料の数と照らす。数が変わるなら、述べる文も同じ commit で直す。

## Audience-specific notes

- **新卒**: 数はここで測らない。`generate_gap_census.py` が測り、ここは申告と合うかだけを見る。
- **監査人**: 対象は `LICENSES/*.md` と mirror の本数の申告、入口と材料の全数の文。
- **エンジニア**: `ctx.ROOT` と `ctx.check` だけを使う。

## Touch points

読むだけ: `LICENSES/ACD-1.0.gap-census.md`・`LICENSES/REVIEWERS*.md`・`LICENSES/SUBMISSION-MATERIALS.md`・`.github/scripts/generate_gap_census.py`。

## Related

- `.github/scripts/checks_license_dossier.py`（切り出し元）
- `.github/scripts/checks_license_stated_counts.py`（自己申告の文の 2 つ目の数）

## 実測した版と本数の対応

Check 476 は、一つの実測済み SPDX 版だけを名指した行について、その版に登録した本数と照合する。他の版では正しい値でも、その行の根拠には流用しない。例えば 3.28.0 の行で 3.29.0 の 154 本を名乗ると停止する。引用の除外、母集団の全件と非 deprecated の両方を認める扱いは維持する。

同じ行が複数の版を比較する場合や版を名指さない場合は、従来の登録済み実測値全体との照合を続ける。歴史的な比較の各数値へ版を推測して割り当てる機能ではない。CI から13対照を実行し、誤った版への値の転用を拒否するとともに、過去の測定・複数版の比較・通常の申告を保持する。
