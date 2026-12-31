# 重複する仮名を投稿記録と結び付けて示せるようにする

ACD 1.8 試案の検討用。未採択・未適用。[新規基準6・現時点での履行可能性](https://opensource.org/licenses/review-process) と [§10.4 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L564) を照合する。

二人が同じ仮名で一つのファイルを修正し、一人が自分の分を留保する。除外欄に共通の仮名を一度載せても、どちらの権利が対象外か受領者には判別できない。

## 30. VFY31 —— 10.4 の置換候補

- 前 *"or other identifier under which they submitted the material."* → 後 *"or other identifier under which they submitted the material. A shared name may be paired with a reference to the relevant public submission."*

仮名と投稿単位を対応付ける方法を加える。投稿者が公開していない身元は求めない。

**反例で確かめる点**

二件の公開差分がある場合はそれぞれの差分番号と仮名を併記できる。非公開の共同投稿が一件だけなら、公開できない資料の所在を無理に書かず、特定できない人がいることを示す。

**採否と受け手への影響**

採用候補。非公開の投稿へのリンクや身元を復元できる番号を公開する義務を生まないよう public と may を残す。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第30節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §10.4 のみ。55 条の番号・順序を維持。本文 5,249 → 5,263 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
