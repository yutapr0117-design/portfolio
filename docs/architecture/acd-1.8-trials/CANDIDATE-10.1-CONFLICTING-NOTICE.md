# 1.8 試案 §10.1　同じ通知で版名と識別子が衝突したときに識別子だけを自動採用しない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §10.1](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L510) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

通知文の版名を旧版のまま残し識別子欄だけ更新した場合、一つの通知から違う適用結果が導かれる。

新規基準5・相反する適用表示。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507-L510)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> for example:

この範囲だけを次の文言に替える。

> for example as shown below. Where a single notice gives irreconcilable versions for the same material, neither reference by itself resolves the conflict. An express choice among versions is no such conflict.

区切り線より下を空白で数えると、置換部分は 2 語から 32 語（+30）。単独で採用すると本文は 5,279 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 同じ範囲に旧版名と新しい識別子が並ぶ場合、識別子だけで 1.8 の成立を断定しない。
- 別々の範囲を示した通知や版の選択を明示した場合には両立する。

## 採否の判断

受領者が意図的な選択肢を失うおそれがあるので明示した選択を残す。誤記訂正を遡及させる根拠にはならない。

§10.2 の限定通知の優先とは分ける。短縮経路と名称経路で結論が揃うことを別の読み手が確認するまでは保留する。
