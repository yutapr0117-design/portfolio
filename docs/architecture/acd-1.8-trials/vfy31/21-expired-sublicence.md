# 期限付き再許諾と直接許諾の満了日を切り分ける

ACD 1.8 試案の検討用。未採択・未適用。[OSD 7・追加契約の不要性](https://opensource.org/osd) と [§2.4 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183) を照合する。

鏡像配布者が原作と自作の拡張をまとめて1年契約で渡す。契約を更新しない受領者が原作だけを使い続ける場合、§2.4 の直接許諾と再許諾のどちらが満了するか。

## 21. VFY31 —— 2.4 の置換候補

- 前 *"even without that person's prior receipt or action."* → 後 *"even without that person's prior receipt or action. Expiry of a sublicence does not end the direct licences."*

再許諾の終了に影響されないものを献呈者自身からの直接許諾に限定して明記する。中間者が独自に作った部分の再許諾には期間制限が残り得る。

**反例で確かめる点**

更新の前日と翌日で、受領者・原作・処理を固定する。原作の許しが消えれば追加契約の更新を強いることになる。拡張しか実行できない事実上の依存は別に記録する。

**採否と受け手への影響**

採用寄りだが §4.1 の一般則から導ける。直接許諾の対象外だった追加部分まで契約が続くという誤読を生まないことを優先する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第21節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §2.4 のみ。55 条の番号・順序を維持。本文 5,249 → 5,259 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
