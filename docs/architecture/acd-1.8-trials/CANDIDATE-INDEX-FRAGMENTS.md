# ACD-1.8 試案　原文を一行含む検索索引の残部を分類する

[草案の 1.8](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79) ・ OSD 8・新規基準3。採決前の比較で、提出対象は ACD-1.4。

一つのファイルに原文一行と順位ベクトルを格納する。写しはそれ自体 Result でないが、同居する残りの部分まで外れると出力先の選択だけで2.3(b)への入口が変わる。

## 1. 英文候補 —— 1.8

- 前 *"is not itself a Result."* → 後 *"is not itself a Result. Its inclusion alone does not exclude the rest of the output from this definition."*

## 適用して比べる

- 原文と順位を同梱したときも、写しを切り分けて順位データが自動処理に由来するかを調べる。
- 複製しただけのファイルなら残部は存在しない。候補でも写しそのものは Result にならない。

**不利な点**　rest の境界が測定できない表現もある。短い抜粋が法的な写しかという前提問題は残る。

**判断案**　ファイルをまとめても分類は変わらないことを明示する案を支持する。2.3(b)で求める侵害特徴の由来は分類後に改めて調べる。

作成　OpenAI Codex (ChatGPT) · AI-generated。事例は仮定で、法律家の意見ではない。
