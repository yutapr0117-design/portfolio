# 公的登録 · 登録申請を二人が共同で行う場合の署名費用と匿名性を区別する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[公的登録 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L209-L210)

二人の利用者の一方だけが費用を負担すると申し出た。登録に協力する約束を許諾取得の前提と読めば、もう一方が許諾を失うように見える。

## Test case

Two licensees request one registration document. Only one offers to pay. The register accepts a confidential identity check but publishes names on a different optional form.

**1.4**  Section 2.3 dispenses with registration by a recipient to hold permission. It does not itself provide a positive undertaking to sign registry paperwork.

**1.8 trial**  Section 7.6 speaks of the requester, expense and required documents. Identify whose licence is being recorded and whether a joint request was made. Public disclosure is treated separately from a confidential identity check.

**Countercheck**  If the register makes publication compulsory, preserve the express identity qualification. The direct licence in §2.4 and the possible practical failure to record it are separate outcomes.

**再読の条件**　請求者の範囲、登録機関が必要とする書類、公表される身元、既存の直接許諾を個別に判定する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L149-L152) | `register` | `8b30d6821eeca5f8` |
| [1.4 §4.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L257-L263) | `no act of acceptance` | `35db4888cbe35a7e` |
| [1.8 §7.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452) | `public register` | `ea0f5e1499e59ebe` |
| [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) | `directly from the Dedicator` | `1591a47ed9391045` |
| [1.8 §1.12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) | `singular` | `b469c99f0c73a9b2` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
