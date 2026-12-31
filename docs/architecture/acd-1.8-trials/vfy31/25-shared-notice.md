# 通知例の一人分の空欄と共同の通知を区別する

ACD 1.8 試案の検討用。未採択・未適用。[新規基準1・別の献呈者による再利用](https://opensource.org/licenses/review-process) と [§10.1 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L507) を照合する。

各自の部分を献呈する3人が一つの配布物に連名で同じ通知を置く。§10.1 の例は一人分の名前と日付なので、各自が本文を編集しなければ使えないと読まれ得る。

## 25. VFY31 —— 10.1 の置換候補

- 前 *"To apply this Dedication, place with the material a notice"* → 後 *"To apply this Dedication, alone or jointly, place with the material a notice"*

一つの通知を共有できることを例示の外で示し、権限と対象は人ごとに §1.3 と §10.2 で確認する。

**反例で確かめる点**

同じ一枚でも、三人が自分の部分について置いた場合と、一人が他の二人に無断で署名を足した場合を比較する。一人の無権限で全員の行為を消さない。

**採否と受け手への影響**

採用は保留。通知例の単数は §1.12 でも処理できる。空欄を増やしたり、他の人の実名や一斉署名を必須にしたりしない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第25節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §10.1 のみ。55 条の番号・順序を維持。本文 5,249 → 5,252 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
