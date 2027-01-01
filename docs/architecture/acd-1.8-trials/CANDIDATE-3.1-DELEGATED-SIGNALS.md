# 1.8 試案 §3.1　本人と代理人を兼ねる場合に一括の学習留保から撤回できる範囲を明記する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §3.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L256-L259) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

一つの機械可読な留保に配信会社自身の権利と委託者の権利が含まれる。solely の基準を信号全体に置くと委託者の意思まで変えたように見える。

新規基準3・代理権と本人の留保が同じ信号で表される場合。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L256-L259)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> otherwise than solely as another person's representative,

この範囲だけを次の文言に替える。

> in its own right, even if it also acts for another person,

区切り線より下を空白で数えると、置換部分は 7 語から 12 語（+5）。単独で採用すると本文は 5,254 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 配信会社が取り下げられる自己の権利に対応する部分は別人の代理もしていることを理由に残さない。
- 委託者にだけ属する権利を代理する部分は同じヘッダーに記載しても自動撤回しない。

## 採否の判断

受領者は信号全部を無視できるという広い読みを失う。委託者の権利には別の根拠が必要になる。

§6.1 の第三者の権利と整合させ、§3.1 末尾の献呈者自身が依拠しない表明を保つ。本人としての撤回権が狭まるなら現行を残す。
