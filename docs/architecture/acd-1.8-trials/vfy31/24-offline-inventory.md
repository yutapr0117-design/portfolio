# 権利管理の表示で読み取り手段を固定しない

ACD 1.8 試案の検討用。未採択・未適用。[OSD 10・技術中立性](https://opensource.org/osd) と [§2.5 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L192) を照合する。

媒体と一緒に渡す紙の対応表に管理団体、素材、権利が明記されている。§2.5(a) の person or an automated system が、すべての読取機で認識できる符号化を要求するのか。

## 24. VFY31 —— 2.5 の置換候補

- 前 *"organisation, the material, and the rights it so assigned or entrusted"* → 後 *"organisation, the material, and the rights it so assigned or entrusted, without any prescribed format"*

必要な三つの情報を残し、利用する媒体や符号化方式を特定しない。特定サービスへの登録を受領者に課す読みも採らない。

**反例で確かめる点**

完全な紙の表と、機械可読でも権利の種類が空のデータを比較する。後者は形式が新しくても情報が足りない。識別の約束を負う側が献呈者である点も固定する。

**採否と受け手への影響**

例示追加には慎重。方式の自由を認めても、読めない独自形式を正当化しない。識別可能性を示す後半が残ることを確認する。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第24節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §2.5 のみ。55 条の番号・順序を維持。本文 5,249 → 5,253 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
