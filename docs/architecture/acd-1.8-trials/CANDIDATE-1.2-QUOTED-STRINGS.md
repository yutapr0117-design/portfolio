# 1.8 試案 §1.2　条文を引用したプログラムから周囲のコードまで除外しない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §1.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

ライセンス識別プログラムは判定データに条文を持つ。文書の除外をファイル単位で読むと、実装自体の改変に影響する。

OSD 3・改変できるプログラムの範囲。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L36-L38)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> but excluding this Dedication's text.

この範囲だけを次の文言に替える。

> but excluding this Dedication as a document. A quotation in program data does not exclude the surrounding code or data structure from the Work.

区切り線より下を空白で数えると、置換部分は 5 語から 24 語（+19）。単独で採用すると本文は 5,268 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 一文を照合する関数や周囲の索引を変更して配布しても §10.5 の文書規則に入れない。
- ライセンス全文をヘルプとして同梱し、その文書を改稿して配る場面では名称規則が残る。

## 採否の判断

受領者は引用自体も常に Work であるという読みを失い得る。引用の利用根拠は文書の許可も含めて確認する。

§10.7 が文書の扱いを Work の条件から外すため、両者が同じファイルにある場合の境界だけを補う。文書全体の再配布の自由を狭める反例があれば §10.7 側で扱う。
