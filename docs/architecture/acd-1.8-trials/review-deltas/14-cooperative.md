# OSD 5 · 同じ計算基盤を共同利用する団体で運営者と利用者の権限を追跡する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 5 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L100-L103)

共同計算基盤で一部の団体だけが運営契約の当事者でも、実際の利用者に許諾が届くかを会員資格で判定すると対象者を狭める。

## Test case

A cooperative operates a batch system on behalf of one member. A nonmember independently obtains the same program from a mirror. Compare the two users without assuming membership in the cooperative grants authority to act for all members.

**1.4**  Section 1.6 follows the permission exercised by the system to its operator and principal. The nonmember can exercise a permission directly under the general grant.

**1.8 trial**  Section 1.4 reaches persons even before exercise. Section 4.2 excludes an identity filter. A service account records access to one cluster and says little about the legal capacity in which each job runs.

**Countercheck**  Run the next job for a second member. The principal changes, while access policy and the permission available to the nonmember using a mirror can remain constant.

**再読の条件**　運営者、処理を委託した団体、他の会員を分け、会員証がなくても別経路で取得した人の利用を説明する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §1.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L102-L107) | `on whose behalf it acts` | `98e02679dad5cf94` |
| [1.4 §4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L234-L240) | `identity` | `36dee2d46ee36105` |
| [1.8 §1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) | `anyone it acts for` | `eb2968f6d725601e` |
| [1.8 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | `identity` | `df739e64cf886e7a` |
| [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) | `directly from the Dedicator` | `1591a47ed9391045` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
