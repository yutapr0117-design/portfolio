# 1.8 試案 §1.3　一人の適用が無効でも別人の権限の不足を補わない

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §1.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

別人の行為に影響しないという広い表現は、共同の処分権限が必要な場合にも単独で全体を許諾できるという誤解を招く。

新規基準1・複数の適用者における独立性。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40-L45)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> Failure of one Dedicator's act does not affect another's.

この範囲だけを次の文言に替える。

> Failure of one Dedicator's act does not invalidate another's or supply any missing authority.

区切り線より下を空白で数えると、置換部分は 9 語から 14 語（+5）。単独で採用すると本文は 5,254 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 独立に書いた二つのモジュールの片方で代理権が欠けても、他方の適用はその理由だけで無効にならない。
- 共同行使が必要な一つの権利では、足りない同意を有効な署名の数で補えない。

## 採否の判断

失敗の影響を無効化と権限補充に絞るので、事実上の利用困難が残ることも見える。

他方の有効性を法令にかかわらず保証する読みが残るなら、独立性の対象を本文上の効果にさらに絞る。
