# 訴訟援助 · 既存契約の援助義務が選択式の場合に不行使約束の例外を判定する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[訴訟援助 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L237-L239)

旧契約が「資料提供又は相当額の支払い」を選べるとき、選択できる援助まで義務的といえるかが不明確になる。

## Test case

The Dedicator may enforce another party’s patent but does not own it. An earlier agreement allows D either to supply litigation records or to pay a fixed fee. Assume the underlying act meets the causal test.

**1.4**  Section 8.6 concerns assistance with claims reached by the licences. A bare right to enforce does not establish licensing control under §8.5. Check that threshold first.

**1.8 trial**  Section 2.5(b) reaches certain enforcement rights separately. For the exception, ask whether furnishing the records is required when an alternative performance was already available. Retain both readings until the contract is examined.

**Countercheck**  If records were mandatory at dedication, the exception has a stronger textual basis. A later amendment eliminating the payment option cannot alone establish the original obligation.

**再読の条件**　援助の必要性と、献呈時点に存在した選択権、後の契約変更を独立に判定する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 4 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §8.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L435-L443) | `authorise or assist` | `5f37aa73b066b46b` |
| [1.4 §8.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L427-L433) | `right to grant` | `e3c5a18b0b689682` |
| [1.8 §2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) | `as that contract stood` | `7f464a5bbf59951a` |
| [1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) | `on any theory` | `4177b13fea8b0c3a` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
