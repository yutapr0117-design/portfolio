# 1.8 試案 §5.1　仲介者に指図して課す追加条件にも同じ約束を及ぼす

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §5.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

条件を直接課す人だけに着目すると、適用者の指図で配布を代行する業者が独自の同意欄を設けた場合の責任が不明になる。

OSD 7・仲介者経由での追加合意。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304-L308)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> The Dedicator covenants not to impose, by contract

この範囲だけを次の文言に替える。

> The Dedicator covenants not to impose, directly or through anyone acting on its instructions, by contract

区切り線より下を空白で数えると、置換部分は 8 語から 16 語（+8）。単独で採用すると本文は 5,257 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 適用者が配布代行業者に指示し、実行前の月次報告を全員に約束させる。
- 指図を受けていない独立の再配布者が自社サポートに別契約を用意しても、自動的に適用者の行為としない。

## 採否の判断

指図の事実の立証が必要になる。受領者に全配布先の監督を求める読みは避ける。

責任の主体は適用者のまま、独立した再配布者への義務を創設しないと読める場合に採る。
