# OSD 8 · 分割配布で失われたファイル名が適用範囲の立証に与える影響を示す

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[OSD 8 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission-osd.md#L112-L127)

元のアーカイブにはファイル名で適用範囲を指定した通知がある。単体配布時の改名で対応が見えなくなると、元の製品への組込みが必要だと誤解される。

## Test case

The original notice identifies tools/inspect.c by filename. A packager extracts it as verify.c, leaving the notice in the archived release. Compare the actual contents to the archived file.

**1.4**  Section 16.2 permits identification by file name. Section 2.1 reaches separable parts. The recipient need not retain the original path to exercise a permission.

**1.8 trial**  Read the original scope at application under §10.2. The direct licence under §2.4 does not depend on who supplied the extracted copy. Matching release and content can establish provenance without imposing a new recipient duty.

**Countercheck**  Restore the old filename but substitute an independently supplied implementation. Name equality alone no longer establishes the original grant. No patent combination is assumed in this example.

**再読の条件**　同一のバイト列を改名した場合と、同じ名前で別の実装に差し替えた場合の証拠を分ける。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 5 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §16.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L648-L661) | `by a file name` | `82f491615ac5b656` |
| [1.4 §2.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L140-L141) | `separable` | `b246bf6b929a4c19` |
| [1.8 §10.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L526-L558) | `by a filename` | `7134819c424e633f` |
| [1.8 §2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190) | `whoever supplied` | `1591a47ed9391045` |
| [1.8 §1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) | `separable part` | `887078f978a543a9` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
