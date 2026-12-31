# OSD 1 · 再配布時の前払残高が複製費と利用料のどちらで減るかを切り分ける

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 1 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L48-L61)

同じ前払カードでも、追加の媒体を届けるときと、手元の同じコピーを再配布するときに残高を減らすのとでは、対価の対象が違う。

## Test case

A publisher sells ten prepaid delivery credits. One is used when it sends a drive. The buyer copies that drive for a second customer without requesting delivery. Does the publisher get a second credit?

**1.4**  Read the payment exception in §5.2(b) with the royalty-free grant and the limit at the end of §4.5. A new sale by the buyer supplies no new copy or service from the publisher.

**1.8 trial**  Section 5.4(c) expressly ties the copy or service to the Dedicator. A deduction triggered solely by onward copying would need another basis. Record who delivered what before classifying the charge.

**Countercheck**  Change the transaction to a second drive ordered from the publisher. An agreed delivery charge can now fit the exception. A separate support subscription is another transaction. The wording supplies no allocation formula for a mixed invoice.

**再読の条件**　販売者が献呈者でもあるケースで、コピーの交付、第三者への再配布、別の保守サービスの三つを伝票上で区別できるか。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §4.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L222-L224) | `royalty-free` | `9135729b4b70536c` |
| [1.4 §5.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L280-L322) | `for providing a copy` | `9e3e34b346bd05db` |
| [1.4 §4.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L248-L255) | `material as to which that person is a Dedicator` | `4cbff2a334f0ea71` |
| [1.8 §5.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L328-L347) | `a copy that the Dedicator provides` | `79ee1969d7d56c5c` |
| [1.8 §5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) | `collateral means` | `81ee542c80eb7a78` |
| [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) | `royalty-free` | `1591a47ed9391045` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
