# OSD 2 · ソースを入手できても製品の機能選択表を編集できない配布を検討する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 2 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L62-L79)

同じソースツリーから機能の違う製品を出す場合、生成済み定数だけが公開され、実際に編集している機能選択表が抜けることがある。

## Test case

Two releases share a code tree. Developers edit a feature matrix to produce the constants that enable an offline decoder. The download contains the generator and constants but omits that matrix.

**1.4**  Permission to modify source and object forms does not demonstrate delivery of the form developers edit. For this release, identify the matrix and how the public gets it.

**1.8 trial**  Section 2.2 names source and object code. Sections 4.2 and 8.1 still leave a gap between permission and continued availability. Record the release, the actual authoring input, its location and the cost of obtaining it.

**Countercheck**  If developers edit the constants directly and the matrix is a generated report, the same missing file has a different significance. A demand for build signing keys does not follow from this test.

**再読の条件**　編集の原本と単なる再生成物を入れ替えても同じ判定になる説明を避ける。署名用の秘密情報はこの検討に含めない。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232) | `in source form` | `5f758734dafdbc01` |
| [1.4 §10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L475-L478) | `make source available` | `6b4c6734d51ed4be` |
| [1.8 §2.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142-L154) | `including source and object code` | `d1a9d05d5cdeebdb` |
| [1.8 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | `disclose source` | `df739e64cf886e7a` |
| [1.8 §8.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L456-L465) | `keep available the Work` | `9869f73adf747226` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
