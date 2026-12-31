# 何も受領しない遠隔操作で受益者の範囲を試す

ACD 1.8 試案の検討用。未採択・未適用。[遠隔実行と約束の受益者](https://opensource.org/licenses/review-process) と [§7.4 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435) を照合する。

利用者が遠隔で制御プログラムを実行し、弁が開くだけで、データもコピーも受け取らない。§1.4 の You には含まれても、§7.4 の receiving または obtaining を満たすかは残る。

## 50. VFY31 —— 7.4 の置換候補

- 前 *"Anyone receiving Covered Material or obtaining, directly or indirectly, anything made by an act described in Section 2.3"* → 後 *"Anyone at whose request the Work is run, anyone receiving Covered Material, and anyone obtaining, directly or indirectly, anything made by an act described in Section 2.3"*

遠隔での実行を依頼した人を受益者に加える案を、何かを取得した者に限定する原文と比較する。サービス提供そのものを請求する権利は作らない。

**反例で確かめる点**

同じ操作の後に結果ログを渡す場合と、物理的な動作だけで終わる場合で確認する。周囲にいた通行人や、単に便利になった第三者は依頼者に含めない。

**採否と受け手への影響**

保留。受領を伴わない人の救済は増える一方、サービス契約だけの顧客へ全ての約束を広げる費用がある。§5.5 のサービス例外と §8.1 の保守義務の不存在は維持する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第50節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §7.4 のみ。55 条の番号・順序を維持。本文 5,249 → 5,258 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
