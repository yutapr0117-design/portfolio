# 献呈者ごとに Work の対象範囲を一文で確定する

ACD 1.8 試案の検討用。未採択・未適用。[権利の出所と共同献呈](https://opensource.org/licenses/review-process) と [§1.3 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L40) を照合する。

同じファイルで、A は本体、B は追加した表だけを献呈した。両者の権利を足し合わせた全体を一人の Work と扱うと、B の特許判断に A の追加部分まで入り得る。

## 39. VFY31 —— 1.3 の置換候補

- 前 *"For each Dedicator the Work is the material to which that person has applied it."* → 後 *"Each Dedicator's Work is the material to which that person applied this Dedication."*

各人に属する対象を文の主語にして、権限のある代理を介した場合も同じ person を基準にする。各人の行為の独立性は後続文に残す。

**反例で確かめる点**

B が後日、本体にも自分の権利を得たとする。追加した表に限った通知のままで、本体も B の Work になるか。§1.6 の後発取得が動く前に、どこに適用したかを固定する。

**採否と受け手への影響**

短縮候補。所有物と取り違える所有格を避けたい場合は原文を保つ。通知が指していない素材へ後発取得だけで射程を広げない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第39節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §1.3 のみ。55 条の番号・順序を維持。本文 5,249 → 5,247 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
