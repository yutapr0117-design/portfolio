# 強制された援助についてのみ損害賠償の例外を絞る

ACD 1.8 試案の検討用。未採択・未適用。[命令に従った援助と自主的な援助](https://opensource.org/licenses/review-process) と [§8.2 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L467) を照合する。

第三者の請求を助ける資料を命令どおり提出し、任意で相手の主張を補う分析を追加した。提出が一度でも強制なら、回答全体を as the law requires で処理するおそれがある。

## 45. VFY31 —— 8.2 の置換候補

- 前 *"other than as the law requires, authorising or assisting another person"* → 後 *"except to the extent required by law, authorising or assisting another person"*

例外を強制された範囲にだけ結び付ける。任意部分の違反や損害額を当然には認定しない。

**反例で確かめる点**

命令が生の数値だけを要求する場合と評価意見まで要求する場合で、同じ書面のどの部分について §8.2(c) の例外が残るかを比較する。

**採否と受け手への影響**

採用寄り。任意の援助部分を分けて立証する負担は残る。§2.5 が禁じる行為自体と §8.2 の責任制限を混ぜず、命令への応答を拒むよう求めない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第45節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §8.2 のみ。55 条の番号・順序を維持。本文 5,249 → 5,250 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
