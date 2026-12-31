# 解釈規則 · 権利の取得者が別モジュールの受領者でもある紛争で解釈規則を使い分ける

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[解釈規則 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L241-L244)

二社合併後の企業が、一方の作品では権利承継人、他方の作品では利用者となる。企業全体を承継人と呼ぶと利用者としての読みを失う。

## Test case

Company C acquires the rights in module A. C also uses unrelated module B from a different Dedicator. Compare a demand by C over A and a defence by C over use of B.

**1.4**  Section 15.1 favours the reading giving You more. It does not spell out the capacity exclusion now found in the trial. Check what passed under §2.8.

**1.8 trial**  Section 9.1 excludes a person in the capacity in which §7.2 binds them. Test each claim separately. A transfer of A supplies no automatic reason to withhold a favourable reading about B.

**Countercheck**  Keep C and module B fixed but move the dispute to the liability cap. Section 8 is expressly outside §9.1, regardless of which side argues for the wider reading.

**再読の条件**　同一人について争点ごとの立場を記録し、責任制限の解釈にも同じ原則を用いていないか確認する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §15.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L604-L607) | `widest permission` | `8dbd7d17e925b0ff` |
| [1.4 §2.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L190-L194) | `successors` | `027dc1617ae78720` |
| [1.8 §9.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L487-L493) | `capacity` | `745afd95640ca113` |
| [1.8 §7.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L410-L429) | `acquire from the Dedicator` | `0d08e717bc1b63d3` |
| [1.8 §8.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L467-L483) | `LIABLE` | `e22fe78264f836ef` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
