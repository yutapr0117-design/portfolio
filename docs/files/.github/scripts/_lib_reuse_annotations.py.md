---
file: .github/scripts/_lib_reuse_annotations.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: .github/scripts/checks_license_declaration.py / REUSE.toml / docs/architecture/total-check-runbook.md
---

# .github/scripts/_lib_reuse_annotations.py

## What

Check 444n のために root `REUSE.toml` の実 annotation を読む。TOML のコメント・別 table・文字列中の見本を宣言として数えず、文字列と文字列配列の `path` / `SPDX-License-Identifier` を扱う。

## Why

旧正規表現は先頭の `path = "**"` に続く字面だけを読み、コメントの識別子でも合格した。後の annotation が別の版を宣言しても見ず、正当な一重引用符や配列を誤って拒否した。適用版を読む機械側と検証側の意味を合わせる。

## How

`root_annotation_problems(text, expected, paths)` は root の全域宣言と、共有の repository path 一覧に対する最後の一致 table を検証する。`LICENSES/rounds/` の受領文は `NOASSERTION` と `override` を保ち、同じ directory でこのリポジトリが書いた file（`OWN_IN_ROUNDS`: `*-sent.txt`・`README.md`・`INVENTORY-*.md`）とその他は LICENSE から導いた識別子と比較する。`self_test()` の正負対照も Check 444n で実行する。

Python 3.11 以降では標準 `tomllib`、3.10 では `tomli==2.2.1` を使う。導入コマンドは runbook §0.3 / Layer 1 にある。両方が無い場合は導入方法付きの検証失敗となり、成功や traceback にはしない。

## Constraints

- [REUSE 3.3 の REUSE.toml 節](https://reuse.software/spec-3.3/#reusetoml)に従い、同一 file 内で最後に一致した table を選ぶ。`*` は slash を越えず、`**` / `**/` は越える。escape 後の文字は literal として扱い、`?` / `[]` を別の glob 記法へ拡張しない。
- これはこの repository の root annotation の契約を守る検査。全域 `**` / `**/` 宣言を要求し、上位を含む path や末尾 escape は検証対象外として失敗させる。新しい許諾例外を追加するなら、この契約も明示して更新する。自分が書いた file かどうかは名の規則（`rounds/README.md`）だけで決め、中身は読まない。
- file header・companion `.license`・子階層の `REUSE.toml` は合成しない。REUSE の Covered File の分類、SPDX 式全般の有効性、権利の帰属や REUSE 全適合を判定しない。REUSE.toml 自身に記録された適合性の留保は維持する。
- [Tomli 2.2.1 の互換層](https://pypi.org/project/tomli/2.2.1/)を使い、TOML parser を自作しない。Python 3.12 の検証環境に追加依存は不要。3.10 用の開発依存は配信サイトの runtime 依存とは別である。

## Change impact

root annotation の順序や glob を変える際に、全域の適用版と受領文書の例外が保たれるかを検出する。公開されたライセンス正文や REUSE.toml 自体はこの helper から変更しない。

## Audience-specific notes

- **AI agents**: `paths` は Check 本体が供給する追跡ファイル/zipball 一覧を使い、未追跡の開発環境を別途走査しない。
- **新卒**: 見本の文字列を見つけたことと、設定として読み手に適用されることを分ける。
- **監査人**: この gate の成功を REUSE lint の成功や個々の文書への許諾保証として引用しない。
