# 初回割引の返還が再頒布を条件とする場合を分ける

ACD 1.8 試案の検討用。未採択・未適用。[OSD 1・自由な再頒布](https://opensource.org/osd) と [§5.4 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L328) を照合する。

配布元は初回の写しを割り引くが、買主が同じ写しをソフト集に入れて販売した時に限り、値引き分を回収する。§5.4(c) の代金の例外を使えば、一度限りの再販料でも販売代金の精算と呼べる。

## 15. VFY31 —— 5.4 の置換候補

- 前 *"in either case not for permission to use the Work"* → 後 *"in either case excluding any charge for permission to use the Work or increase in price triggered by Your redistribution"*

支払額を増やす原因が再頒布そのものなら代金例外から外す。既に合意した金額の支払期日と、追加金額を生む事実を区別する。

**反例で確かめる点**

A が一部を初回に、残りを30日後に払う契約では、再販せずに保管しても同じ額を払う。B は保管なら残額ゼロ、販売時のみ残額発生。B だけで §5.1 が働くかを読む。

**採否と受け手への影響**

採用寄り。再頒布の有無で値段を変える自由を献呈者が失う。買主自身が顧客に有料で再配布する自由や、購入した追加の写しの代金は維持する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第15節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §5.4 のみ。55 条の番号・順序を維持。本文 5,249 → 5,259 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
