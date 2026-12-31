# 二次改作を同じ条件で頒布する選択肢を示す

ACD 1.8 試案の検討用。未採択・未適用。[OSD 3・派生物の同条件頒布](https://opensource.org/osd) と [§4.3 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291) を照合する。

A のプログラムを B が翻訳して同じ献呈を適用し、C が翻訳版だけを読んで改作する。§4.3 は相容れない条件を例示する一方、改作を重ねても元と同じ条件で渡せることは推論に委ねる。

## 17. VFY31 —— 4.3 の置換候補

- 前 *"on any terms You choose, including terms incompatible with this Dedication"* → 後 *"on any terms You choose, including the same terms even for further adaptations, or terms incompatible with this Dedication"*

同じ条件を選ぶ場合を先に例示し、次の改作にも及ぶと明記する。中間の人が追加表現を献呈したかは §1.3 に従い個別に見る。

**反例で確かめる点**

B の翻訳部分だけを別の許諾で渡した場合、C はその部分の条件を A の許しで消せない。B の追加部分も対象なら、C が A の原本を入手し直す手続を加えずに同じ条件を選べる。

**採否と受け手への影響**

採用寄り。§4.3 の最後の制約と第三者の権利は残す。改作を繰り返すたびに ACD を強制する読みに転じるなら例示を削る。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第17節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §4.3 のみ。55 条の番号・順序を維持。本文 5,249 → 5,257 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
