---
file: .github/scripts/generate_spdx_license_xml.py
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-11-30
canonical-ref: LICENSES/ACD-1.0.txt / LICENSES/ACD-1.0.spdx.xml / .github/scripts/generate_status.py
---

# .github/scripts/generate_spdx_license_xml.py

## What

`LICENSES/ACD-1.0.txt` から **SPDX License List 提出用の XML** を生成する。

```
npm run spdx-xml            # 生成 (出力: LICENSES/ACD-1.0.spdx.xml)
npm run spdx-xml -- --check # 同期しているかの判定のみ (Check 445a が使う)
```

## Why

SPDX への収録が受理されると提出者は **XML とテストテキストの作成を手伝う**ことを求められる。
手書きすると本文の改善に追従せず、**いつか嘘を提出する**。生成にすることで、本文を直せば
`npm run spdx-xml` 一発で提出物が追従する。

`generate_status.py` (STATUS.md) と同じ「生成物 + regenerate-compare Check」設計。

## How (usage)

識別子と canonical URL は**決め打ちせず `LICENSE` の 2 行から導出**する:

    SPDX-License-Identifier: ACD-1.0
    Full text: LICENSES/ACD-1.0.txt

Check 444 と同じ単一ソースなので、path を変えても生成器と Check が同時に追従する。

`notes` は 1.0 だけ凍結された文を使い、1.1 以降は今の主張を述べる。出力は SPDX の `ListedLicense.xsd` で検証できる（`xmllint --noout --schema`）。2026-11-07 に 1.0 と予行の 1.4 が通った。

## Constraints

- **現行生成器は本文に `<optional>` / `<alt>` を置かない。** 本文をそのまま再符号化する実装方針であり、
  SPDX の照合規則を §16.4 が禁じるという意味ではない。照合用タグは表記の識別を定め、改変本文の頒布を許可しない。
  Work に添える通知の Full text URL には `<alt>` を使う。公式根拠は `docs/architecture/acd-license-rationale.md` §9。
- **preamble を落とさない。** 現行生成器はこれも含めて保存する。SPDX の照合は定められた非実質的な差を扱い、ファイル全体の byte 一致を求めるものではない。
- Python 3.10+ 専用 (PEP 604)。Check 104 が version guard を強制する。

## Change impact

- **段落分割ロジックを触ったら Check 445c が守る。** 本文は 79 桁で折り返してあるので改行を
  空白へ潰すが、**条項番号で始まる行は新しい段落として扱う** —— そうしないと条項の境界が
  失われる。§12 を落とす退行を入れると 445c が 6 条項の欠落を報告する（実測済）。
- 出力形式を変えたら `LICENSES/ACD-1.0.spdx.xml` を再生成して commit すること
  （しないと Check 445a が RED）。

## Audience-specific notes

### For AI agents
- 役割タグ: `generator`, `spdx-submission`, `single-source-derivation`

### For human engineers (新卒レベル)
- 「提出物を生成にする」判断の理由は**一度きりではないから**。本文は改善され続けるので、
  追従しない設計だといつか食い違う。

### For third parties
- 独自ライセンスの申請物を drift させないための実装例。

**版の指定（2026-11-01・portfolio-25 の依頼）**: `--version N.M` で `LICENSES/ACD-N.M.txt` から `LICENSES/ACD-N.M.spdx.xml` を作る（既定 1.0・その出力は byte 不変）。1.1 以降の本文は冒頭に身分表示を持ち `-` × 80 の区切り線の後に題名が来るので、題名と版はそこから読む（区切り線の前を読むと SPDX の name が身分表示の文になる・1.3 で実測）。Check 445 は存在する全 `ACD-*.spdx.xml` を同じ 445a〜e で照合するので、出す版の XML を置いた日からその版も守られる。

## 本文の範囲

対応する入力は、既存 ACD の `Autonomous Commons Dedication`、`Version N.M`、任意の `Short identifier: ACD-N.M` の順の非空行と、その後に始まる本文。本文開始は行頭の `PREAMBLE`（括弧の注記を付けられる）または `1. DEFINITIONS`。1.0 のように題名で始めるか、説明の metadata と `-` 80 個の区切り行を先に置く。

区切り行より前は先に除外する。そこで `PREAMBLE` や `1. DEFINITIONS` を説明・引用しても、XML の題名や本文に混ぜない。題名・版・本文見出しをこの書式で読めなければ、CLI は書込み前に終了コード 2 で止まり、未知の書式を推測して提出物を作らない。一般のライセンスや Markdown を解釈する道具ではない。

`source_boundary_failures()` は一時的な架空の ACD-9.9 本文から実際の `build()` を呼ぶ 14 対照。Check 445a で毎回実行し、再生成どうしの一致では見えない生成器の誤りも調べる。実在する本文・凍結 XML は変更しない。
