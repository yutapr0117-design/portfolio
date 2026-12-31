# OSD 3 · 原作の通知が残る一つのコミットに改変をまとめた場合の同条件配布を確認する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 3 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L80-L94)

履歴を一つにまとめると、原作の通知が差分にも及ぶと読み違えやすい。改変して配れるかと、改変者の追加分を同じ条件に置いたかを分ける必要がある。

## Test case

A fork squashes a patch and its upstream history into one commit. The only visible licence header predates the patch. Assume the patch author controls the new code.

**1.4**  Sections 4.2 and 4.5 permit making and distributing the adaptation. Section 16.3 permits the author to apply the same instrument to the new contribution. A historical header alone is poor evidence of that choice.

**1.8 trial**  Section 10.2 addresses a retained notice directly. Test the separate act of making the new material available with a notice identifying the changes. Commit topology supplies neither authority nor the decision to dedicate.

**Countercheck**  Keep the squashed commit, add a release notice expressly covering the patch and publish it. This changes evidence of coverage without changing the freedom to make the fork. Check separately for an actual submission under §10.4.

**再読の条件**　原作の通知を残すだけの版と、自分の変更部分を特定して新しく適用する版について、受領者がどこを同条件で再利用できるか説明する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232) | `modify` | `5f758734dafdbc01` |
| [1.4 §4.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L248-L255) | `any adaptation` | `4cbff2a334f0ea71` |
| [1.4 §16.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L663-L667) | `rights of their own` | `7f6c10770fcc135f` |
| [1.8 §10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558) | `Leaving in place a notice` | `7134819c424e633f` |
| [1.8 §10.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564-L592) | `a Contribution is submitted` | `3ba9adc9eed22027` |
| [1.8 §2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) | `prepare derivative` | `d1a9d05d5cdeebdb` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
