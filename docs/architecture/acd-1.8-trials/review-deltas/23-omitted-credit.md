# 人格権 · 無音区間の切除と実演者のクレジット脱落が同時に起こる編集を検討する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[人格権 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L242-L244)

編集による変化と、編集後に名前を載せなかったことを一つの同意で説明してしまうと、作為と不作為の違いを見落とす。

## Test case

A performer dedicates a recording. An editor cuts a silent interval and omits a spoken credit. Assume the performer can give consent. Analyse the cut as an act and the absence of a replacement credit as an omission.

**1.4**  Section 12.2 uses act. Section 10.2 separately removes a recipient attribution duty. The absence of that duty alone does not settle the reach of consent to an omission.

**1.8 trial**  Section 2.6 expressly says act or omission and §1.5 names performers. Check the covenant and waiver separately if a particular consent is ineffective.

**Countercheck**  Put a second performer in the recording who did not dedicate anything. The first performer cannot supply that consent. A claim of false endorsement also requires its own analysis.

**再読の条件**　編集のみ、表示の省略のみ、双方が起きる場合を比較し、第三者の実演について留保する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §12.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L538-L546) | `any act` | `f3c4655549eaa9b6` |
| [1.4 §10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) | `give attribution` | `6b4c6734d51ed4be` |
| [1.8 §2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L233-L241) | `act or omission` | `4b96fa0eb12845cd` |
| [1.8 §1.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L51-L55) | `performers` | `49e139cdc0efe309` |
| [1.8 §6.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) | `false representation` | `18e17a343b9bf99e` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
