# 1.8 試案 §1.11　一括投稿のボットだけに表示された特許通知を人への提示と扱わない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §1.11](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L101-L105) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

投稿前の表示先が機械の場合、特許許諾を含む通知を受け取る本人と実際に送る処理が一致しない。

新規基準6・自動投稿での事前通知の実行可能性。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L101-L105)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states

この範囲だけを次の文言に替える。

> with a notice shown by the submission channel to the submitting person before that person sends the material or authorises its automated submission, stating

区切り線より下を空白で数えると、置換部分は 20 語から 24 語（+4）。単独で採用すると本文は 5,253 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 担当者が対象リポジトリの通知を読める画面で一括送信を承認し、同じ通知の下でボットが送る。
- 送信完了後の応答だけに通知があり、担当者の承認前には示されなかった。

## 採否の判断

継続的な自動同期で、初回の承認後に通知が変わった場合の再確認が課題になる。

人の事前確認を機械が送信する全件ごとのクリック義務に変えず、通知変更時の扱いが説明できる場合に採る。
