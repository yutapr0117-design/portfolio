# 1.8 試案 §9.3　旧版の翻訳を新版に同梱した場合の優先本文を特定する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §9.3](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L502-L503) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

言語差だけに着目すると、通知が新版を指定しても同梱された旧版訳から古い条項を取り込む余地がある。

新規基準8・完全な本文と版の一致。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L502-L503)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> This English text prevails over translations.

この範囲だけを次の文言に替える。

> The English text of the version applied prevails over translations of that version. A translation of another version cannot change the version applied.

区切り線より下を空白で数えると、置換部分は 6 語から 23 語（+17）。単独で採用すると本文は 5,266 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- 対象版を明記した通知の横に旧版訳が残っても、古い条件を新しい英語本文に読み込まない。
- 適用通知の版が不明なら、手元の訳文や最新の英語版を自動採用しない。

## 採否の判断

受領者は旧版訳にある有利な語に依拠する読みを失い得る。誤訳を信頼した人の法的救済は決めない。

§10.2 で適用版を確かめた後で使う。§10.5(a) の翻訳の表示要件は維持する。語数の制約が強い場合は第一文だけ採る。
