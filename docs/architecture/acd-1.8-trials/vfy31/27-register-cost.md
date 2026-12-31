# 公簿への協力費用を必要な署名に結び付ける

ACD 1.8 試案の検討用。未採択・未適用。[新規基準3・実質的な曖昧さ](https://opensource.org/licenses/review-process) と [§7.6 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L448) を照合する。

一国の公簿が一枚の確認書を要求する。献呈者が全世界の権利関係を確認する費用も請求したら、at the requester's expense の対象が広すぎて登録協力を得られなくなる。

## 27. VFY31 —— 7.6 の置換候補

- 前 *"The Dedicator covenants to sign, on request and at the requester's expense, any document that a public register requires to record the requester's licence under Section 2.2 or 2.3."* → 後 *"The Dedicator covenants to sign on request any document a public register requires to record the requester's licence under Section 2.2 or 2.3. The requester bears the reasonable costs of signing."*

依頼された書類の署名に合理的に必要な費用に絞る。公簿が求める手続と献呈者の任意調査を切り分ける。

**反例で確かめる点**

公証が必要な書類の公証料を依頼者が負担する場合と、無関係な法域の販売予測調査を上乗せする場合を比べる。どちらの費用を払わなくても直接許諾自体は消えない。

**採否と受け手への影響**

採用には慎重。費用負担を独立した義務と読む危険がある。§4.1 に照らし、署名を求めず許諾だけを行使する人には費用が及ばないことを確認する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第27節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §7.6 のみ。55 条の番号・順序を維持。本文 5,249 → 5,251 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
