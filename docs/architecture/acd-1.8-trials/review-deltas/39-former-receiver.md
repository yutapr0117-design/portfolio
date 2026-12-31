# 倒産手続の担当者 · 管財人の退任後に個人で行う利用まで職務上の拘束が続くかを確認する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[倒産手続の担当者 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L241-L241)

手続開始時に選任された管財人が退任後に自分のために同じコードを使う。役割による拘束と本人の一般的な利用を分ける必要がある。

## Test case

A receiver administers the Dedicator’s assets. Years after discharge, the same person uses the program privately. No asset was transferred to that person in a personal capacity.

**1.4**  Section 2.9 treats an officer as a transferee for §2.8. Check the relevant rights and the capacity in which the officer acted.

**1.8 trial**  Section 7.2(d) names the officer. The candidate confines that route to the office. It does not erase a breach during the appointment.

**Countercheck**  If the former receiver later acquires a relevant patent personally, test §7.2(a) and (b) again. The end of an appointment cannot decide the transfer question.

## 文言候補（未採決）

§7.2 の該当箇所だけを仮置換。変更を採らない場合は上の反例を開示に残す。

- 現行試案　`in a proceeding Section 7.3 describes`
- 候補　`acting in that capacity in a proceeding Section 7.3 describes`

職務外の行為を一律には拘束できなくなる点が受け手の負担。退任後に独立の譲受人になった場合には (a)・(b) の経路を残す。

区切り線以下の空白区切りは 5249 語から 5253 語（+4）。他の候補との合算前。

**再読の条件**　在任中の財産管理、退任後の私的利用、個人で権利も譲り受けた場合を別々に読む。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 4 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §2.9](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L196-L201) | `Such an officer` | `a93a98d751754dff` |
| [1.4 §2.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L190-L194) | `transferee` | `027dc1617ae78720` |
| [1.8 §7.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L410-L429) | `similar officer` | `0d08e717bc1b63d3` |
| [1.8 §7.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L431-L433) | `act of an officer` | `4152bad9c00c23ec` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
