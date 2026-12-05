---
file: .github/scripts/_lib_mutation_premise.py
audience: ai, human, auditors
last-updated: 2026-12-05
canonical-ref: .github/scripts/mutation_probe.py (premise を呼ぶ) / .github/scripts/checks_license_references.py (Check 471 (e) の見出しの形)
---

# .github/scripts/_lib_mutation_premise.py

## What

mutation の前提（premise）の helper。`no_section_numbered(N)` は、LICENSES/*.md のどの見出しも節 N を持たないことを確かめる callable を返す（Check 471 (e) の `_allnum471` と同じ見出しの形）。

## Why

「存在しない番号を足す」型の mutation は、試作の冊や記録の冊の節が伸びると、足した番号が実在の節へ解決して SURVIVED に見える（2026-12-05: 試作の冊に「## 42.」が増え、471 (e) の mutation の §42 が解決した）。probe は当てる前に前提を確かめ、崩れていれば STALE と名指して止める（統合の提案）。`mutation_samples_common.py` の行の予算（110）の内に置くため、2026-12-05 にこの file へ分けた。

## How (usage)

mutation の entry に `"premise": no_section_numbered("98")` を書く。doctest 1。

## Constraints

- 見出しの形を Check 471 (e) と揃える（ずれると前提の照らしが Check の解決と食い違う）。

## Change impact

471 (e) の見出しの正規表現を変えたら、`_HEAD_RE` も合わせる。

## Audience-specific notes

- 機械層: 週次の probe で STALE が出たら、mutation の値をどの冊にも無いものへ替える。
