---
file: REUSE.toml
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-29
canonical-ref: LICENSE (許諾の権威) / LICENSES/ACD-1.0.txt (本文) / LICENSES/ACD-1.0.against.md #106 / LICENSES/ACD-1.0.against.md #108
---

# REUSE.toml

## What

**file 単位のライセンス情報**（REUSE Specification 3.3）。リポジトリ全体に
適用中の版（`LICENSE` が名指す）を、`LICENSES/rounds/**` には `NOASSERTION` を割り当てる。その中でこのリポジトリが書いた file
（`*-sent.txt`・`README.md`・`INVENTORY-*.md`）は、後に置いた 3 つ目の注釈で適用中の版へ戻す（2026-12-29）。
注釈の存在は REUSE 適合の証明ではなく、適用版は root `LICENSE` と Check 444n で照合する。

## Why

**`against.md` #106** —— このリポジトリは機械可読なライセンス宣言を強みとして掲げながら、
**file 単位の情報を 1 つも持っていなかった。** 6 つの*面*が許諾を宣言し Check 444 が整合を
強制しているが、**REUSE は*file* の水準で働き、その水準では無言だった**
（shipped 42 file のうち `SPDX-License-Identifier` を持つものは **0**）。

**2026-08-25 に `license-discuss` で（我々の投稿の 1 つ前のメッセージで）Matija Šuklje 氏が
「REUSE 実践 + SBOM + `rel=license`」を合意事項として告知している** ——
我々は step 3 / 4 を満たし step 1 を満たしていなかった。

## How

**per-file の comment header ではなく `REUSE.toml` を採った。**

REUSE 3.3 は comment header を **RECOMMENDED** と述べるだけで required とはしておらず、
`REUSE.toml` は同格の代替で、**shipped byte に 1 バイトも触れない。**
`main.js` は kernel が byte 凍結（Check 43）、`LICENSES/ACD-1.0.txt` は sha256 pin（Check 453）
なので、これは実務上の違いではなく前提の違いである。

**⚠ #106 の初版の disposition は「全 file に header を入れる必要がある」と述べ、それを障害として
扱っていた。仕様を読まずに制約を主張していた**（#87 / #103 と同じ失敗）。

## Constraints

- **⚠ これは REUSE 適合の主張ではない。** REUSE は licence file を
  `LICENSES/<SPDX 識別子>.txt` と命名することも求める。ACD-1.0 は SPDX 未登録なので
  適合形は `LICENSES/LicenseRef-ACD-1.0.txt` になるが、
  **`LICENSES/ACD-1.0.txt` は動かさないと公表している**（提出パケットが指す URL であり
  Check 453 が pin している）。**linter は命名の非適合を報告し続ける。**
  **その bind は `against.md` #108 に別途記録してあり、承認されれば解消する。**
- **著作権行は出自の記録**であって、権利の存在の保証でも、すべての権利が消えたという判定でもない。
  適用本文の §3 は法が許す範囲で Covered Rights を放棄し、§4.4 はその効力と独立に許諾する。root `LICENSE` と同じ区別である。
- **⚠ これは REUSE 適合の主張ではない。** [REUSE Specification 3.3 の License Files](https://reuse.software/spec-3.3/#license-files) は
  licence file の名を SPDX 識別子に合わせ、`LICENSES/` にその他のファイルを置かないことを求める。
  未登録の 1.4 なら名は `LICENSES/LicenseRef-ACD-1.4.txt` だが、このリポジトリは凍結した本文の path を動かさない。
- **命名だけが lint の失敗理由ではない。** 2026-09-24 の `reuse lint` 6.2.0 の測定では、同じ `LICENSES/` に置く審査資料から
  重複識別子が作られ、本文評価前に CRITICAL で停止した。資料を移した scratch コピーでは、散文・コード内の tag の文字列に由来する
  invalid expression も残った。根拠は `MACHINE-SURFACES-AUDIT.md` M2 と `against.md` #108。
  これはその日の測定記録であり、当時の件数を現在の再測定結果とは扱わない。
- **OSI の承認と SPDX 登録と REUSE 適合は別。** SPDX が同じ短縮識別子を登録し、注釈も登録後の識別子に合わせた場合には命名の問題が解消し得る。
  審査資料を含むディレクトリ構成や散文中の tag の問題は、登録だけでは解消しない。
- **著作権行は「歴史的事実としての著作」であって存続する主張ではない**
  ——ACD-1.0 §3 が Covered Rights を放棄している。root `LICENSE` の
  *"Authorship remains a historical fact; the rights do not"* と同じ区別である。
- **`LICENSES/rounds/**` の受領文は他人の言葉**なので `NOASSERTION` にしてある。
  **保存しているのは記録であって、我々が権利を主張する対象ではない。**
- **同じ directory でも、自分が書いた file は他人の言葉ではない。** 2026-12-29 まで、オーナーが送った投稿 6 通まで
  「それぞれの著者」・`NOASSERTION` と書いていた。注釈は file 単位なので、受領文の file に我々が付けたヘッダは `NOASSERTION` のまま残る。

## Change impact

- `# ⚠ THE APPLIED VERSION` の修正経緯は当時の版を記録する。適用版の更新でもこの履歴は置換しない。2026-11-08 までの適用版は 1.3 であり、1.4 の適用開始は 2026-11-23 である。
- 識別子を変えるときは `LICENSE` / `machine.json` / Check 444 の 6 面と**同時に**。
- **SPDX へ登録されたら** 実際に登録された版と識別子を確認して、注釈・本文の path・適用面を揃える。
  その後に `reuse lint` を再実行し、登録を根拠に全適合を推定しない。

## Audience-specific notes

- **AI（実装者）**: **仕様を読まずに「できない」と書かない** —— この file が存在するのは、
  そう書いた disposition を原典で反証したからである。
- **監査人**: **適合していない点をこの file 自身が冒頭で述べている。**
- **第三者**: 許諾の権威は `LICENSE` と、そこが名指す版の本文である。
