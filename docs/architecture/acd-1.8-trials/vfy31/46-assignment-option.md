# 譲渡予約を履行するときの受領者保護を明示する

ACD 1.8 試案の検討用。未採択・未適用。[権利移転と選択権の行使](https://opensource.org/licenses/review-process) と [§7.5 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440) を照合する。

A は著作権を一定価格で買える権利を B に与えた後に献呈する。B が献呈後に選択権を行使したとき、§7.5 は予約日と移転日のどちらに結び付くか。

## 46. VFY31 —— 7.5 の置換候補

- 前 *"only subject to this Dedication."* → 後 *"only subject to this Dedication. This covenant includes transfers made to perform earlier agreements."*

履行時に行う移転にも約束が及ぶ読みを明示する。先の約束に拘束される者が後から矛盾する約束を負う危険も開示する。

**反例で確かめる点**

最初の文書ですでに移転が完了して代金だけ後払いの場合と、行使後に初めて移転する場合を区別する。§7.2 が受領者を保護するかは別に判定する。

**採否と受け手への影響**

保留。先行契約の修正を強制できなければ献呈者の履行可能性が下がる。移転先が既存の許諾を尊重することを確認できる例と並べてから判断する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第46節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §7.5 のみ。55 条の番号・順序を維持。本文 5,249 → 5,258 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
