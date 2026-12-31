# 共同利用の形を理由とする許諾の差を明示的に排除する

ACD 1.8 試案の検討用。未採択・未適用。[OSD 5・個人と集団](https://opensource.org/osd) と [§4.2 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277) を照合する。

同じ会員が同じ用途で一つのコピーを交代利用する。共同体が法人格を持たず、個人でも entity でもないと言われた場合に、個々の会員が共同で行う利用は保護されるか。

## 19. VFY31 —— 4.2 の置換候補

- 前 *"purpose, scale, or any person's, group's or technology's identity."* → 後 *"purpose, scale, or any person's, group's or technology's identity. The same permissions apply whether You act alone or with others."*

個人の身元を変えず、単独か他者と共同かだけが変わる場合を列挙に加える。団体の権利能力を世界共通に定義せず、参加者が持つ権限の差を閉じる。

**反例で確かめる点**

メンバー全員が各自で実行する場合と、同じ端末を共同で運用する場合で個々の許諾を照合する。共同体が他人の著作物を献呈できるかは §1.3 の権限の問題として残る。

**採否と受け手への影響**

原文維持も有力。既に everyone と group があるため、共同利用をわざわざ書くと組織の代表権を与えるように読まれないかを点検する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第19節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §4.2 のみ。55 条の番号・順序を維持。本文 5,249 → 5,260 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
