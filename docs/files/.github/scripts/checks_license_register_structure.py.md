---
file: .github/scripts/checks_license_register_structure.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/checks_license_self_reporting.py (自己申告した「数」を守る側) / docs/architecture/check-repository-consistency-map.md
---

# .github/scripts/checks_license_register_structure.py

## What

ライセンス register の**構造**が機械可読で在り続けることを守る Check 群。
ライセンス register の**構造**が機械可読で在り続けることを守る 4 Check。

- **469** 自己申告の「列挙」が、消化した項目で古くならないこと
- **474** 不利な事実の register が、潰すための backlog として機械可読であること（state token）
- **475** 反証表の全行が日付つきの状態を宣言していること
- **491** 日英索引の ID・重大度が一致し、反論一覧の追随番号が実在する項目を一意に指すこと

475 は `_lib_refutation_state.inspect_refutation_table` で、コード外にある同見出しの
反証表をすべて検査する。表は従来どおり空行までとし、後続の反証表も走査する。
状態に隣接する日付は数字・ハイフンの続きを含めて暦として検証するため、
`2026-11-300` の有効な接頭辞だけで合格させない。同じ Check で合成 38 対照も実行する。
複数の状態履歴と日本語の注記を許し、状態の意味・鮮度・未来日かどうかは判断しない。

## Why

**`checks_license_self_reporting.py` から 2026-09-27 に切り出した。引き金は advisory 予算
（800 行・実測 944）だが、割る線は行数ではなく主題で選んだ。**

**あちらは「自己申告した *数* が実測と合うか」、ここは「自己申告した *構造* が使える形で
在り続けるか」。** **読み手も直し方も違う** —— 数はふつう**申告側**を直し、
構造は **register 側**を直す。

**なぜ「数」と「構造」を分けるのが正しいか**: 列挙（469）は**項目を消化するたびに古くなり、
しかも減る側へ drift する**ので「増えたか」を見る習慣では永久に検出できない。
これは件数の drift とは検出の形が違う。

## How

Check 491 は `_lib_bottleneck_indexes` で、列見出しから日英の索引を区別する。未知の重大度や欠損行を黙って除外せず、IDの装飾・escaped pipe・fenced example による誤読を防ぐ。26条件の対照を同じCheckで検証する。

`CHECK_SOURCE_FILES` に登録し、`check_repository_consistency.py` が `run(_ctx)` で呼ぶ。
**`_L460` という名前は切り出し元から引き継いでいる** ——
**移した本文を書き換えないため**（書き換えると差分が「移動」ではなく「改変」になり、
何が動いて何が変わったのか読めなくなる）。

Check 491 の `objection_map_progress` は、反論一覧の `last caught up at #N` をすべて読み、同じ実在する register の項目を指すかを照合する。欠落・読めない番号・未存在の番号・相矛盾する宣言は BLOCKING。同一の宣言の反復は許す。古い実在 ID の記録は有効な記録として残し、最新番号に届いていないことだけを従来の ADVISORY で知らせる。番号や資料を自動更新しない。

`python3 .github/scripts/checks_license_register_structure.py --self-test-objection-progress` は、22 個の純粋な対照、実 `run(ctx)` の 6 条件 × 旧 predicate / 修正版の 12 対照、自己申告と入口の実 module の 4 対照を実行する。旧判定対照は修正版 consumer に従来の件数抽出 predicate を注入するもの。新旧 checkout 全体の比較ではない。原本の読み取りをメモリ上で差し替え、将来の番号の反例が Check 460(k) や入口の語数検査でも止まらないことを確かめる。正常な原本は書き換えず、元ファイルの SHA-256 も保持する。Check 489 がこの CLI を実行する。

## Constraints

- Check 474c の「所在」セルは、`AGAINST_FILES` に在る against のフル名・短縮名・分冊と単純な Markdown リンクを `_lib_material_references` で読む。リンク化や分冊名への変更で状態の照合を落とさず、番号の直後の印を現在の register と比べる。20条件の合成対照を同じCheckへ接続する。
- **`warnings = ctx.warnings` を明示的に束縛する**（Check 385 が bare append を禁じる）。
- **section header の `# ── N.` は 1 か所にしか書かない**（Check 45b が二重計上を検出する）。
- 新しい Check を足すときは docstring の inventory も同じ commit で足す（Check 45）。

## Change impact

**この file が守っているのは「我々自身の記録の使い勝手」であって、ACD-1.0 の本文ではない。**
落ちたときに直すのは register か、その申告のどちらかで、**本文は動かない。**

## Audience-specific notes

- **監査人**: 構造の不一致は BLOCKING。491 の objection-map が追いついた番号の鮮度だけは ADVISORY として区別する。落ちた場合は失敗メッセージの差分・読取エラーを確認する。
- **監査人**: 構造の不一致と不正な追随番号は BLOCKING。491 の古い実在番号だけは ADVISORY として区別する。実在項目への申告があることは、人が実際に読んだことや反論を十分に反映したことの証明ではない。
- **第三者**: ここは内部の品質機構で、ライセンスの法的意味には関与しない。

- 2026-12-23（機械層・489 の重い行の削り）: 469 (c) の文字列リテラルの読み `_lits469c` を、中身を鍵に module の `_LITS469C` に覚える。`run` を 13 回呼ぶ `--self-test-objection-progress` では、76 本の scripts を毎回 token に割るのが `run` の時間の 3 分の 2 だった。consistency の 1 回では変わらない。自己検査は、self_reporting の篩と合わせて手元で 10.1 → 8.3 秒になった。旧と新の `run` の結果は実の木で同じ。

- 2026-12-23（機械層・自己検査の遅さ）: `--self-test-objection-progress` は、入口（checks_license_entry）の 2 回の run で 472n の引用の照合（`verify_dossier_quotations.load_sources` と `present`）を覚えて、2 度目を省く。load_sources は `open()` で読むので、自己検査の `Path.read_text` の差し替えの外にあり、objection-map の中身に依らない。present は (引用, 同じ blob) の純関数。CI の 489 で最も重い行（4 並列で 15 秒）で、手元では 8.1 → 5.5 秒。出力（全 case の観測の JSON）は旧と byte で同じ。

- 2026-12-23（採掘の指摘）: 自己検査の引用の照合の覚え（`present_once`）は、blob が `loaded`（`load_sources` の覚え）の持つものに限って覚え、ほかは本物の `present` へ渡す。鍵の `id(blob)` が使い回されないのは、blob が `loaded` に残るからである。一時の blob（`at_provenance` の `present(quote, norm(r.stdout))` など）は、解放の後に同じ id を次の文字列が取りうる。いまはその道が自己検査を通らないので、出力は旧と byte で同じ。将来の罠を閉じる直し。
