# 対象権利の判定を保有歴で表す短縮案を検査する

ACD 1.8 試案の検討用。未採択・未適用。[既に与えた許諾の存続](https://opensource.org/licenses/review-process) と [§1.6 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57) を照合する。

一つの素材の権利を最初の献呈後に取得し、売却した後で一国分だけ買い戻す。最後の保有範囲だけを見ると国外の部分が Covered Rights から落ちる。

## 40. VFY31 —— 1.6 の置換候補

- 前 *"A right that is a Covered Right when the Dedicator applies this Dedication or at any later time remains one after the Dedicator ceases to hold it."* → 後 *"Once a right becomes a Covered Right under this Dedication, it remains one after the Dedicator ceases to hold it."*

一度対象となった権利の地位が保有終了では変わらないことを短くする。譲受人を拘束できるかは §7.2 に残す。

**反例で確かめる点**

一度も持たなかった国の権利と、一時期でも対象権利として持った国の権利を分ける。適用前に完全に処分した権利を ever だけで取り込まないか確認する。

**採否と受け手への影響**

短縮を推す。once の起点はこの献呈で対象になった時だけとし、過去に所有しただけの権利や、独立の創作物には広げない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第40節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §1.6 のみ。55 条の番号・順序を維持。本文 5,249 → 5,242 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
