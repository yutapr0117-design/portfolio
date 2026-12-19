---
file: LICENSES/ACD-1.0.jurisdictions-3.md
audience: ai, human (提出者), 監査人, 採用検討者, 学術研究者, 第三者全般
last-updated: 2026-12-19
canonical-ref: LICENSES/ACD-1.0.jurisdictions.md (法域別の読みの 1 冊目) / LICENSES/ACD-1.0.jurisdictions-2.md (2 冊目・ドイツ) / LICENSES/ACD-1.0.txt (凍結中の本文)
---

# LICENSES/ACD-1.0.jurisdictions-3.md

## What

**法域別の読みの 3 冊目。** 中身はカナダ（§8a）、§8 の続き（§8b・メキシコ・アルゼンチン・コロンビア・ウクライナ・ベネズエラほか）、日本の §2d（知財取引指針と不行使条項）・§2f（61 条 2 項の留保推定と 117 条）。2026-12-19 に 2 冊目から、1 字も変えずに移した。1 冊目と同じく、**問い** / **本文の手当て（条番号）** / **確立していないこと** の 3 段で書く。

## Why

2 冊目 `ACD-1.0.jurisdictions-2.md` が byte の advisory（Check 495・180,000）を越えた（194,211 byte）。1.6 草案の読みの段（Hermes の T441・T457 の当てなど）がドイツの §3 の末に足され続けていたためである。§3 とその末の段は、外向きの文書（QUESTIONS-FOR-COUNSEL・REVIEWERS-RECORD・QUESTION-INDEX・FAQ）と試作の 7 冊目が名指すので、2 冊目に残した。そうすれば名指しを動かさずに済む。名指しの少ない前半（§8a〜§2f・109,754 byte）をこの冊へ移した。

## How

- 節の番号（§8a・§8b・§2d・§2f）と中の小見出しは、2 冊目にあった時のまま。外からは「`jurisdictions-3.md` §8a「人格権」」の形で名指す。
- 移した塊の sha256 は 12268c4a…（2 冊目での塊）、末の改行を 1 つに揃えた塊は 18aea04e… である。冒頭の注の後に、その塊がそのまま在る。
- 逐語照合（470b・506）の面に入る（`checks_license_quotation.py` の `ACD-1.0.jurisdictions-[0-9]*.md`）。
- 2026-12-19 より前の記録（台帳・議題の記録・CHANGELIST）が「`jurisdictions-2.md` のカナダ」「jurisdictions-2 の中南米」と書く所は、この冊を指す。生きている名指し（AS-OF の 7 行・台帳の 8 か所・README・rounds の鏡 2 本・1 冊目の注 3 つ）は、同じ PR でこの冊へ替えた。

## Constraints

- 中の文を直すときは、1 冊目と同じ規則に従う（帰属の形・不利な事実を消さない・判例と法の引用は同じ段落に出典）。
- 断定しない。手当てがあることと、それが有効であることは別で、この冊も前者しか主張しない。

## Change impact

カナダの段を足す・直す PR と、§8 に新しい法域の段・日本の新しい段を足す PR は、この冊を触る（§8b の末か冊の末へ）。ドイツの段と 1.6 草案の読みの段は 2 冊目の末へ足す。

## Audience-specific notes

- **審査者**: カナダ・中南米・日本の独占禁止法の側で、献呈と人格権の放棄がどう読まれるか。各段では、**確立していないこと**の段が先に限界を述べる。
