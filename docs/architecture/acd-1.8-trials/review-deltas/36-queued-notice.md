# 寄与の事前通知 · 予約投稿の確定後に表示した特許通知を事前表示として数えるか

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[寄与の事前通知 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L128-L142)

予約投稿を選んだ後、サーバーが送信するまでに注意書きが変わる。提出者に判断の機会があったかは受信時刻だけでは分からない。

## Test case

A contributor confirms a scheduled patch at noon. The destination adds a patent notice at 12:30 and shows it in a locked queue. Delivery occurs at 13:00.

**1.4**  Section 1.9 asks about intentional submission and the venue. It lacks the trial’s specific advance patent notice test.

**1.8 trial**  Section 1.11 puts notice before submission. Delivery and an irrevocable decision to send occur at different times here. The proposed wording selects the decision.

**Countercheck**  Require a fresh confirmation at 12:45 after displaying the notice. A new decision can matter. A transport retry without user action is weak evidence of one.

## 文言候補（未採決）

§1.11 の該当箇所だけを仮置換。変更を採らない場合は上の反例を開示に残す。

- 現行試案　`to the person submitting it before it is submitted`
- 候補　`to the person submitting it before that person commits to sending it`

受け手は投稿キューの待ち時間にだけ表示された条件に依存できなくなる。反面、いつ送信を確定したかの証明が必要になる。再確認可能なキューで時点が早過ぎないかを検討する。

区切り線以下の空白区切りは 5249 語から 5252 語（+3）。他の候補との合算前。

**再読の条件**　取消不能な予約、再確認を伴う予約、投稿の手動再送で、本人に示した版を一つずつ特定できるか。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 4 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §1.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L121-L128) | `intentionally submits` | `97c36bb46c772619` |
| [1.4 §2.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L182) | `time of submission` | `b5c12144c25867e6` |
| [1.8 §1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) | `before it is submitted` | `405f7af0ef0834d2` |
| [1.8 §10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) | `at submission` | `3ba9adc9eed22027` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
