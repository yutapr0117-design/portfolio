# 1.8 試案 §4.3　配布物から単独で取り出した部品にも原許諾が残ると明記する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §4.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

集合体の頒布時に異なる条件を認める文が、取り出した部品を単独で再配布する場合にも原許諾を保つかを直接答えていない。

OSD 8・特定の製品から取り出した後の権利。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> Those terms govern what You give and do not narrow what the Dedicator gives.

この範囲だけを次の文言に替える。

> Those terms govern what You give and do not narrow what the Dedicator gives, even after extraction from the collection.

区切り線より下を空白で数えると、置換部分は 14 語から 20 語（+6）。単独で採用すると本文は 5,255 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 統合製品の媒体から独立のライブラリだけを取り出し、元の許諾に基づいて再配布する。
- 抽出時に同時に取り込んだ他社製の拡張モジュールまで許諾されたことにはならない。

## 採否の判断

集合体だけを明示すると翻案物の一部を取り出した場合に反対解釈の危険がある。

§1.3 の対象認定を変えず、翻案物から取り出した原部分にも同じ結論を保てるなら採る。
