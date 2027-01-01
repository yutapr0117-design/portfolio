# 1.8 試案 §5.4　改良コードの提供を複製の現物払いとして求められるか

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §5.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L341-L343) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

将来の修正コードを媒体代の代わりに引き渡すよう求める例で、payment に物々交換も含むと §5.1 の制限が空洞化する。

OSD 1・売買と現物による追加義務の境界。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L341-L343)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> a payment You agreed to make for a copy that the Dedicator provides or for a service of the Dedicator, in either case not for permission to use the Work;

この範囲だけを次の文言に替える。

> a monetary payment You agreed to make for a copy that the Dedicator provides or for a service of the Dedicator, in either case not for permission to use the Work;

区切り線より下を空白で数えると、置換部分は 30 語から 31 語（+1）。単独で採用すると本文は 5,250 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 媒体一枚に合意した金額を払う場合は、利用許可自体の対価でなければ例外に残る。
- 将来のパッチを現物払いにする義務は §5.4(c) だけから正当化できない。寄与の条件なら §5.4(d) も確認する。

## 採否の判断

受領者は物々交換で複製を調達する選択肢が狭まり得る。

金銭に限る方針を選ぶ場合の実質変更として採決する。現物取引を保つなら採らず、変更の提供を求める場合だけに限定する。
