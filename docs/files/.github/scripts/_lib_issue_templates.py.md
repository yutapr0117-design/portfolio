---
file: .github/scripts/_lib_issue_templates.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-11-30
canonical-ref: .github/scripts/checks_license_references.py (Check 493)
---

# .github/scripts/_lib_issue_templates.py

## What

採用者フォームの URL が指定する template を、`.github/ISSUE_TEMPLATE` のファイルと照らす。
`issue_template_problems(forms, documents)` は指定の件数と誤りの文を返す。
`documents` は参照元の名前と本文の組、`forms` は template ディレクトリである。

## Why

query を正規表現の prefix だけで読んでいたため、存在しない名前を percent-encode で付け足しても
既存のフォーム名と誤認した。また、正しい percent-encoded の名前や query 順序の変更は拒否していた。
採用者の受付先を説明するとき、URL が実際に指定する値と別のファイルを照合してはいけない。

## How (usage)

単純な `issues/new?…` の query を読み、fragment を除いて `parse_qs` で復号する。
HTML の ampersand 表記にも対応する。`template` が無い通常の issue 作成 URL はフォーム指定として数えない。

- `template` は空でない値を 1 個だけ持つこと。同じ値の重複も、黙って一方を選ばない。
- 復号後の値は basename とし、解決先が template ディレクトリの直下であることを確認する。
- 実在するファイルに `name` / `description` / `body` の鍵があることを従来どおり照らす。

## Constraints

- 実際の issue は作らず、ネットワークも使わない。GitHub UI の到達性・受付動作を保証する検査ではない。
- 単純な URL 記法を対象とし、Markdown 全般やフォームの YAML schema 全体を新たに解析しない。
- 自己対照は架空のフォームと一時ディレクトリだけを使い、実フォーム・正式な読み・固定資料は書き換えない。

## Change impact

20 条件の自己対照を Check 493 に接続する。正しい通常形・percent-encoding・query 順序を保ち、
欠落名・空値・重複・directory 外のパス・復号不能を止める。通常の issue URL の除外と必須の鍵も対照する。
隔離した実 Check の 18 条件は旧 10/18 → 新 18/18。現行資料に対する module の 7 判定は前後で同一。

## Audience-specific notes

- **実装者**: query の値を丸ごと読むことで、以前読まなかったディレクトリ外のファイルへアクセスを広げない。
- **監査人**: 観測したのは指定値とローカルファイルの対応であり、GitHub の画面でフォームを開く操作は行っていない。
