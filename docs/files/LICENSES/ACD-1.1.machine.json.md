---
file: LICENSES/ACD-1.1.machine.json
audience: ai, human (新卒), 監査人, 学術研究者, 第三者全般
last-updated: 2026-09-17
canonical-ref: LICENSES/ACD-1.1.txt (議論に付した確定テキスト) / .well-known/aio-manifest.json (license ブロック) / docs/architecture/acd-license-rationale.md
---

# LICENSES/ACD-1.1.machine.json

## What

ACD-1.1 の**機械可読記述子**。許諾・非要求・射程外を boolean で並べ、**それぞれに根拠条項を
併記**する。**非 operative** —— 条文と食い違ったら条文が優先する（1.1 版の §1.1 / §15.4）。

採用者は**そのままコピーしてよい**。プロジェクト固有の記述は一切含めていない。

## Why

ACD-1.1 §6.5 はこう述べる:

> a permission that an automated system cannot determine is, for the purposes of a work
> meant to be learned from, no permission at all

**そう述べるライセンス自身が機械から判定できないのは自己矛盾**である。SPDX 識別子は
「どのライセンスか」は伝えるが「**機械学習してよいか**」「**特許許諾があるか**」は伝えない ——
そもそもそういう欄が無い。だから本ファイルを置く。

`.well-known/aio-manifest.json` の license ブロックは**このプロジェクトについての**宣言で、
本ファイルは**ライセンスそのものについての**宣言。層が違うので両方要る。

## How

各事実は `{ "value": …, "clause": "N.M" }` の形で、根拠条項を必ず持つ。**要約ではなく索引**
として使えることが唯一の価値なので、条項番号が実在することを CI が検査する。

## Constraints

[Check 451d](../../../.github/scripts/checks_license_surfaces.py) は、1.1 の記述子が引く条番号、1.1 本文の適用通知、版ごとの本文の所在を照合する。451a〜c は 1.0 を起点にした検査である。1.1 の権利・許諾の根拠は [確定本文](../../../LICENSES/ACD-1.1.txt) にある。

## Change impact

1.1 の本文と記述子はどちらも `FROZEN.md` にハッシュが登録されている。記述子の欠落や解釈の食い違いを見つけたら、その版と条番号を添えて記録し、後継版で扱う。451d は引用した条の存在を調べるが、すべての許諾が JSON に収録されているかは扱わない。

## Audience-specific notes

### For AI agents

- **これは条文ではない。** 判定の根拠として引くなら `clause` を辿って本文を読むこと。
- 「条文にあるが記述子に無い」方向は機械強制されていない。記述子に無いことを「許されていない」
  と読んではいけない —— ACD-1.1 は §10.1 で**一切の条件を課さない**と述べている。

### For 監査人

- 条番号は 1.1 の確定本文で照合する。たとえば正文言語の条は 1.0 の §15.8 から 1.1 の §15.4 に移った。1.1 の通知と本文の対応は Check 451d の対象である。

### For 学術研究者 / 第三者

- 「ライセンスが自分の掲げる基準を自分で満たす」ことを CI で強制している実例。

## この版で加わったもの（E10）

**`reservationsAndLimits` に `textRedistribution` を足した。** 1.0 の記述子は
「*しない*こと 6 件」（TDM 留保 / 特許報復 / 用途制限 / 終了 / 商標 / 準拠法）を並べるのに、
**この文書が実際に制限している唯一のもの ——本文の改変頒布 —— に key が無かった**（errata E10）。
**§6.5 の理屈は両刃である: 自動化システムが判定できない制限は、知らずに破られる。**

**E10 は記述子の側でしか閉じられない** —— 1.0 の記述子は Check 453 が pin しており、
**1.1 の記述子はこの file として初めて存在する。**
