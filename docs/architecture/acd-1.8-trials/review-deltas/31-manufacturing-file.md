# 受益者の範囲 · 製造データを受け取った人と成形品だけを買った人の保護を比較する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[受益者の範囲 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L214-L214)

生成物の設計ファイルと、その指示で作った物品は同一ではない。物品の買主を保護する根拠をデータの定義だけで説明できない。

## Test case

A program creates a machining file. A shop uses it to cut a part and sells the part without any file. The buyer later resells the part.

**1.4**  Section 8.4 lists outputs and other data. Identify whether the part is itself within a described category or derived from the Work under §8.1. The file and the object cannot be equated by naming both output.

**1.8 trial**  Test the shop’s act under §2.3 first. Section 7.4 has a separate route for someone who obtains a thing made by a described act. Beneficiary status alone does not create a patent licence for every later act.

**Countercheck**  If the identical part is made independently using different instructions, demand a new link to a described act. Keeping the same part number does not prove that link.

**再読の条件**　ファイル、製造行為、物品、その後の買主の各段階で、直接の許諾と約束への依拠を分ける。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L411-L425) | `output, or other data` | `ac19420f26e169c8` |
| [1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) | `anything derived` | `af259dab9254a5ea` |
| [1.8 §1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) | `other data` | `50a5a87df9e2074b` |
| [1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) | `have made` | `4177b13fea8b0c3a` |
| [1.8 §7.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L438) | `intended beneficiary` | `43759c4a8fff0ff2` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
