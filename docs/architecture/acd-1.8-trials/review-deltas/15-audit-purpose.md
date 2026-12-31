# OSD 6 · 同じ検査コードを規制監査と競合製品の比較に使う場合の目的制限を検証する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 6 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L104-L107)

推奨用途を「規制対応の監査専用」と掲げた開発者が、競合製品の評価を嫌う場面で、推奨の効力とサービス契約の範囲が混ざる。

## Test case

A publisher requests use for compliance audits only. A competitor runs the same local tests to compare products. The request arrives after the recipient acquired the code.

**1.4**  Sections 4.3 and 10.3 leave no field restriction in that request. Check §5.2 separately if the publisher tries to make continued local use subject to a contract.

**1.8 trial**  Sections 4.2 and 4.4 cover purpose and preferences. For a licence holder running its own copy the question is use of the Work. Section 5.5 separately deals with the publisher running it as a service.

**Countercheck**  Change only who runs the benchmark. A refusal to provide bespoke analysis on a hosted service does not by itself remove the permission to run the acquired code locally.

**再読の条件**　取得済みのコード、後から示す要望、オンラインで提供する別の評価業務を区別する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L234-L240) | `field of use` | `36dee2d46ee36105` |
| [1.4 §10.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L480-L485) | `any request` | `bd405e7df961b871` |
| [1.4 §5.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L280-L322) | `by contract` | `9e3e34b346bd05db` |
| [1.8 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | `field of endeavour` | `df739e64cf886e7a` |
| [1.8 §4.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297-L300) | `preferences` | `4cf142c5acd4212c` |
| [1.8 §5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L357) | `runs the Work for others` | `43bde5e626161cf8` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
