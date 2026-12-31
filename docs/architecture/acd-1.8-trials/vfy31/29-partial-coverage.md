# 投稿先の特則が一部にだけ及ぶときの寄与単位を明示する

ACD 1.8 試案の検討用。未採択・未適用。[新規基準5・適用形態ごとの自由](https://opensource.org/licenses/review-process) と [§1.11 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98) を照合する。

ソースと試験データを同時提出し、投稿先が試験データを独自の条件に限定する。such submissions wholly の単位が送信全体ならデータまで献呈され、個々のファイルなら結果が違う。

## 29. VFY31 —— 1.11 の置換候補

- 前 *"Material is excluded if it is marked, when sent, in the material or a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions wholly under other terms instead."* → 後 *"Material is excluded if it is marked, when sent, in the material or a record published with it, as being for discussion only. A repository or forum to which material is submitted excludes each part it puts wholly under other terms instead."*

投稿先の別条件が完全に適用される部分だけを切り分ける。部分ごとに権限と提出時の明示を確認する。

**反例で確かめる点**

試験データだけが完全に別条件のときと、全ファイルについて追加の投稿者保証だけを求めるときを比較する。後者は §5.4(d) の範囲なら投稿先の代替条件にならない。

**採否と受け手への影響**

要再読。§10.2 の narrower notice を置ける主体と異なり、投稿先が一方的に対象を狭め得る。除外部分の表示と寄与者の意図が一致しない可能性を残す。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第29節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §1.11 のみ。55 条の番号・順序を維持。本文 5,249 → 5,251 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
