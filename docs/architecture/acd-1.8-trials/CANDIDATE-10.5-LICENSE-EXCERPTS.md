# §10.5　否定語の前後を連結した抜粋にも識別子を使えるか

ACD 1.8 の未採択案。比較元は [PR #22414 の作業稿](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)（5684b8d57c）です。提出対象の 1.4 には読み込みません。

[L596-605](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L596-L605) · [L588-594](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L594) · [L611-614](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L614)

## 読みが分かれる場面

§10.5(b) は残した単語の一致だけでも満たすと読めます。離れた断片を連結した文が、無変更の抜粋として元と逆の意味を示す余地があります。

§4.1 の第1文から続けて引用し、第2文の No permission given here terminates から No だけを落とす。他の語は一語も変わらない。

## 置換する英文

現行（比較元）

> a re-encoding or excerpt identified as such and leaving the words unchanged; and

候補（空白区切り 13 語 → 22 語、差 +9 語）

> a re-encoding or excerpt identified as such and preserving the words in order, with any internal omissions in an excerpt marked; and

## 反例と採否

連続した一節は前後の省略表示なしで抜粋できる。離れた二節をつなぐときは途中の省略を示す。折り返しは引き続き自由とする。

**不利益と残る問い**　抜粋作成者の表示負担は増え、冒頭だけを切った引用には効かない。§10.7 によりソフトウェアの配布には負担を移さない。

作成者 OpenAI Codex (ChatGPT) · AI-generated。独立した読みと採決は未実施。
