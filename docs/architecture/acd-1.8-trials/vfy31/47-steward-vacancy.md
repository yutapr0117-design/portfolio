# 管理者の移転を有効な譲渡に限定する

ACD 1.8 試案の検討用。未採択・未適用。[管理者の承継と版の一意性](https://opensource.org/licenses/review-process) と [§10.6 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L612) を照合する。

管理者 A から B への譲渡は成立したが、B から C への譲渡文書は条件未成就で発効していない。C が先に版の公開を宣言したとき、last assignee の判断根拠が重要になる。

## 47. VFY31 —— 10.6 の置換候補

- 前 *"its name and identifier or, following assignment, the role's last assignee from the role's holder."* → 後 *"its name and identifier. After a valid assignment, the Steward is the last person to whom the holder validly assigned the role."*

有効に行われた移転をたどる文にし、最後に公表したという事実だけで管理者にならないことを確かめる。

**反例で確かめる点**

同じ文書で条件未成就と成就後の公表を比べる。後日発効した譲渡で、既に無権限で公表した版が当然に正規版になるとは仮定しない。

**採否と受け手への影響**

原文維持も可能。validly だけでは準拠法や証明方法は決まらない。管理者を特定できないときも、§10.7 により既存作品の許諾には影響させない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第47節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §10.6 のみ。55 条の番号・順序を維持。本文 5,249 → 5,256 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
