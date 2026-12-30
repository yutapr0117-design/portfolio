---
file: LICENSES/ACD-1.0.reviewer-positions.md
audience: ai, human (新卒), 監査人, 学術研究者, 第三者全般
last-updated: 2026-12-31
canonical-ref: LICENSES/ACD-1.0.review-precedents.md (提出ごとの記録) / LICENSES/ACD-1.0.objection-map.md / LICENSES/ACD-1.0.against.md
---

# LICENSES/ACD-1.0.reviewer-positions.md

## What

**審査者が「主題」について述べたことの記録。** 人格権（§1.49 / §1.59）/ 著作権だけでは足りない
（§1.50）/ 弁護士（§1.52）/ 非ソフトウェア資産と AI スキル（§1.55）/ REUSE と機械可読な
ライセンス表示（§1.56）/ 特許の広さと採用（§1.58）/ 長さ（§1.60）/ 献呈と許諾の同居（§1.61）。

## Why

**`review-precedents.md` が 921 行で advisory を越えたので二分した。** 境界は規模ではなく
**何についての記録か** —— 向こうは「**この提出はどう扱われたか**」（1 つの提出の顛末）、
本書は「**審査者はこの主題について何と言っているか**」（複数の提出を横断する主題）。

**読み手が違う。** 条文の主題を確かめに来た審査者は本書を、先例の顛末を確かめに来た審査者は
向こうを読む。

## How

- **節番号は変えていない**ので、既存の `§1.4x` / `§1.5x` / `§1.6x` 参照はすべて解決する
- 新しい節は「1 つの提出の話か、1 つの主題の話か」で置き場所を決める
- 読み方の規律は同じ —— 原文・発言者・日付を書き、**その読みが establish しないことを併記する**

## Constraints

- **有利な材料も落とさない。** 不利な事実の一覧は「不利に間違える圧力」を作る
  （`BLIND-SPOTS.md`「引き継ぎで失われるのは事実ではなく枠」(1)）
- **新しい引用を見つけたことを、新しい論点を見つけたことと取り違えない**（#111）——
  書く前に**文ではなく論点を grep する**

## Change impact

節を足したら `objection-map.md` の表と `against.md` の `#N` も同じ commit で。
Check 460 face (k) が `#N` / `E<n>` の解決性を、Check 459 が索引の網羅を強制する。

## Audience-specific notes

- **審査者**: ここは「あなたと同じ立場の人が過去に何と言ったか」の記録である
- **後任 AI**: 主題が増えたら**条文の主題**と**提出の作法**で割る（disposition は予算表に記載）


## Speaker-capacity boundary (2026-12-30)

この公開ページは要約であり、全文の正本は `LICENSES/ACD-1.0.reviewer-positions.md` です。引用ごとに発言時点の役割と capacity（`BOARD-DECISION`、`ROLE-AT-EVENT`、`PERSONAL-CAPACITY`、`SUBMITTER-CLAIM`、`ROLE-UNKNOWN`）を記録します。後日の役職を過去へ遡及せず、個人発言や提出者の主張を OSI の規則・委員会勧告・理事会決定へ昇格させません。役割の不一致は両方を残して未解決とします。これは venue の source class とは別の speaker-role 軸です。


## Role provenance correction (2026-12-31)

正本の役職ドシエにある補いを、審査者向け要約にも明記する。これは speaker-capacity の一般表を置き換えず、役職の時点と根拠を限定するための記録である。

- OSI の [ATO 2026: Open Source Licensing 101](https://opensource.org/blog/ato-2026-open-source-licensing-101)（掲載 2026-11-24）は、2026-10 の講演時点の McCoy Smith 氏を “Chair of OSI’s License Committee” と記す。この資料はその時点の役職を支えるが、就任月やそれ以前の発言の権威までは確定しない。
- OSI の 2025-01-17 理事会議事録は Josh Berkus 氏を新しい License Review Committee chair に任命する動議を記録するが、効力日は記載しない。2026 年の議事録が Berkus 氏を過去形で労い、Smith 氏の委員会報告を記すことから、開始月を逆算しない。
- したがって、発言ごとに `ROLE-AT-EVENT` と `PERSONAL-CAPACITY` を分け、後日の役職を過去へ遡及しない。リスト上で委員長署名が見つからないことは探索範囲の観測であり、役職不在の証明ではない。

この補いは、個人発言を OSI の規則・委員会勧告・理事会決定へ昇格させないという既存の境界を具体例で再現可能にする。

作成: OpenAI Codex (ChatGPT) · AI-generated
