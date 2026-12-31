# OSD 7 · 中間者が別条件を提案して断られた後に受領者が行使できる権利を示す

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 7 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L108-L111)

配布業者が追加保証を求め、交渉が不成立になった。後からその配布業者経由でコピーを受け取る人に追加契約が必要かという反論を試す。

## Test case

A distributor proposes a paid warranty. The publisher refuses. A customer receives an already shipped copy without signing the proposed terms.

**1.4**  Sections 2.3 and 4.6 support a direct path for the customer. They do not set out a separate rule for the effect of a counterproposal on an offer where acceptance is required by law.

**1.8 trial**  Section 4.2 expressly keeps the offer open after different terms are proposed. Track the customer separately under §2.4. An act may accept where required. The failed negotiation adds no warranty.

**Countercheck**  Replace the unaccepted warranty with a separate, signed support agreement. Examine that agreement for support remedies without treating a signature as a prerequisite to the direct licence.

**再読の条件**　提案者自身への申込みの存続、下流への直接許諾、交渉していた追加保証の成否を分ける。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L149-L152) | `any act of acceptance` | `8b30d6821eeca5f8` |
| [1.4 §4.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L257-L263) | `in their own right` | `35db4888cbe35a7e` |
| [1.8 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | `proposes different terms` | `df739e64cf886e7a` |
| [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) | `whoever supplied` | `1591a47ed9391045` |
| [1.8 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L465) | `WARRANTY` | `9869f73adf747226` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
