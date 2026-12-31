# 英語の正文を言語だけでなく版と条の範囲で特定する

ACD 1.8 試案の検討用。未採択・未適用。[正文と対訳の衝突](https://opensource.org/licenses/review-process) と [§9.3 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L502) を照合する。

日本語訳の横に短い英語の解説を付け、特許を「一切許諾しない」と誤記した。英語なら優先するとだけ読めば、読者は解説と本文のどちらで許しを判断すべきか迷う。

## 48. VFY31 —— 9.3 の置換候補

- 前 *"This English text prevails over translations."* → 後 *"The English text of Sections 1 to 10 of this version prevails over translations."*

優先する英文をこの版の Sections 1 to 10 に結び付け、欄外の英文や他の版を除く。§10.5 の翻訳表示の例外は変更しない。

**反例で確かめる点**

対訳の英語部分を全文から要約に差し替える。通知が同じ版を指す限り、要約だけの変更で §2.3 の特許範囲が変わらないことを確かめる。

**採否と受け手への影響**

採用には慎重。§1.1 の定義で足りる可能性があり、全条を指す新しい参照は改番時の更新箇所になる。真正な本文の入手経路は別途必要。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第48節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §9.3 のみ。55 条の番号・順序を維持。本文 5,249 → 5,257 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
