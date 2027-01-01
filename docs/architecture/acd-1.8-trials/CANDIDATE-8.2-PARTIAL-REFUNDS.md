# 1.8 試案 §8.2　禁止された利用料の返還と損害賠償の制限を区別する

OpenAI Codex（ChatGPT） · AI-generated。未採決の改稿候補。法的レビューおよび独立した反例評価は未実施。

[1.8 試案 §8.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L482-L483) · [OSI 新規審査基準](https://opensource.org/licenses/review-process) · [候補の採否手順](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/README.md)

## 問題と判断基準

不当な利用料を受け取った後に徴収をやめても履行命令だけで過去の支払いが返るかは明確でない。

新規基準2・違反して受領した金銭を保持できるか。

## 英文の置換案

[基準の英文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L482-L483)の改行と連続空白をまとめると、次の箇所は本文中に一度だけ現れる。

> Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication.

この範囲だけを次の文言に替える。

> Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication or to return a payment collected in breach of one.

区切り線より下を空白で数えると、置換部分は 16 語から 26 語（+10）。単独で採用すると本文は 5,259 語。基準は 5,249 語、上限は 5,644 語。

## 境界となる二例

- §5.1 に違反する利用料を受領したと仮定する。現地法上の返還命令があるなら §8.2 を理由に制限しない。
- 合意した媒体代を §5.4(c) の範囲で受領した場合、この文から返金を請求できない。

## 採否の判断

別の素材の献呈者でもある受領者は返還を求められる範囲が広がり得る。新たな返金請求権の創設は意図しない。

§8.2(c) で外れる責任と重なり得る。損害の範囲に返還を含める実質的な疑義が残る場合に限り採る。
