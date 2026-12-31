# 配布物からの切離しと組合せの事実を区別する

ACD 1.8 試案の検討用。未採択・未適用。[OSD 8・製品から切り出した後の権利](https://opensource.org/osd) と [§2.3 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L156) を照合する。

寄与 P と初回組込先 H の組合せで一つの請求項を実施する。受領者は P だけを抽出し、別に取得した同一の H に戻す。§2.3 の初回組込先は物理的な同梱まで要求するのか。

## 22. VFY31 —— 2.3 の置換候補

- 前 *"Contribution's submission."* → 後 *"Contribution's submission. The Contribution and that material need not be distributed together."*

初回時点で特定する素材を維持し、P と H を一緒に取得したかは問わないと明記する。組合せの構成を変えず取得経路だけを変えた場合に限って比較する。

**反例で確かめる点**

H の同一コピーを単独配布した場合と、H に新機能を加えてその機能だけで別の請求項が問題になる場合を比べる。後者まで元の組合せに含める理由はない。

**採否と受け手への影響**

採用寄り。別の互換ホストを自動で救わない。§2.3(a) の侵害原因と §2.3(b) の独立経路を残し、実装を分離しただけで許諾を失う読みを除く。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第22節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §2.3 のみ。55 条の番号・順序を維持。本文 5,249 → 5,259 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
