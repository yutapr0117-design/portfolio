---
file: .github/scripts/_lib_census_constants.py
audience: ai, human (新卒), 監査人, OSI license-review participants, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/generate_gap_census.py / .github/scripts/checks_license_corpus.py
---

# .github/scripts/_lib_census_constants.py

## What

生成器の `READ_MISHITS` を、コードを実行せず静的な集合として読む。Check 476e が、誤命中と判定した本の集合を
census の表と判定文へ照らすときに使う。

## Why

従来の読取りはあらゆる関数呼出しを空集合と扱った。`set(["MIT"])` も空になり、実際には非空の集合を
「表の 0 件と一致」として通していた。逆に `{"Multics"}` と同じ `set(["Multics"])` を誤拒否した。
また全 AST を歩くため、関数内の同名のローカル変数がモジュールの値を上書きしたように読まれた。

## How

モジュール直下の単一の単純代入（型注釈付きも可）から、6 語族をキーとする辞書を読む。
値は文字列の集合リテラル、`set()`、または文字列の list / tuple / set リテラルを一つ渡す `set(...)` に限る。
関数・クラスのローカル代入は候補にしない。重複したキー、再代入、モジュール内の条件付き代入、
値を計算する未対応の式などは `ValueError` にし、空集合へ置き換えない。

`read_mishits_failures()` は正常な表記、非空の constructor、作用域、曖昧な代入、未対応の式を対照する。
Check 476e が毎回実行し、読取り不能や対照の失敗を BLOCKING へ渡す。

## Constraints

これは生成器が持つ静的な宣言の読取りであり、Python プログラム全体の実行や副作用を証明する道具ではない。
`eval` / `exec` / 任意の関数呼出しを使わない。対応外の動的な定義を追加するときは、未読を空と見なして続けず、
検査側が安全に読める形を設計する。モジュールで `set` 自体を再定義している constructor も受け付けない。

ライセンス本文を読み直したか、誤命中という意味判断が正しいかは判定しない。判定した集合と表の同一性を扱う。

## Change impact

生成器と保存済み census の内容を変更しない。現在の集合は tdm 0 / ml 1 / train 1 / model 11 / param 6 / art4 2 のまま。
集合の要素を持つ式を空集合として照合したり、ローカル変数の値を根拠として採用したりしなくなる。

## Audience-specific notes

- **後任 AI / エンジニア**: 読取り不能の診断は、比較が一致したという意味ではない。静的に読める宣言へ戻すか、対応形式を検証付きで拡張する。
- **審査者 / 監査人**: 表と生成器の照合は手読判定の出所を揃えるためのもので、判定の内容を自動承認しない。
