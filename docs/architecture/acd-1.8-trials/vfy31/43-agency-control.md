# 撤回権限を単独で行使できない場合の協力案を示す

ACD 1.8 試案の検討用。未採択・未適用。[留保撤回と代理権](https://opensource.org/licenses/review-process) と [§3.1 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252) を照合する。

データ採掘の留保の変更には権利者二人の署名が要る。A は自己のために署名できるが B の同意なしには撤回を完了できない。§3.1 にある power は A の署名だけにも及ぶか。

## 43. VFY31 —— 3.1 の置換候補

- 前 *"The Dedicator withdraws any Reservation in respect of the Work"* → 後 *"Where withdrawal requires joint action, the Dedicator will do its own part except as another person's representative. The Dedicator withdraws any Reservation in respect of the Work"*

自己の資格で可能な行為だけを行う候補を比べる。他者を代理するだけの権限を使わせず、他者の署名取得の成功は約束させない。

**反例で確かめる点**

B が同意して A の署名だけ残った場合と、B が拒否している場合を比べる。後者で A の意思表示だけで B の留保も消えるとは読まない。

**採否と受け手への影響**

要検討。自己の権利で撤回に参加する費用は増える。共同権利者の立場を侵害し得る手続なら、協力の範囲が明確になるまで採らない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第43節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §3.1 のみ。55 条の番号・順序を維持。本文 5,249 → 5,266 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
