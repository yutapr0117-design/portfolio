# 改変ビルドが生成した表示と元の表示の保持を分ける

ACD 1.8 試案の検討用。未採択・未適用。[OSD 4・改変ソースと同一性表示](https://opensource.org/osd) と [§6.3 の原文](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387) を照合する。

コードに「作者 A、版 %s」という表示があり、フォークで変数だけが独自版の番号になる。文字列を保持したという理由で、新しい版まで A が作ったとの表示が常に免責されるか。

## 18. VFY31 —— 6.3 の置換候補

- 前 *"retaining a notice that accompanied or was contained in the Work"* → 後 *"retaining, without changing whom it credits for what, a notice that accompanied or was contained in the Work"*

§6.3 の安全な例を、受け取った表示が伝える作者・支持関係を変えない保持に限定する。改変そのものや新しい版の配布に条件を足さない。

**反例で確かめる点**

旧版のクレジットをそのまま履歴画面に残す場合と、実行時に新しい番号を入れ「A がこの版を承認」と表示する場合を比べる。後者でも虚偽の有無は別に立証する。

**採否と受け手への影響**

要再読。自動置換をするビルドが安全な例から外れる費用がある。§5.4(a) の保持に関する別の保護は消さず、この例外の縮小を改名義務として扱わない。

**単独適用の検査**

既存の measure_trial_book.selected と simultaneous で第18節を単独適用し、measure_trial.apply_edits の結果と一致。変更は §6.3 のみ。55 条の番号・順序を維持。本文 5,249 → 5,256 語（上限 5,644）。468u・468d の目印の新規消失なし。 新たな and/or の混在候補なし。

作成　OpenAI Codex（ChatGPT） · AI-generated
