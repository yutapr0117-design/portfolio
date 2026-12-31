# 登録意匠 · 登録意匠の外観と機能上の仕組みを同じ特徴として扱わない

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[登録意匠 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L237-L238)

同じ操作画面で外観と操作方式が別々に保護されると仮定する。一方の因果関係で他方まで許されるとの説明を防ぐ。

## Test case

The Work includes a screen layout and a navigation algorithm. Assume D controls both a registered design for the appearance and a separate patent on the algorithm. A fork keeps navigation but redraws every screen.

**1.4**  Sections 8.1 and 8.4 speak of patent claims. Do not import an express equation between a registered design and a claim from a later draft.

**1.8 trial**  Section 1.12 supplies that equation in the trial. Apply §2.3 twice, identifying the protected design and the functional feature independently. The draft does not decide whether a redesigned screen would infringe.

**Countercheck**  Reverse the facts by retaining the layout and replacing the algorithm. A conclusion about the navigation claim cannot establish design coverage. Recheck ownership of each right.

**再読の条件**　同じ操作方式のまま表示だけを変更し、各権利の対象とし得る特徴を対応付ける。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) | `patent claim` | `af259dab9254a5ea` |
| [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L411-L425) | `feature` | `ac19420f26e169c8` |
| [1.8 §1.12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114-L122) | `registered design` | `b469c99f0c73a9b2` |
| [1.8 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) | `claims of patents` | `83be19fea887d48c` |
| [1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) | `subject matter` | `4177b13fea8b0c3a` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
