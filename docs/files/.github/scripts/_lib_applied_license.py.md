---
file: .github/scripts/_lib_applied_license.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSE / .github/scripts/checks_governance_sync.py (Check 441e)
---

# .github/scripts/_lib_applied_license.py

## What

root `LICENSE` の SPDX tag を一意・完全一致で読み、適用する ACD の版を返す共有 reader。`applied_acd_match(text)` の group 1 は `ACD-N.M`、group 2/3 は major/minor。tag が欠ける、不正、複数なら `None`。

## Why

未登録の ACD に `SPDX-License-Identifier: ACD-1.4` と書くと、SPDX License List の短縮IDの位置へ未登録名を置くことになる。実際の式を `LicenseRef-ACD-1.4` に直しても、旧 reader の一部は読めず、別の reader は接頭辞ごと版名と解釈して資料との照合を壊していた。識別表記と本文の版キーを分け、全経路で同じ規則を使う。

一次仕様: [SPDX 2.3.1 Annex D](https://spdx.github.io/spdx-spec/v2.3.1/SPDX-license-expressions/) の D.1/D.3 は user-defined license reference を `LicenseRef-` で表す。

## How (usage)

```python
from _lib_applied_license import applied_acd_match
match = applied_acd_match(license_text)
applied_id = match.group(1) if match else None
```

`python3 -m doctest .github/scripts/_lib_applied_license.py`。`applied_tag_regressions()` の19の対照は Check 441e が毎回実行する。

## Constraints

- このリポジトリの未登録 ACD 一版の適用宣言を読む。一般の SPDX expression parser ではない。複合式や別の namespace を ACD 一版へ縮約しない。
- 裸の `ACD-N.M`、不正な接尾辞、Unicode 数字、複数・矛盾・不正行との併存を拒否する。通常の本文中に引用した tag は宣言行としない。
- 改行は LF/CRLF、tag 末尾の空白、最後の改行なしを受け入れる。全文 path の一致・凍結 pin・適用版と提出対象の区別は各 consumer が引き続き検証する。
- `LICENSES/ACD-*.txt` / frozen JSON・XML / 送信控え / 提出対象 marker の歴史的な値は書き換えない。

## Change impact

root LICENSE の reader (Check 441e/442/444/464b/468v/472h、status 生成、mutation の適用版、確定と予行、binary 権利 metadata) が共有する。内部の `ACD-N.M`、本文 path、manifest の版キー、binary に記録した版は変えない。

## Audience-specific notes

### For AI agents

適用版を読むために独自の SPDX 正規表現を再導入しない。`LicenseRef-` を凍結した本文やファイル名へ機械的に足さない。

### For human engineers

公開した tag の正しい表記と、本文を探す版名を分ける小さな reader。

### For third parties / auditors

この変更は識別表記の修正で、権利の内容、適用している版、承認・収録状態の変更ではない。
