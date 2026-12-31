# 後継法への参照とライセンスの新条件を切り分ける

ACD 1.8 試案の検討用。未採択・未適用。[新規基準8・完結した本文](https://opensource.org/licenses/review-process) と [§1.12 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114) を照合する。

§1.10 は特定の法令を例示し、§1.12 は改正後の法も含める。後継法が新たな留保表示の制度や届出を作ったとき、その手続が §4.2 にない利用条件として自動で取り込まれるか。

## 32. VFY31 —— 1.12 の置換候補

- 前 *"Laws include their amended and replacement versions."* → 後 *"Laws include their amended and replacement versions. A change in law does not of itself add a condition under this Dedication."*

法律の参照が更新されても、それだけで献呈文上の条件は増えないと明記する。留保の定義が新しい方法にも及ぶ余地を残す。

**反例で確かめる点**

法が新しい留保方法を任意で用意する場合と、利用者に独立の届出を直接課す場合を区別する。後者で許諾文を引用するだけでは届出を免れない。

**採否と受け手への影響**

原文維持も有力。§4.1 の一般則で足りるなら重複する。法律上の義務を無効に見せないよう under this Dedication の限定を残す。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第32節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §1.12 のみ。55 条の番号・順序を維持。本文 5,249 → 5,263 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
