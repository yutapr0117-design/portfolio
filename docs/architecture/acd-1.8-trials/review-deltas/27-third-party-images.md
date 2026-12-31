# プライバシー · 教材の被写体が後から献呈者になった場合の過去の利用を扱う

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[プライバシー の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L223-L224)

写真の撮影者と被写体を区別しても、被写体が後日その写真の別の権利について献呈者になった場合に、過去の利用まで許諾済みと誤読しうる。

## Test case

A photographer dedicates a tutorial. A person pictured in it later dedicates their own illustration embedded in the tutorial. A disputed publication of the photo occurred in between.

**1.4**  Section 11.4 withholds a privacy grant. The personal promise in §5.2(d) concerns the Dedicator and use of the Work. Establish whose act covered the photograph before drawing a conclusion.

**1.8 trial**  Section 1.3 defines the Work per person. The later dedication of the illustration does not identify the photograph as that person’s Work. Check §2.5(d) against the actual use and the exclusion in §6.4.

**Countercheck**  If the later notice expressly covers the photograph as well, revisit the scope and timing of the promise. It still supplies no general data-protection permission or assured retroactive clearance.

**再読の条件**　撮影者の適用日、被写体の別個の適用日、過去の利用日と請求日を分け、同意書の代用にしない。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §11.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L519-L530) | `personal data` | `1c7d2892d943e773` |
| [1.4 §5.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L280-L322) | `held by the Dedicator` | `9e3e34b346bd05db` |
| [1.8 §1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) | `For each Dedicator` | `d1fb144a8f43e06b` |
| [1.8 §2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) | `privacy` | `7f464a5bbf59951a` |
| [1.8 §6.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L393-L398) | `data protection law` | `6a5bdc08aff148bc` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
