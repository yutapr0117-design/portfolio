# 出願の承継 · 出願譲渡後に補正で初めて現れた請求項について許諾権限を確認する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[出願の承継 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L237-L239)

出願は献呈者が保有していたが、譲受人の補正後に初めて問題の請求項が成立した。「Patent Claim」と呼べることと許諾できることが分かれる。

## Test case

D dedicates code while owning application A, assigns A, and the assignee amends it. Only the issued claim as amended would cover the code. Assume no later licensing authority for D.

**1.4**  The future-ownership language in §8.1 does not expressly mention an application D once held. Do not assume D ever owned or could license the issued claim.

**1.8 trial**  The same-application link in §1.7 can bring a later grant into the defined class. Control remains a separate test in §2.3. Recheck the independent covenant in §2.5(b) and what was transferred under §7.5.

**Countercheck**  If the assignee files a distinct application, require evidence connecting the issued claim to the application specified by the text. A similar description alone is insufficient. The meaning of control before grant remains a review question.

**再読の条件**　同じ出願への補正と独立の再出願を区別し、請求項の範囲、支配、約束、承継のそれぞれを確認する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) | `now or in future` | `af259dab9254a5ea` |
| [1.4 §8.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L427-L433) | `at the time in question` | `e3c5a18b0b689682` |
| [1.8 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) | `later granted` | `83be19fea887d48c` |
| [1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) | `controls` | `4177b13fea8b0c3a` |
| [1.8 §2.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192-L231) | `whether or not` | `7f464a5bbf59951a` |
| [1.8 §7.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440-L446) | `an application` | `ffe930b58179bf73` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
