# 1.8 試案 §10.5　単語を保ったまま順序を変える機械可読化を再符号化から外す

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §10.5](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L605-L605) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

節をキーに分けて文字列順に並べると各単語を保存しても本文の順序が崩れる。復号前の見た目と読み出し後の内容も異なる。

新規基準8・構造化した本文の同一性。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L605-L605)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> a re-encoding identified as such and leaving the words unchanged;

この範囲だけを次の文言に替える。

> a re-encoding identified as such that preserves the words and their order when decoded;

区切り線より下を空白で数えると、置換部分は 10 語から 14 語（+4）。単独で採用すると本文は 5,253 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 節番号をキーにしても復号すると元の語順を再現する。再符号化の表示を付けて扱える。
- 否定語を次の許諾文に移し単語の集合だけを同一に保つ。復号した語順が違うため例外に頼れない。

## 採否の判断

受領者は読みやすさのため順序を入れ替えた一覧を再符号化として配布できる読みを失う。

§10.5 の改行・字下げ・マークアップの変更は維持する。復号時に原文を回復できる形式を保護する必要があるなら採る。
