# 識別子の衝突 · 改変文書の識別子でハイフンと数字の間に別の字がある場合を判定する

内部検討用。1.4 が提出資料の対象、1.8 は作業中の試案。[識別子の衝突 の現行説明](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.0.submission.md#L282-L288)

「後に数字がある」が直後を指すのか、識別子のどこかに後続する数字でも足りるのかで、改変文書の名前の扱いが変わる。

## Test case

A non-steward distributes a modified licence document under an unrelated title. Compare the identifiers X-ACD-2 and X-ACD-X2. Neither contains the long identifier.

**1.4**  Section 16.4 puts a case qualifier between the quoted prefix and the digit test. It concerns a distributed modified document.

**1.8 trial**  Section 10.5 has a separate long-name test. The candidate makes adjacency decisive for the short prefix. This favours predictability over a broader resemblance test.

**Countercheck**  Use X-ACD-2 solely as a program name. Section 10.7 isolates the document rule. No inference about trademark clearance follows.

## 文言候補（未採決）

§10.5 の該当箇所だけを仮置換。変更を採らない場合は上の反例を開示に残す。

- 現行試案　`or an identifier containing "ACD-" followed by a digit`
- 候補　`or an identifier containing "ACD-" immediately followed by a digit`

既存の読みを狭める場合、ACD-X1 のような紛らわしい表示が許されるリスクが残る。通常の作品名・パッケージ名への制限は増やさない。

区切り線以下の空白区切りは 5249 語から 5250 語（+1）。他の候補との合算前。

**再読の条件**　X-ACD-2、X-ACD-X2、文字列を含むだけのプログラム名を分け、全名を含む場合も別に扱う。

<!-- evidence cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e 4 -->

| 検討した条 | 照合する語句 | 条全体の照合値¹ |
|---|---|---|
| [1.4 §16.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L669-L689) | `followed by a digit` | `31ef441fe55aab6e` |
| [1.4 §16.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L696-L698) | `as a document` | `b7b389e307893ada` |
| [1.8 §10.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L594-L610) | `followed by a digit` | `62607a5a6c84f0c8` |
| [1.8 §10.7](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L616-L619) | `as a document` | `4c4f64365f151f7d` |

¹ 条番号を含み空白を一つに揃えた UTF-8 の SHA-256 先頭16桁。引用の周囲が変わったときに読み直すための目印。法的評価や独立レビューを示さない。

OpenAI Codex（ChatGPT） · AI-generated
