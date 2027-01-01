# 1.8 試案 §10.6　指名された後任が辞退した場合の新版発行権限を明らかにする

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §10.6](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L612-L614) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

後任の指名だけがあり、その人が辞退したとき、管理者の例外によって新版を出せる人が明確でない。

新規基準1・管理者の交代と既存版の利用。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L612-L614)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> or, following assignment, the role's last assignee from the role's holder.

この範囲だけを次の文言に替える。

> until another person accepts assignment from the current Steward. Each such acceptance makes that person the Steward.

区切り線より下を空白で数えると、置換部分は 11 語から 17 語（+6）。単独で採用すると本文は 5,255 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 現任者が譲渡を申し出て候補者が辞退した。現任者が管理者に残る。
- 最初の候補者が受諾した後、元の管理者が別の人を指名する。二度目の指名者は既に管理者ではない。

## 採否の判断

後任による新版発行の確認に受諾の事実が必要になる。§10.3 が許す既存版の適用には影響を与えない。

当事者の合意で交代を決める場合の §10.5(c) 用の候補。法定の包括承継を含めるなら、それを別に扱うまで保留する。
