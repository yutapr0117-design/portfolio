# 帰属義務 · 慣行として続いてきた引用形式を省いた場合の効果を明示する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[帰属義務 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L95-L99)

1.4で列挙する custom は1.8の列挙に見当たらない。明示の依頼がなく、何年も続いた引用形式だけを根拠に表示を要求する場合が残る。

## Test case

Every prior release credits a laboratory in a prescribed order. No instruction appears in the new package. A downstream release omits the credit entirely.

**1.4**  Section 10.3 names custom expressed by the Dedicator. Section 10.2 also allows omission of attribution. Identify evidence of expression before relying on the more specific sentence.

**1.8 trial**  Sections 4.1 and 4.2 already address the general question. Restoring the noun in §4.4 reduces an inference from its deletion. It need not change the outcome.

**Countercheck**  If a separate sponsor contract requires a report, examine the parties and the source of that obligation. The candidate does not settle the enforceability of a different agreement.

## 文言候補（未採決）

§4.4 の該当箇所だけを仮置換。変更を採らない場合は上の反例を開示に残す。

- 現行試案　`requests, preferences and expectations`
- 候補　`requests, preferences, customs and expectations`

慣行という語を復活させると、別契約で約束した慣行まで無効にするとの読みが出る。主語と Under this Dedication の限定を維持する。

区切り線以下の空白区切りは 5249 語から 5250 語（+1）。他の候補との合算前。

**再読の条件**　単なる慣行、献呈者が明文化した希望、別の契約で引き受けた行為を分ける。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §10.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L480-L485) | `custom` | `bd405e7df961b871` |
| [1.4 §10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) | `attribution` | `6b4c6734d51ed4be` |
| [1.8 §4.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297-L300) | `expectations` | `4cf142c5acd4212c` |
| [1.8 §4.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L270-L275) | `no condition` | `f6ea5f5fe4f84f37` |
| [1.8 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | `attribution` | `df739e64cf886e7a` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
