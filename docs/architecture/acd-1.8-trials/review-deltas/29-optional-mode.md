# 選択可能な実装 · 未改変プログラムの任意設定でだけ実行される機能の請求項を評価する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[選択可能な実装 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L237-L239)

同梱された二つの処理方式のうち片方を選んだときだけ請求項の全要素を使うと仮定する。すべての利用で必須の機能と限ると結論が変わる。

## Test case

An unmodified encoder includes two selectable formats. Only executing format B is assumed to practise claim P. D owns and controls P. No change to the source is needed.

**1.4**  Test the particular act and subject matter supplied under §8.1. Do not silently insert a requirement that every permitted configuration practise P. Section 8.3 still limits the grant to described acts.

**1.8 trial**  Run §2.3(a) for B with the built-in implementation. A default run of A does not practise P on these facts. The existence of A alone does not answer the question for B.

**Countercheck**  Replace B with a new plug-in that supplies the whole claimed feature. The same user setting is weak evidence of causation. Identify the subject matter supplied by the Work again.

**再読の条件**　既定設定、同梱機能の有効化、後付けプラグインへの差し替えで、行為と原因を別々に記録する。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 4 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L388-L395) | `those acts would infringe` | `af259dab9254a5ea` |
| [1.4 §8.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L407-L409) | `only as to the acts` | `93f0bb36831bca3d` |
| [1.8 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156-L181) | `such an act would infringe` | `4177b13fea8b0c3a` |
| [1.8 §1.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L67-L77) | `controls` | `83be19fea887d48c` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
