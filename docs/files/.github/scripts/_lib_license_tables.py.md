---
file: .github/scripts/_lib_license_tables.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: https://github.github.com/gfm/#tables-extension- / .github/scripts/checks_license_references.py (Check 494 / 496)
---

# .github/scripts/_lib_license_tables.py

## What

Check 494 と 496 が共有する、GFM の表のセル分割と見出し・区切り行の照合。区切り行の各セルがハイフンと端のコロンだけで、見出しと列数が一致するかを見る。

## Why

2列の見出しと1列の区切り行は、GitHubでは表として認識されない。従来の検査はこの形を「すべて表の中にある」と報告していた。根拠・結論・状態を表で読む審査者が、検査結果と異なる表示を受け取ることを防ぐ。

## How

`checks_license_references.py` が `table_cells` / `delimiter_matches` を import する。外側の縦棒は任意、セル内容としてエスケープした縦棒は分割しない。GFM仕様の Example 199、200、203 に対応する。

`python3 .github/scripts/_lib_license_tables.py --self-test` は、一時文書へ実際の Check 494/496 を実行する14対照。既存の1000行の床を満たす正常な表と、検査対象の小さな表を併置する。壊した表を無視して床だけで成功する実装も検出できる。Check 489 がこの自己検査を回す。

## Constraints

- Markdown全体の解析器ではなく、既存の表走査が発見した見出しと区切り行の形を照らす。
- 不正な区切り行は列の幅の検査側にも残す。従来のCheck 496のmutationが、表を読まなくなっただけで成功へ変わらないようにする。
- 内容の意味、引用の正しさ、法的効果は判定しない。

## Change impact

審査資料や構造文書の表が、GFMの区切り行の規則を満たさない場合に既存Checkが失敗する。正常な任意の外側の縦棒・配置指定・エスケープしたセル内容は受け入れる。

## Audience-specific notes

- **新卒**: 見出しと区切り行の縦棒だけを増減しても、表示上の列を増減したことにはならない。列数を揃える。
- **監査人**: 根拠は [GFM §4.10](https://github.github.com/gfm/#tables-extension-)。合成対照は表示の前提を測り、本文の評価はしない。
- **エンジニア**: セルの分割条件を変えたら、Check 494/496の両方の実入口へ当てる。
