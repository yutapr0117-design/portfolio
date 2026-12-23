---
file: LICENSES/ACD-1.6-CHANGELIST-5.md
audience: OSI license-discuss / license-review participants, licence reviewers, a future drafter
last-updated: 2026-12-23
reachable-via: ACD-1.6-CHANGELIST.md
canonical-ref: LICENSES/ACD-1.6-CHANGELIST-4.md (議題 117〜148) / LICENSES/ACD-1.6-CHANGELIST.md (合議の記録の手順と移した経緯) / LICENSES/ACD-1.6-DRAFT.txt (草案)
---

# ACD-1.6 CHANGELIST（5）—— 合議の記録（議題 149 から・以後の決定の行もここへ足す）

4 冊目が議題 148 の決定の行と議題 146 の〔補い〕で byte の advisory（Check 495・140,000）の手前（2026-12-23 に 139,458 バイト・残り 542 バイト —— 議題 146 の〔補い〕（PR 12396）と、この冊を切ったときの 4 冊目の前書きの直しを含む）になり、決定の行は平均 4 KB なので次の 1 行で越える。予算を上げて黙らせず、2〜4 冊目と同じ型で新しい冊を切った。**移した行は 0**（4 冊目の行は 1 字も動かさない —— 議題 117〜148 を引く文はどれも 4 冊目のままで正しい）。**以後の 1.6 の決定の行（議題 149 から。取り置いた議題 141 を 1.6 の記録に置くときも）はこの表の末へ足す**。議題 117〜148 は 4 冊目、104〜116 は 3 冊目、68〜103 は 2 冊目、手順と移した経緯は元の冊に在る。道具は `ACD-*-CHANGELIST*.md` の全冊を読む。

---

## 合議の記録（議題 149 から）

| 日付 | 議題 | 発議 | 票（賛成 / 反対 / 条件つき） | 決定と条件 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-12-23 | 149. 審査者の英語の入口（`REVIEWERS.md`「Which text you are looking at」）の凍結した版の数の語が食い違ったまま、どの Check も照らしていない —— 表の頭は *"There are six frozen texts"*、表の後の段は *"All five are pinned by SHA-256 in FROZEN.md"*（1.5 を凍結した 2026-12-04 から）。検証コマンドの段の *"(re-run"* と日付は改行をまたぐので、確定の道具 `prepare_version_freeze.py` の `finish()` の正規表現が当たらず、日付が 2026-11-23 のまま残った。12-25 に 1.6 を凍結すると 7 になり、同じ食い違いが黙って入る（Claude Duet の issue 12447） | 57dc47（統合・発議・issue 12447 から） | **5 / 0 / 0**（ドシエは賛成、統合・採掘・機械層・本文は条件つき賛成） | **決定: Check 453d に面を足す（BLOCKING）—— 入口の 2 つの語（*"There are N frozen texts"* / *"All N are pinned"*）の N が FREEZE-DATA の凍結本文（`ACD-x.y.txt`）の数と一致し、片方が無ければ RED。表の `ACD-x.y.txt` の行の数の面は、札つきの別の check()（`Check 453d (凍結本文の表の行)`・BLOCKING）にして `rehearse_version_freeze.py` の `EXPECTED_BRANCH` に足す** —— 確定の直後に表の行が足りないのは狙いどおりの RED で、確定の PR が同じ PR で行を足す。最初の案（Duet の PR 12448）は表の行の面を札の無い 453d に入れていて、予行の `EXPECTED` に 453d が無いため週次の予行と確定の日の予行が「一覧の外の RED」で落ちる、と機械層が照らして分けた。`finish()` の直し（版の数の語・改行をまたぐ re-run の日付）は道具なので合議にかけないが、確定の道具なので 12-24 の中に merge する。PR は 2 本: Duet の PR 12448（`finish()`・REVIEWERS の "All six" と re-run の日付・数の語の面）、その後に機械層の続き（表の行の面・`EXPECTED_BRANCH`・mutation 2 本）。**条件** 統合 (a) `finish()` が直すのと同じか後に入れ、12-25 の確定を止めないことを予行で確かめる（予行は full の consistency を回すので、列が空いた時に機械層か本文が回す） (b) mutation 2 種は機械層 (c) 12-24 に入らなければ 1.7 を開いた後。採掘 (d) 空白を均してから読む（issue の根は改行で外れた正規表現なので、行で読む Check は同じ型で黙る） (e) 同じ PR で入口の "All five" を "All six" へ、re-run の日付も直す（入れた日に main を赤にしない）。機械層 (d) 面の数は `finish()` と同じ数え方で出す（凍結の本文だけ・記述子は数えない —— 2 か所で別々に数えると、道具と Check が違う数を正しいと言いうる） (e) 英語の数の語と数字の両方を読む（*six* / *6*） (f) mutation は語を 1 つ古い数へ戻す形と語の文を消す形の 2 本、既存の 453d の mutation のすぐ後へ、`finish()` の直しの merge の後にその木で RED を実測してから。本文 (d) 確定の PR で表に 1.6 の行を足し、1.5 の行を *applied … until 2026-12-25* に、*"Three versions, kept apart"* の段の適用の版を 1.6 にする —— 書くのはドシエ（適用の段と同じ commit）・数は道具が凍結した本文から出す（5,395 語・55 条）・門の合否は門の読みの後。本文の予行は `acd-compact/27-16-reviewers-frozen-count.py`（`finish()` が直していれば何もしない）と `27-16-reviewers-row.py`（行が在れば何もしない）を確定の道具の後に置いたので、PR の入る順に関わらず結果は同じ (e) 表の行の数も照らす（照らすのは "There are N frozen texts" の段の表だけ・語数の表は外す）。ドシエ: REVIEWERS の直しは PR 12448 に任せる（その木で検証コマンドの 0 / 1 / 16・15× OK・re-run の日付 2026-12-23 を照らした）。**逆側**: (1) 入口の他の自己状態文（*"Three versions, kept apart"* の 3・*"across four versions"*・表の行の頭の版の序数）は照らさないまま残り、数の語を 1 面ずつ足す形は面の数だけ増える（統合・採掘）—— issue 12447 の持ち越し。(2) 入口の文を「片方が無ければ RED」で固めるので、言い換えるだけで赤くなる —— 数の文を言い換える PR は面を同じ PR で直す、と RED の文に書く（機械層）。(3) 同じ段の *"If ACD-1.4 is submitted, it will not be changed while it is under review"* は条件文なので偽ではないが、出す版は 1.7 か 1.8 の計画なので、出す版を替える日の当て直しの対象としてドシエが持つ。 |
