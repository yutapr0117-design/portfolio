---
file: .github/scripts/_selftest_spdx_xml_syntax.py
audience: ai, human, 監査人
last-updated: 2026-12-01
canonical-ref: .github/scripts/generate_spdx_license_xml.py / .github/scripts/checks_ci_verify.py (Check 489)
---

# .github/scripts/_selftest_spdx_xml_syntax.py

## What

提出用 SPDX XML の属性値が元の名称へ復元でき、構文が不正な出力を成功として保存・同期判定しないことを実 main で確認する。

## Why

本文用の escape だけでは引用符を含む名称を属性値へ入れられない。生成終了と byte 一致だけでは、XML として読めない提出物を成功扱いできてしまう。

## How

`python3 .github/scripts/_selftest_spdx_xml_syntax.py`。位置引数で別 checkout、`--json` で個別結果を指定する。Check 489 からも実行する。

## Constraints

- 引用符、二種類の引用符、山括弧、ampersand、実体参照に似た文字列、非 Latin 文字、tab を持つ名称を一時 9.9 本文へ入れ、生成物を XML parser で読み直して同一の名称か調べる。
- 構文上不正な文字が名称・本文に在る場合、生成と `--check` の両方で非ゼロ終了し、未作成・既存の出力を保つ。byte が一致する不正 XML も同期成功にしない。
- 一時資料で正常生成・再生成・同期・不一致を確認する。実際の凍結 1.0〜1.4 は `build()` だけを呼び、XML として読めることと識別子、本文 bytes の不変を照合する。既存 XML のある 1.0・1.4 は全 bytes 一致を確認し、1.1〜1.3 の XML は保存しない。
- XML 構文の対照であり、SPDX schema、申請受理、法的効果は認定しない。

## Change impact

名称と XML の組立てを変えた場合、属性の復元・不正時の出力保全・凍結 bytes の三つを維持する。

## Audience-specific notes

申請担当者が、生成成功と機械可読性を取り違えないための対照である。正式な読み、GATE、提出本文は更新しない。

## Related

`docs/files/.github/scripts/generate_spdx_license_xml.py.md`、`docs/architecture/check-repository-consistency-map-2.md`。
