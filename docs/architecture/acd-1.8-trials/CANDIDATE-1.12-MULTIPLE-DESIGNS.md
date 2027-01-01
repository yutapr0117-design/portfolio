# 1.8 試案 §1.12　一つの登録が複数の意匠を含む場合の判定単位を明記する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §1.12](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L115-L118) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

登録番号を一つの請求項として処理すると、公開された部品の意匠と別の部品の意匠について §2.3 の検討が一括になり得る。

新規基準3・登録単位と実施対象の区別。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L115-L118)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> the design that a registered design protects is its claim

この範囲だけを次の文言に替える。

> each design protected by a registration counts separately as a claim

区切り線より下を空白で数えると、置換部分は 10 語から 11 語（+1）。単独で採用すると本文は 5,250 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 一登録で蓋と取手が別個の意匠として保護される想定では、各意匠について実施と対象を調べる。
- 一つの意匠を示す正面図と側面図を独立の権利に分解しない。

## 採否の判断

保護の単位を知るために登録資料を読む負担が増える。意匠権の成立範囲は適用法による。

同一意匠の図面を分けずに複数意匠の一括許諾を回避できる場合だけ採る。
