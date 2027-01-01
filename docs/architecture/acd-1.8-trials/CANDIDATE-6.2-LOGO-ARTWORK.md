# 1.8 試案 §6.2　ロゴを構成する図案の著作権まで商標の除外に入れない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §6.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385) · [Open Source Definition](https://opensource.org/osd) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

ロゴの一切の権利を与えないと読むと、パッケージに含むアイコンを使う画面の改変権限と §6.5 の関係が曖昧になる。

OSD 3・図案がソフトウェアの構成要素でもある場合。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> This Dedication grants no right in a trademark, trade name, logo, or personal name.

この範囲だけを次の文言に替える。

> This Dedication grants no trademark or naming rights. Copyright in logo artwork remains subject to Sections 1.6 and 2.

区切り線より下を空白で数えると、置換部分は 14 語から 19 語（+5）。単独で採用すると本文は 5,254 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 適用者自身の権利がある図案が対象のファイルに含まれていれば、画像形式の変換について §2 を検討する。
- 競合製品が同じ図案を商品出所の表示に使えるという商標の許可までは生じない。

## 採否の判断

図案の著作権を留保したい人には明示的な対象の切り分けが必要になる。

図案を無条件に対象へ取り込む効果がないことと §5.4(a) の出所表示の扱いが保たれることを確認して採る。
