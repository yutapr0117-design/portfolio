# OSD 9 · 配布対象の一覧に記した外部プログラムを寄与と扱わない条件を整理する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 9 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L128-L142)

配布用の一覧に別製品の名前や照合値を書いた場合、一覧そのものの寄与と、一覧が指すプログラムの権利が混同される。

## Test case

A maintainer submits a dependency lockfile for inclusion. It names a proprietary program and records its digest. The program ships on the same medium under separate terms.

**1.4**  Test what was intentionally submitted under §1.9. Even if the lockfile qualifies, an entry in it is no evidence of rights over the referenced program. Section 2.7 preserves outside rights.

**1.8 trial**  Sections 1.11 and 10.4 ask what material was submitted and on whose authority. Check the inclusion notice at that point. Section 4.3 allows a collection without requiring matching terms for the companion.

**Countercheck**  Now send the program itself as a proposed addition. Recheck authority, exclusions and identification. Neither physical proximity nor a dependency edge decides those questions.

**再読の条件**　名前と照合値しか提出しない場合、実体も送る場合、別の権利者のコードである場合を切り分ける。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L121-L128) | `intentionally submits` | `97c36bb46c772619` |
| [1.4 §2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L184-L188) | `another person` | `1e7acdb00510df98` |
| [1.8 §1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) | `intentionally submitted` | `405f7af0ef0834d2` |
| [1.8 §10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) | `on whose authority` | `3ba9adc9eed22027` |
| [1.8 §4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) | `collection` | `8e1041364bb24bba` |
| [1.8 §6.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L374-L380) | `anyone other than the Dedicator` | `f2d49659a7206a96` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
