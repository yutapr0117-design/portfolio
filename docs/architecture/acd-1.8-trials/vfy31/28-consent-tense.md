# 人格権への同意と対象行為の時点を別々に書く

ACD 1.8 試案の検討用。未採択・未適用。[新規基準4・英文の明瞭性](https://opensource.org/licenses/review-process) と [§2.6 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L233) を照合する。

§2.6 の consents, at any time, even after the Dedicator's death は、死亡後に改めて同意をするようにも読める。死後に初めて公開される翻訳を生前の意思で扱えるかが揺れる。

## 28. VFY31 —— 2.6 の置換候補

- 前 *"The Dedicator consents, at any time, even after the Dedicator's death, to every act or omission, by You or by anyone who receives Covered Material from anyone, that would otherwise infringe them"* → 後 *"The Dedicator hereby consents to every act or omission that would otherwise infringe them, whether by You or by anyone who receives Covered Material from anyone, whenever the act or omission occurs, even after the Dedicator's death"*

同意を現在の行為として書き、at any time を行為・不作為に接続する。将来の行為者と予見可能性については原文の範囲を保つ。

**反例で確かめる点**

生前に翻訳と公表が済んだ場合と、生前に翻訳し死後に初めて公表する場合を対にする。後者で公表のためだけに新たな同意を取り直す読みを排除できるか。

**採否と受け手への影響**

採用寄り。hereby は同意の意思表示の時点を示す。将来の人格権への同意が各地で認められるかや、§7.2(c) の拘束範囲は確定しない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第28節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §2.6 のみ。55 条の番号・順序を維持。本文 5,249 → 5,254 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
