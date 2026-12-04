---
file: LICENSES/ACD-1.5.spdx.xml
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.5.txt / .github/scripts/generate_spdx_license_xml.py
---

# LICENSES/ACD-1.5.spdx.xml

## What

ACD-1.5 の英語本文を SPDX のライセンス記述用XMLの形へ変換した確定物。2026-12-04 に作成。

## Why

本文とXMLの差を再生成で照合できるようにする。XMLの存在自体は外部の収録や承認を示さない。

## How

`python3 .github/scripts/generate_spdx_license_xml.py --version 1.5 --check` で `ACD-1.5.txt` からの再生成結果と照合する。

## Constraints

凍結したXMLを手で編集しない。本文が単一の入力で、FREEZE-DATA がXMLのbyteも固定する。

## Change impact

生成器の変更時も既存の凍結出力を保持し、版を明示した `--version 1.5 --check` で一致を確かめる。

## Audience-specific notes

- **監査人**: この説明が指すfileの版・状態・根拠を原本で確認する。
