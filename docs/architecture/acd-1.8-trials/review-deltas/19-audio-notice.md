# OSD 10 · 音声で伝えた適用通知と受領者が特定の再生手段を使う義務を区別する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 10 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L143-L159)

音声教材に付属するソースコードを口頭で名指した場合、適用の証拠と特定の端末で音声を聞く義務を混同しやすい。

## Test case

A course ships code and an audio track naming the files and licence version. A recipient extracts only the code using a device without audio. Assume the speaker had authority.

**1.4**  Sections 16.1 and 16.2 concern applying the instrument. Section 2.3 permits holding a permission without knowledge. Whether an audio reference actually accompanied these files remains a fact to establish.

**1.8 trial**  Section 10.1 requires identification and version or a qualifying identifier. Test the link to the released files under §10.2. Playback by each recipient is absent from the conditions in §4.2.

**Countercheck**  Remove the version from the recording and all identifiers from the package. This weakens the evidence of application even if every recipient listens. A text transcript could improve proof without compelling playback.

**再読の条件**　通知が同梱されている事実、その対象と版の特定、受領者の再生行為を別々に評価できること。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 6 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §16.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L635-L646) | `place a notice` | `898d0a3ac8b8409e` |
| [1.4 §16.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L648-L661) | `by name and version` | `82f491615ac5b656` |
| [1.4 §2.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L149-L152) | `need not know` | `8b30d6821eeca5f8` |
| [1.8 §10.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L524) | `states its version` | `aa602ebd0491bb33` |
| [1.8 §10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558) | `makes the material available` | `7134819c424e633f` |
| [1.8 §4.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) | `need not know` | `df739e64cf886e7a` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
