---
file: .github/scripts/_lib_json_numbers.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: .github/scripts/checks_meta_validity.py / .github/scripts/checks_repo_hygiene.py
---

# .github/scripts/_lib_json_numbers.py

## What

`loads_json(text)` は Python 標準の JSON 復号に、非標準の数値トークンを拒否する規則を足す。Check 32 の公開 JSON-LD と Check 343 の `.well-known/**/*.json` が共有する。

## Why

Python の `json.loads` は、標準 JSON に無い `NaN`・`Infinity`・`-Infinity` を受理する。ライセンスの値が正しくても、別の欄にこれらがあると標準の受け手は文書全体を復号できない。構文検査が「valid JSON」と報告する条件を受け手が読む形式へ合わせる。

根拠は [RFC 8259 第6節](https://www.rfc-editor.org/rfc/rfc8259#section-6) と [Python の json 復号器](https://docs.python.org/3/library/json.html#infinite-and-nan-number-values)。`parse_constant` でこれらの裸のトークンを拒み、文字列の中身は調べない。

## How

既存の Check 343 が `numeric_syntax_selftest_errors()` の22対照を実行する。同じ raw JSON を従来の復号器と変更後へ渡し、9種類の非標準トークンの受理が変わること、有効な文字列・エスケープ・配列・boolean・null・数値が維持されること、従来から不正な構文が引き続き不正なことを照合する。

Check 32 / 343 は公開資料そのものも同じ helper で復号する。入力資料への書込みやネットワークアクセスは行わない。

## Constraints

- 数値の字句の検証であり、全 schema の意味やライセンスの法的効力を認定しない。
- `1e400` のように JSON の文法に合う指数表記は拒まない。Python の通常の数値変換と精度の制約は変えない。
- 重複した object のキーに関する規則は変更しない。別の検査が扱う一意性と区別する。
- 既存の HTML script 抽出範囲と、JSON-LD の意味に関する検査は維持する。

## Change impact

構文チェックが保証する形式を標準 JSON の数値字句へ合わせる。凍結ライセンス、公開 JSON、権利宣言の値、CSP hash、binary metadata を変更しない。

## Audience-specific notes

### For AI agents

文字列中の `NaN` を正規表現で排除しない。復号器が数字のトークンとして認識した場合だけ拒む。

### For human engineers

ライセンスの URL が合っていても、文書全体が JSON として壊れていれば外部の利用者は読めない。その破損を公開前に検出する。

### For auditors

22対照は合成資料である。既存の現行公開資料に非標準の数値が見つかったという報告ではなく、その混入を従来の構文検査が見逃す欠陥への修正である。
