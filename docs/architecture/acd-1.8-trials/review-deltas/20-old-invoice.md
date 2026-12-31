# 報酬請求権 · 献呈前の未払報酬と献呈後の利用料の境界を示す

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[報酬請求権 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L241-L241)

過去の利用分を翌月に請求する契約では、請求書の日付だけで放棄対象を決めると誤る。

## Test case

A copy was used in May, the dedication was applied in June and the invoice was issued in July. Compare a remuneration right arising under a Covered Right with a debt owed under a separate licence.

**1.4**  Section 3.2 covers remuneration arising from use. It gives no express before-or-after test for accrued rights. Identify the basis of each receivable before assuming the entire invoice is affected.

**1.8 trial**  Section 2.1 expressly includes rights arising before application and excludes a right held under a licence from surrender and waiver. Record accrual and basis separately. Check the covenant against assertion as a further question.

**Countercheck**  Hold the dates fixed and substitute an agreed delivery fee. Section 5.4(c) tests its purpose. Neither the invoice date nor the word royalty proves that a particular debt survives.

**再読の条件**　同日発行の二つの請求書で、権利の発生日と根拠を入れ替えても区別できるか。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §3.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L210-L214) | `remuneration` | `53e4b5e38498508f` |
| [1.4 §5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L268-L278) | `a payment` | `f49ffd158b21815e` |
| [1.8 §2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129-L140) | `before or after` | `a3a5a3997ef4a29a` |
| [1.8 §2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) | `any Covered Right` | `7f464a5bbf59951a` |
| [1.8 §5.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L328-L347) | `payment You agreed` | `79ee1969d7d56c5c` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
