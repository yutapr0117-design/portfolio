---
file: .github/scripts/checks_license_register_structure.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_license_self_reporting.py (自己申告した「数」を守る側) / docs/architecture/check-repository-consistency-map.md
---

# .github/scripts/checks_license_register_structure.py

## What

ライセンス register の**構造**が機械可読で在り続けることを守る Check 群。

- **469** 自己申告の「列挙」が、消化した項目で古くならないこと
- **474** 不利な事実の register が、潰すための backlog として機械可読であること（state token）
- **475** 反証表の全行が日付つきの状態を宣言していること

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
- **第三者**: ここは内部の品質機構で、ライセンスの法的意味には関与しない。
