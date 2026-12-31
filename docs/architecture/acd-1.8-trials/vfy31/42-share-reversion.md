# 共同保有者を判定する時点を放棄の効力発生に合わせる

ACD 1.8 試案の検討用。未採択・未適用。[放棄と共同保有者の持分](https://opensource.org/licenses/review-process) と [§2.1 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L129) を照合する。

A の放棄が B への帰属を招くため例外が適用される間に、B が C に持分の半分を譲る。every other co-owner は適用時点の顔ぶれか、例外を解除する時点の顔ぶれか。

## 42. VFY31 —— 2.1 の置換候補

- 前 *"A co-owner's share is excepted if surrender would pass it to another co-owner, but only until every other co-owner of that right has applied this Dedication to its share or is bound by it under Section 7.2."* → 後 *"A co-owner's share is excepted if surrender would pass it to another co-owner. The exception ends at the first instant when every other co-owner at that instant has applied this Dedication to its share or is bound by it under Section 7.2."*

解除時の共同保有者を対象にする案。過去の持分保有者を追い続ける読みを除く。§7.2 ですでに拘束される人と未拘束の新規保有者を分ける。

**反例で確かめる点**

B が完全に退出した後、C だけが献呈した場合と、B が半分を残す場合を比べる。前者では退出者の同意を待たず、後者では B の残余持分を検討する。

**採否と受け手への影響**

採用寄りだが、持分変更そのものが解除を引き延ばす危険を残す。放棄を待つ間も §2.2 の独立した許諾の成否を検討する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第42節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §2.1 のみ。55 条の番号・順序を維持。本文 5,249 → 5,254 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
