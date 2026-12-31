# 登録された各意匠を別々に請求項へ対応させる

ACD 1.8 試案の検討用。未採択・未適用。[登録意匠の許諾単位](https://opensource.org/licenses/review-process) と [§1.12 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L114) を照合する。

一件の登録で異なる画面部品を二つ保護する場合を仮定する。the design と単数で置くと、§2.3 の判断を登録全体で行い、未使用の部品の意匠まで含める読みが生じる。

## 41. VFY31 —— 1.12 の置換候補

- 前 *"the design that a registered design protects is its claim"* → 後 *"each distinct design protected by a registered design right counts as a separate claim"*

個々の保護対象を一つの claim と扱う候補を試す。登録番号や出願書類の数を判断単位に使わない。

**反例で確かめる点**

同じ画面を一つの意匠の別角度から示した二図と、独立に保護される二意匠とを区別する。図面を二つにしただけで許諾単位が増えないかを確認する。

**採否と受け手への影響**

法的レビューまで保留。何が独立に保護されるかを現地法で特定できなければ、機械的に登録を分割すると受領者の予見可能性が下がる。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第41節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §1.12 のみ。55 条の番号・順序を維持。本文 5,249 → 5,253 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
