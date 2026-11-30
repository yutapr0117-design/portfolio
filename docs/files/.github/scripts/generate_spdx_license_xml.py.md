---
file: .github/scripts/generate_spdx_license_xml.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.txt / LICENSES/ACD-1.0.spdx.xml / .github/scripts/generate_status.py
---

# .github/scripts/generate_spdx_license_xml.py

## What

`--version N.M` で選んだ本文から **SPDX License List 提出用の XML** を生成する（既定は 1.0）。FREEZE-DATA の固定内容と異なる出力は書き込まず停止する。

```
npm run spdx-xml            # 生成 (出力: LICENSES/ACD-1.0.spdx.xml)
npm run spdx-xml -- --check # 同期しているかの判定のみ (Check 445a が使う)
python3 .github/scripts/generate_spdx_license_xml.py --version 1.4 --check
```

## Why

SPDX への収録が受理されると提出者は **XML とテストテキストの作成を手伝う**ことを求められる。
手書きでは本文と XML が食い違いうる。未凍結の版は本文から生成し、凍結済みの版は同じ生成処理で一致を確認する。生成器の変更を理由に、確定済みの XML を上書きしない。

`generate_status.py` (STATUS.md) と同じ「生成物 + regenerate-compare Check」設計。

## How (usage)

識別子と canonical URL は**選択した本文のパスから導出**する。適用宣言 `LICENSE` から取ると、適用版が変わった日に旧版の XML が別の版を名乗ってしまう。

`notes` は 1.0 だけ凍結された文を使い、1.1 以降は今の主張を述べる。出力は SPDX の `ListedLicense.xsd` で検証できる（`xmllint --noout --schema`）。2026-11-07 に 1.0 と予行の 1.4 が通った。

## Constraints

- **ライセンス本文には `<optional>` / `<alt>` によるマッチング緩和を使わない。** ACD-1.0 §16.4 が
  「識別子は一つの固定テキストを指す」と定めており、変異を許す表現はその設計と矛盾する。
- Work に添える通知の Full text URL は可変なので、`standardLicenseHeader` では `<alt>` を使う。
- FREEZE-DATA の表の欠落・重複、不正または重複した出力の pin、既に固定した本文と既存の XML に対する pin 欠落も停止理由。未凍結の新版や、XML をまだ置いていない版の初回生成は引き続き可能。
- **preamble を落とさない。** informative だが SPDX のテキスト一致は file 全体で行われる。
- Python 3.10+ 専用 (PEP 604)。Check 104 が version guard を強制する。

## Change impact

- **段落分割ロジックを触ったら Check 445c が守る。** 本文は 79 桁で折り返してあるので改行を
  空白へ潰すが、**条項番号で始まる行は新しい段落として扱う** —— そうしないと条項の境界が
  失われる。§12 を落とす退行を入れると 445c が 6 条項の欠落を報告する（実測済）。
- 出力形式を変えたら、既存の凍結済み XML が同じ内容を生成するか確認する。Check 445a の不一致を、凍結物の再生成で解消しない。版の指定と生成器の差分を調べる。

## Audience-specific notes

### For AI agents
- 役割タグ: `generator`, `spdx-submission`, `single-source-derivation`

### For human engineers (新卒レベル)
- 本文と XML は同じ版で照合する。新しい内容を出すときは新版として作り、確定済みの版の同一性を保つ。

### For third parties
- 独自ライセンスの申請物を drift させないための実装例。

**版の指定（2026-11-01・portfolio-25 の依頼）**: `--version N.M` で `LICENSES/ACD-N.M.txt` から `LICENSES/ACD-N.M.spdx.xml` を作る（既定 1.0・その出力は byte 不変）。1.1 以降の本文は冒頭に身分表示を持ち `-` × 80 の区切り線の後に題名が来るので、題名と版はそこから読む（区切り線の前を読むと SPDX の name が身分表示の文になる・1.3 で実測）。Check 445 は存在する全 `ACD-*.spdx.xml` を同じ 445a〜e で照合するので、出す版の XML を置いた日からその版も守られる。
