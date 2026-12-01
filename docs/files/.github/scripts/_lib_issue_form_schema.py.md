---
file: .github/scripts/_lib_issue_form_schema.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_license_references.py (Check 493)
---

# .github/scripts/_lib_issue_form_schema.py

## What

`issue_form_problems(text)` は採用者の受付フォームを YAML として読み、必須値と入力欄の基本構造の誤りを返す。

## Why

Check 493 は `name:` / `description:` / `body:` が行頭にあるかだけを見ていた。全値null、空body、不正YAML、説明のmarkdownだけで入力欄が無いフォームをすべて合格にした。リンクがファイルへ解決しても、入力できる定義であることは別に確認する必要がある。

## How (usage)

```python
from _lib_issue_form_schema import issue_form_problems
problems = issue_form_problems(form_text)
```

Check 493 は解決済みファイルの文字列を渡し、返された理由へファイル名を付ける。`issue_form_regressions()` の30対照も同じCheckで実行する。PyYAML は既存のCheck 23が使う依存で、新しい外部依存ではない。

## Constraints

- `safe_load` を使い、parse不能とrootがmappingでない形を拒否する。
- name/descriptionは空でない文字列、nameは4文字以上。bodyは空でない配列で、markdown以外の入力欄を少なくとも1つ持つ。
- 入力型・attributes・表示用の必須値、idの形式/重複、dropdown/checkboxesのoptions、requiredの真偽値を検査する。
- 同labelでも異なるidを持つ形を拒否しない。checkboxesの上位labelは、公式schemaの表とvalidation文書の修正例が一致しないため、欠落だけでは拒否しない（存在する空値は拒否）。
- GitHub の全schema、UI到達性、実際の送信は検証しない。例えば任意属性すべての許可リストや類似ラベルの判定は扱わない。URL queryの解析は別の責務。
- 実フォームの内容・任意の利用報告という位置づけ・利用者の回答は変更しない。

一次仕様: [GitHubのvalidation errors](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/common-validation-errors-when-creating-issue-forms)、[form schema](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-githubs-form-schema)、[issue template設定](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)。

## Change impact

「鍵がある」から、値の型と基本構造を読めることへ検査を進める。現在の `acd-use.yml` はそのまま合格する。合格はGitHubで受付を実測したという意味ではない。

## Audience-specific notes

### For AI agents

リンク解析を改めた場合も、選んだファイルの内容はこのhelperへ渡す。架空のテスト用フォームも実在可能な入力欄を含める。

### For human engineers

採用者が記入するフォームの構成が、空欄やYAMLの打ち間違いで壊れないことをローカルで確認する。

### For third parties / auditors

テストは架空の定義だけを使い、issueや利用実績を作成しない。
