# 取得速度の例外 · 回復しないダウンロード枠と一時的な集中負荷制限を区別する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[取得速度の例外 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L48-L61)

「最初に十回、その後は補充なし」という配信規則が、取得速度だけの制限に含まれるか。再配布回数の制限にも誤って広げられうる。

## Test case

A hosted compiler also supplies a copy of the Work. Each user starts with ten download tokens. Compare a daily refill with a balance that can never refill.

**1.4**  The service wording in §5.2 refers to running the Work without providing a copy. Do not assume that the whole service exception applies to a supplied copy.

**1.8 trial**  Section 5.5(b) singles out rate. A permanent quota has a measurable total even over unlimited time. The proposed test asks what the term limits, separately from how long the service remains online.

**Countercheck**  A cap on making additional copies after download concerns use of an acquired copy. Even a daily reset does not convert that cap into a rate of obtaining copies from the service.

## 文言候補（未採決）

§5.5 の該当箇所だけを仮置換。変更を採らない場合は上の反例を開示に残す。

- 現行試案　`a term limiting only the rate of obtaining it`
- 候補　`a term limiting only the rate of obtaining it without limiting the total number of copies obtainable over time`

受け手にとって、生涯上限を速度制限と呼ぶ解釈を狭める。一方、期限付き配信を事実上の総量制限と捉える余地が生じる。提供継続を求めない §8.1 と一緒に読む。

区切り線以下の空白区切りは 5249 語から 5259 語（+10）。他の候補との合算前。

**再読の条件**　一日ごとに回復する上限、永久に回復しない上限、手元からの複製制限の三つを分ける。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 4 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §5.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L280-L322) | `without providing a copy` | `9e3e34b346bd05db` |
| [1.8 §5.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L349-L357) | `rate of obtaining it` | `43bde5e626161cf8` |
| [1.8 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L465) | `keep available the Work` | `9869f73adf747226` |
| [1.8 §5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) | `restriction` | `81ee542c80eb7a78` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
