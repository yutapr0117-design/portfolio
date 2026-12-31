# 共通の導入手段による独立ソフトへの波及を除く

ACD 1.8 試案の検討用。未採択・未適用。[OSD 9・同梱プログラムの独立](https://opensource.org/osd) と [§5.1 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L304) を照合する。

配布元が ACD ツールと別プログラムを一つのインストーラーで提供する。別プログラムが自動削除処理を共有するだけで derived と読まれると、献呈者の §5.1 の約束がその別プログラムの利用条件にも及ぶ。

## 23. VFY31 —— 5.1 の置換候補

- 前 *"that this Dedication does not itself impose."* → 後 *"that this Dedication does not itself impose. A program is not derived from the Work merely because the two are installed or removed together."*

同じ導入・削除手段を使うという一事だけでは別ソフトを派生物に含めない。元のコードを取り込んだ場合の判断を残す。

**反例で確かめる点**

同一の導入処理が別々の二つの実行物を配置する場合と、一方の機能をもう一方へ複製して一体化した場合を比べる。前者にも条件を課せないなら、同梱を理由に他ソフトの自由を損ねる。

**採否と受け手への影響**

要検討。§5.5 の other material で十分なら追加は不要。共通の導入画面から原作そのものに利用制限を掛けることは引き続き §5.1 で検討する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第23節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §5.1 のみ。55 条の番号・順序を維持。本文 5,249 → 5,266 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
