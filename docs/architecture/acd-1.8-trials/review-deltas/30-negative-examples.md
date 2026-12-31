# 学習と因果関係 · 禁止例だけを収めた教材から学んだ回避動作の因果関係を検討する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[学習と因果関係 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L236-L238)

失敗例しか含まない教材から、モデルが回避手順を獲得した。教材が手順を直接教えた場合と、処理しただけの場合の二択では評価できない。

## Test case

A model learns a retry policy after seeing only failed traces from the Work. The successful policy is never printed in it. Assume the policy is the claimed feature, and the Dedicator controls the claim.

**1.4**  Section 8.4 asks whether the feature results at least partly from the content. Lack of a positive example precludes a shortcut based solely on an express recipe. It does not answer causation.

**1.8 trial**  Section 2.3(b) separately addresses learning from content. Keep the evaluation rule fixed, replace the traces with unrelated failures and compare the recovered policy. Preserve any evidence of earlier training.

**Countercheck**  If an external evaluator already encodes the entire policy and the traces merely start the run, processing alone is weak evidence. A changed benchmark score does not by itself identify the claimed feature.

**再読の条件**　反例、別に与えた評価器、学習済み機能のどれが対象の特徴を生んだか、必要な比較実験を示す。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 4 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L411-L425) | `in whole or in part` | `ac19420f26e169c8` |
| [1.4 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L109-L115) | `evaluate` | `52e1d6d1361435b8` |
| [1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) | `learned from its content` | `4177b13fea8b0c3a` |
| [1.8 §1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) | `indirectly` | `50a5a87df9e2074b` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
