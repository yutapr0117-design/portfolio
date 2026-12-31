# 非特許請求の支配を行為ごとに判定する案を比べる

ACD 1.8 試案の検討用。未採択・未適用。[別の根拠による請求と支配の時点](https://opensource.org/licenses/review-process) と [§2.5 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192) を照合する。

一時的に他者の請求を支配できた献呈者が、期間中に提訴を指図して期間後も助言する。§2.5(d) が holds or controls と現在形で書かれているため、支配が切れた日から援助が可能になるか。

## 49. VFY31 —— 2.5 の置換候補

- 前 *"a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."* → 後 *"a claim that the Dedicator holds or controls when asserting, exercising, authorising or assisting, or that another person holds through the Dedicator."*

各行為時に請求の保有・支配を確認する案と、過去に一度でも支配した請求に永久に及ぼす案を対比する。

**反例で確かめる点**

指図時には支配があり、助言時には独立の第三者だけが請求を保有する。後から支配を失っても過去の違反を消さない。第三者が献呈者を通じて保有するなら後半の経路を再検討する。

**採否と受け手への影響**

受け手が支配終了後の援助に対する保護を失うおそれがあるため保留。権利売却時の §7.5 と、もとから独立の第三者が持つ請求を区別する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第49節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §2.5 のみ。55 条の番号・順序を維持。本文 5,249 → 5,255 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
