# 二役を担う販売者が免責を主張できる立場を絞る

ACD 1.8 試案の検討用。未採択・未適用。[新規基準2・献呈者の構造的優遇](https://opensource.org/licenses/review-process) と [§8.2 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L467) を照合する。

販売者が文書の一節だけを献呈し、別人のアプリの導入支援も売る。§8.2 の the Dedicator を肩書だけで読むと、有償の導入作業で生じた損失にも広い免責を主張できる。

## 26. VFY31 —— 8.2 の置換候補

- 前 *"THE DEDICATOR IS NOT LIABLE, ON ANY LEGAL THEORY"* → 後 *"THE DEDICATOR, IN THAT CAPACITY, IS NOT LIABLE ON ANY LEGAL THEORY"*

免責をその人の献呈者としての行為に結び付ける。独立して引き受けた業務について同じ事業者が自動的に保護されるかを問い直す。

**反例で確かめる点**

同じ原因でシステムが止まったとする。無償で公開したコードの欠陥だけを問う請求と、導入契約の明示的な復旧約束を破ったことへの請求を分ける。

**採否と受け手への影響**

実質変更なので法的レビューまで保留。複数の立場を分離しにくい小規模な献呈者は防御費用が増え得る。§8.2(a)〜(c) の例外を狭めない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第26節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §8.2 のみ。55 条の番号・順序を維持。本文 5,249 → 5,252 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
