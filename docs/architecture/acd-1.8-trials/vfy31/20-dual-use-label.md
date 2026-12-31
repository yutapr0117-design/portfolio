# 用途の推奨と用途の制限の境界を明らかにする

ACD 1.8 試案の検討用。未採択・未適用。[OSD 6・利用分野](https://opensource.org/osd) と [§4.4 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297) を照合する。

同じソフトの説明欄に「研究用」とだけある。独立した契約も別ライセンス名もない。§4.4 の requests に入らない単なる用途分類を、後で有償診断への利用を止める根拠にできるか。

## 20. VFY31 —— 4.4 の置換候補

- 前 *"the Dedicator's requests, preferences and expectations about Covered Material"* → 後 *"the Dedicator's descriptions of intended uses, requests, preferences and expectations about Covered Material"*

推奨に加えて想定する利用分野の記述も拘束力のないものと明示する。§10.2 で特定した別条件のファイルや異なる権利者の条件はこの追加で変更しない。

**反例で確かめる点**

研究用の記載だけがある A と、特定ファイルに別のライセンスを明示した B を比較する。A の説明を根拠に商用利用者だけ許諾を失わない。B はそもそも対象かを先に確かめる。

**採否と受け手への影響**

採用には §4.2 で足りない例が必要。製品の安全性や法令上の用途表示まで無視できるとの誤読を避けるため、Under this Dedication を残す。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第20節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §4.4 のみ。55 条の番号・順序を維持。本文 5,249 → 5,253 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
