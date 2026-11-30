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

識別子と canonical URL は、`--version N.M` で選んだ出典 `LICENSES/ACD-N.M.txt` の path から導く。
リポジトリに適用中の版 (`LICENSE`) を替えても、過去の版の XML が別の版を名乗らない。
本文の `Version N.M` と、あれば `Short identifier: ACD-N.M` も同じ版であることを生成前に確かめる。

`notes` は 1.0 だけ凍結された文を使い、1.1 以降は今の主張を述べる。出力は SPDX の `ListedLicense.xsd` で検証できる（`xmllint --noout --schema`）。2026-11-07 に 1.0 と予行の 1.4 が通った。

## Constraints

- 出典の file 名・本文の `Version`・任意の `Short identifier` が指定した版に一致しなければ、XML を書く前に止まる。
  `ACD-1.5.txt` の中身が `Version 1.4` のままでも旧版は `licenseId="ACD-1.5"` を作れた。
  本文の過去の版への参照は識別子の宣言と混同しない。`--identity-self-test` はこの対照を行い、Check 489 からも回す。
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
