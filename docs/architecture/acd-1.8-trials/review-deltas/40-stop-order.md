# 救済の範囲 · 作為命令と継続中の違反を止める命令を責任制限で区別する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[救済の範囲 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L241-L244)

登録書類への署名を求める命令と、不行使約束に反する請求を止める命令で、perform の読みが同じになるかを確かめる。

## Test case

A recipient seeks an order to stop a continuing assertion in breach of a covenant. Another seeks an order requiring a signature. Neither requests money.

**1.4**  Section 14.2 describes liability for assertion or exercise in breach of listed covenants. Do not supply an express rule about both forms of order by copying the trial explanation.

**1.8 trial**  Section 8.2 preserves orders to perform. Performance of a negative promise can be read to include cessation. The candidate makes that reading visible without creating a new entitlement to an order.

**Countercheck**  A claim for lost sales remains a damages question. Test it against the listed exceptions even when the conduct underlying both remedies is identical.

## 文言候補（未採決）

§8.2 の該当箇所だけを仮置換。変更を採らない場合は上の反例を開示に残す。

- 現行試案　`an order to perform a covenant or undertaking`
- 候補　`an order to perform a covenant or undertaking or to stop a breach of it`

受領者が違反の停止を求める場面を明示する。停止命令が常に認められるとの誤読や、献呈者側の負担増を避けるため、救済の新設とは説明しない。

区切り線以下の空白区切りは 5249 語から 5256 語（+7）。他の候補との合算前。

**再読の条件**　損害賠償、具体的な履行、違反停止の三つを個別に記録し、裁判所が命令を出す権限自体は推定しない。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 4 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §14.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L585-L592) | `LOSS OR DAMAGE` | `a990b4e814c5347b` |
| [1.4 §14.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L594-L599) | `asserting a claim` | `e3c1064125bf42f7` |
| [1.8 §8.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L467-L483) | `order to perform` | `e22fe78264f836ef` |
| [1.8 §7.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448-L452) | `to sign` | `ea0f5e1499e59ebe` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
