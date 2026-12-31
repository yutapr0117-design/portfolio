# 生成されたコードと編集用の原本の両方に許諾を明示する

ACD 1.8 試案の検討用。未採択・未適用。[OSD 2・編集に使うソース](https://opensource.org/osd) と [§2.2 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L142) を照合する。

制御プログラムを状態遷移図で編集し、そこから C と実行形式を生成する。C だけが source と案内されると、再生成のたびに消える変更しかできない。§2.2 の例示を実際の修正手順に当てる。

## 16. VFY31 —— 2.2 の置換候補

- 前 *"in any form (including source and object code)"* → 後 *"in any form (including source in the preferred form for making changes, and object code)"*

source の例を人が改変する形に結び付ける。原本を含めて献呈された場合に元の図を配布できることと、特定の配布物で原本を入手できることを別々に確認する。

**反例で確かめる点**

同じ図と C を公開し、次版では C を直接保守するよう工程だけを変える。編集に使う形は変わるが、公開済みの図を配る権利は消えない。図を一度も提供していないときは取得経路が別途問題になる。

**採否と受け手への影響**

例示として検討。図を扱う第三者製エディタの権利は増えない。図を含むソース一式が存在するかを確かめず、この一節を根拠に公開物が OSD 2 を満たすとは言えない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第16節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §2.2 のみ。55 条の番号・順序を維持。本文 5,249 → 5,256 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
