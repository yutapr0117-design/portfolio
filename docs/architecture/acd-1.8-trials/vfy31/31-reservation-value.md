# 第三者のカタログへの訂正依頼を加える費用と効用を比べる

ACD 1.8 試案の検討用。未採択・未適用。[新規基準7・既存ライセンスにない効用](https://opensource.org/licenses/review-process) と [§3.1 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L252) を照合する。

権利者が旧い採掘留保を撤回しても、許諾カタログの複製には旧表示が残る。通常の広い利用許諾に比べた追加の価値を、実際に止まる利用経路が一つでも変わるかで試す。

## 31. VFY31 —— 3.1 の置換候補

- 前 *"and disclaims reliance on every Reservation in respect of the Work."* → 後 *"and disclaims reliance on every Reservation in respect of the Work. On notice of a public catalogue still listing its withdrawn Reservation, the Dedicator will request correction once."*

受領者が特定した誤表示に限り、献呈者が管理者へ一度訂正を求める候補を比較する。誤表示の是正と法的な許可は別の効果として扱う。

**反例で確かめる点**

カタログ管理者が更新依頼を受け付ける場合と、更新できない過去の記録の場合を比較する。前者でも依頼だけで取込みが再開する保証はない。既存の許諾に任意の訂正窓口を添えて同じ結果が出るなら差は弱い。

**採否と受け手への影響**

現段階では不採択を推す。恒常的な負担が増え、同じ通知の反復や窓口の不存在にも対処が要る。実際に訂正を拒まれた事例が得られるまで独自性の実績に数えない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第31節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §3.1 のみ。55 条の番号・順序を維持。本文 5,249 → 5,266 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
