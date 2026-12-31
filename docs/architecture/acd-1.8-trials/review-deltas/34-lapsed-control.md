# 支配の終了 · 一時的な許諾権限が終了した後の新規利用者と既存利用者を分ける

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[支配の終了 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L237-L239)

献呈者が短期間だけ他社の特許を無償で許諾でき、その間は自分で特許を保有していない場合、保有終了を扱う文だけでは結論が出ない。

## Test case

D controls a claim during June without owning it. Its authority ends in July. A June user continues acting. A different user first obtains the Work in August. Assume D could grant the full terms during June.

**1.4**  Read the timing in §8.5 with irrevocability in §§8.1–8.2. Loss of authority and termination by the Dedicator are different issues.

**1.8 trial**  Sections 1.7 and 2.3 use historical points in time. Section 2.4 speaks of a direct licence even before receipt. Check whether the authority in June allowed grants to that class of future recipients and when each could take effect.

**Countercheck**  A June authority confined to existing named users may fail the control test at the outset. Do not turn the historical reference into continuing power to bind a third party.

**再読の条件**　権限中に成立した許諾の存続と、失効後に初めて関わる者に与える権限を別々に検討する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §8.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L427-L433) | `controlled` | `e3c5a18b0b689682` |
| [1.4 §8.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L397-L405) | `not terminable` | `fe1a06a0510e85ad` |
| [1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) | `irrevocable` | `af259dab9254a5ea` |
| [1.8 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) | `at any later time` | `83be19fea887d48c` |
| [1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) | `controls` | `4177b13fea8b0c3a` |
| [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) | `prior receipt` | `1591a47ed9391045` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
