---
file: LICENSES/ACD-1.4.spdx.xml
audience: ai, human (新卒), 監査人, 採用担当, 学術研究者, 第三者全般
last-updated: 2026-12-01
canonical-ref: LICENSES/ACD-1.4.txt / .github/scripts/generate_spdx_license_xml.py
---

# LICENSES/ACD-1.4.spdx.xml

## What

**SPDX License List への提出用 XML。自動生成物で、手で編集してはならない。**
生成元は `LICENSES/ACD-1.4.txt`。生成器は版を省略すると 1.0 を選ぶ。

```
npm run spdx-xml -- --version 1.4
```

## Why

提出物に使う XML を読み直すときは、本文と XML の版を一致させる。
たとえば `licenseId` は `ACD-1.4`、`crossRef` の末尾は `ACD-1.4.txt` になる。
1.0 の XML を正しく生成しても、この二つの値が 1.4 の本文に対応することは検証できない。
版を明示すると、この取り違えを再現手順の段階で防げる。

検証には生成器の `--check` を使う。対象版の本文から生成した結果を、保存済みの XML と比較する。
保存済みの XML への書き込みは行わない。

## How (usage)

リポジトリのルートで `npm run spdx-xml -- --version 1.4 --check` を実行する。
差があれば、まずどの版の本文と生成器を用いたかを確認する。

## Constraints

- **手で編集しない。** 更新には上記の版付きの再生成コマンドを使う。
- **`<optional>` / `<alt>` によるマッチング緩和は使わない。** ACD-1.4 §16.4 が
  「識別子は一つの固定テキストを指す」と定めており、変異を許す表現はその設計と矛盾する。
- **preamble も含める。** informative だが、SPDX のテキスト一致は file 全体で行われるので、
  落とすと**提出テキストと配布テキストが食い違う**。

## Change impact

- **手で作らない理由**: 提出は一度きりではなく本文は改善され続けるので、提出物が本文に追従しない設計だといつか嘘を提出する。本文から**導出**し、Check 445 が BLOCKING で守る（STATUS.md に対する Check 121 と同じ regenerate-compare 設計）: **445a** 再生成して一致するか（手編集と本文 drift を捕捉）／**445b** well-formed かつ `licenseId` が出典の本文と一致（生成器の欠陥を捕捉）／**445c** 本文の全条項が XML に現れる（段落分割の欠陥を捕捉）。445b / 445c は生成器を壊して独立に RED を実測済み。
- 再生成結果のほかに、次の内容を元の本文と突き合わせられる。
  - XML の名前空間と `licenseId`。
  - `crossRef` が参照する本文の版。
  - 本文の条番号の順序と、条の中にある参照番号の扱い。
  - `standardLicenseHeader` に入る適用通知。
  - `isOsiApproved` は XML の属性であり、審査結果の一次資料は OSI の公表情報にある。
- 生成器が識別子と本文 URL を決める起点は選択した版の本文。
  リポジトリに適用している版を切り替えても、1.4 の XML が他の版を名乗ることはない。

## Audience-specific notes

### For AI agents
- 役割タグ: `spdx-submission`, `generated-artifact`, `do-not-edit`
- この file を編集する変更は**ほぼ確実に誤り**。生成器か本文を直せ。

### For human engineers (新卒レベル)
- 1.4 の凍結本文と付属 XML が対応するかは、版を指定した `--check` で再現できる。
  生成した XML があることと SPDX の登録状態は別々に確かめる。

### For third parties
- 独自ライセンスを SPDX へ申請する際の、提出物を drift させないための実装例。
