# 上流からの許諾 · 最低保証額の範囲内の再許諾と追加支払いが生じる一件を比較する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[上流からの許諾 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L246-L246)

最低保証契約の下では、同じ複製権でも一件増やして支払いが増える場合と増えない場合がある。支払済みかどうかだけでは判断できない。

## Test case

An upstream licence includes 100 downstream seats for a fixed minimum and charges for additional seats. The Dedicator has used only ten seats. Can it now grant unrestricted sublicences?

**1.4**  The question whether a licensed interest is held remains open in the dossier. Do not borrow the patent control definition as a general copyright rule.

**1.8 trial**  Test what the Dedicator can grant under §2.2 together with the duration and transfer terms in §2.4. Zero incremental cost for seat eleven does not answer whether the grant itself commits the Dedicator to pay for seat 101.

**Countercheck**  If the upstream party removes both the cap and the incremental charge later, check the later-time limb. Nothing in this comparison promises coverage for a past act during a shortfall.

**再読の条件**　将来の無制限な再許諾を今与えることで生じる債務と、一回の利用の限界費用を区別する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §1.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L91-L100) | `holds or may come to hold` | `369a752c9655d947` |
| [1.4 §8.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L427-L433) | `controlled` | `e3c5a18b0b689682` |
| [1.8 §2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) | `incurring a payment` | `d1a9d05d5cdeebdb` |
| [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) | `sublicensable` | `1591a47ed9391045` |
| [1.8 §2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129-L140) | `under a licence` | `a3a5a3997ef4a29a` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
