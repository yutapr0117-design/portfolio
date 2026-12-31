# 一部無効 · 同じ文に有効な同意と無効な同意が並ぶ場合の切り離し単位を特定する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[一部無効 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L241-L244)

ある地域で将来の不作為への同意だけが無効な場合、同じ文にある作為への同意まで落とすかで保護が変わる。

## Test case

Assume a decision invalidates prospective consent to one type of omission in jurisdiction J. All other acts and jurisdictions are left unaddressed by that decision.

**1.4**  Section 12.6 explicitly refers partial invalidity of §12.2 to §15.2. Start with minimum reformation and then consider severance in J.

**1.8 trial**  Section 9.2 asks whether a part can stand alone and whether local reformation is lawful. Evaluate the remainder of §2.6 and the independent covenant in §2.5(c) separately.

**Countercheck**  If deleting the disputed words leaves no intelligible permission, do not assume a fragment can stand alone. The separate grant of Covered Rights still needs its own analysis under §2.7.

**再読の条件**　修正可能性、自立する部分の切離し、同じ地域で残る別の約束、他地域への波及を順に判定する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §12.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L562-L564) | `in part` | `fb42a068f45f9530` |
| [1.4 §15.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L609-L614) | `minimum extent` | `dd680a498d97a879` |
| [1.8 §9.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L495-L500) | `can stand alone` | `805401744ea6a2a2` |
| [1.8 §2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L233-L241) | `act or omission` | `4b96fa0eb12845cd` |
| [1.8 §2.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L243-L248) | `cumulatively` | `8ff2c84498820d1c` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
