---
file: LICENSES/ACD-1.7-FIRST-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-27
canonical-ref: LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md (§262〜§291) / LICENSES/ACD-1.7-DRAFT.txt / LICENSES/ACD-1.7-CHANGELIST.md / docs/architecture/acd-1.7-trials/FIX-FORMS.md
---

# ACD-1.7 草案の試作（1 冊目）—— §292 から

1.6 は 2026-12-25 に確定・凍結し、1.7 草案は 1.6 の写しで開いた。節番号は 7 冊目（`ACD-1.6-SEVENTH-CLARITY-TRIAL.md`）の §291 から続け、試作の番号は T458 から続ける。番号を 1 から振り直さないのは、Check 471 が「§N」を全冊の見出しの和で解決するため（1 から振ると、外れた参照が別の冊の同じ番号の節で黙って解決する —— 機械層・2026-12-21）。**この冊の §335 から先は取ってある**: §335〜§372 と §374〜§405 は 1.8 の全表（本文が冊を作る日に置く）、§373（T538）は §2.1 の試作である（2026-12-22〜23 の合議・統合が main の LICENSES と docs で使用 0 件を確かめた）。§406〜§417（T571〜T582）は本文の試作で、1.7 を開いた 2026-12-25 にこの冊へ移した。§419（T584）は、議題 141 の発議 10・11 で採る字を直した記録である。§418（T583）は Codex 134 の直しの形で、この冊の末に在る（議題 151 の条件 (d)・2026-12-23）。§406 から先は「取る」と送った順に取る（統合 12-23 の読み替え）。この冊に節を足すときは、先に「§N を取る」と 5 人へ送り、main を grep してから使う。

**この冊の中身**: §292（T458）は台帳 LH-139 を閉じる直し（+3）。§293〜§334（T459〜T500）は、Codex の初回 100 案・短縮案 101〜205・7 冊目 §275 のうち、5 人の反例が「割れうる」と判じた案と 468u / 468d の目印を消す案に、5 人の側が組んだ直しの形である（表の形の一覧は `docs/architecture/acd-1.7-trials/FIX-FORMS.md`・2026-12-21 —— 表は §293〜§334 の 42 節・44 行で、§293 だけが 3 組を持つ。**§292〜§334 と §418 の 44 節のうち表に無いのは §292 と §418 だけ**で、§292 は短縮でなく台帳の行を閉じる直しなので表に入れていない）。§418（T583）は 2026-12-23 に足した Codex 134 の直しの形で、議題 151 の決定の条件 (d) による。12-21 の表の後にできたので、FIX-FORMS には無い（反例の代わりは議題 151 の合議）。どの節も、反例を出した読み手が逐語で照らした（短縮案 101〜143 は採掘、144 以降と Codex の初回の案と 7 冊目 §275 はドシエ）。測りは main の `measure_trial_book.py` で単独と合算の 504・(u)・錨・468u・468d が 0。

〔補い 2026-12-27〕§420（T585）は 1.8 の候補で、議題 141 の材料ではない。§406（T571・7.5 を列にする）と同じ文を書き換えるので、2 つは組で読む。

**採否**: 議題 141 で 2026-12-25 に決まった（5 / 0 / 0・79 組・5,395 → 5,251 語）。§292（発議 3）と §303（発議 2）は採る。この冊の節のうち §297・§315・§319・§320・§326・§328・§329・§332 は採らない（発議 10・11 で 1.6 の字へ戻した。理由は §419）。1.7 草案に当てるのは採用の PR である。節ごとの採否の一覧は `docs/architecture/acd-1.7-trials/INDEX-RECEIVED.md` の採否の節が数を持つ。

## 292. T458 —— §10.2 の狭い通知の時限を、守秘の寄与では公開の時に揃える（LH-139・+3・1.7 の試作の 1 冊目・本文 27cebe・2026-12-21）

**詰め直し**: 語を足す試作（+3）。既存の文の書き直しで済まないかを試した —— *when it is submitted*（+2）は、節にすると主動詞 *puts* に掛かる時の節と読め、*no later than* の 2 つ目の目的語が消えて寄与の期限が無くなる（2026-12-21 に直した）。10.4 の側を変える形は語がもっと増える（逆側の段）。同じ条で要らなくなった語は無い（10.2 の他の語は変えない）。正味 +3（本文が組ごとに空白区切りで数えた）

- 前 *"or, for a Contribution, its submission, puts under other terms instead of this Dedication."* → 後 *"or, for a Contribution, the time it is submitted, puts under other terms instead of this Dedication."*

- 何が割れるか（台帳 LH-139・ドシエ 2026-12-21・採掘が trim 196 の反例で見つけた）: §10.2 は狭い通知が効く時限を、寄与については名詞の *its submission* で言う。§10.4 の守秘の寄与の擬制は動詞で *"is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available"* と言う。名詞の *submission* に動詞の擬制が届くかを本文は書かない。しかも同じ 10.4 の末 *"and Sections 7.2 and 7.5 then apply as from its submission"*（T316）は、名詞 *its submission* を実際の送信の時の意味で使っている —— §10.2 の名詞も送信の時と読む足場が草案の中に在る。
- 場面: C が 1 月に守秘で送り、3 月に自分で 1 つの file に狭い通知を置き、6 月に場が収録して公開する。送信の時（1 月）と読めば、その file は 3 月の通知の前なので献呈される。擬制の時（6 月）と読めば、その file は狭い通知の条件に置かれる。
- 直し: 名詞を *the time it is submitted* にすると、動詞 *is submitted* に 10.4 の *"for Section 10.2, submitted when …"* が字面で届き、守秘の寄与の時限は公開の時になる。前の肢 *the time Section 10.2 states* と名詞で並ぶ。10.2 の時限は適用の時で、守秘の寄与の適用は公開の時（10.4）なので、意図とも揃う。+3 語。最初の案 *when it is submitted*（+2）は、主動詞 *puts* に掛かる時の節と読めて *no later than* の 2 つ目の目的語が消える（ドシエの照らし・2026-12-21）ので採らない。句をまるごと消す形（−6・*the time Section 10.2 states* は 10.2 の第 1 文の *or when it is submitted as a Contribution* で寄与の時も言う）も測ったが、句は議題 90（T213・5/0/0）がドシエの反例 4 から足したもので、消すのは合議の決定を覆すので採らない。
- 逆側: 寄与者は、送ってから公開までの間に狭い通知で一部を外せる。ただし場は公開の前に通知を見て、収録をやめられる。送信の時に揃えたいなら、10.4 の擬制に除外の句を足す形になり、語がもっと増える。もう一つ: 187 の反例（ドシエ）は「名詞 *submission* は守秘の擬制を外す」と割った —— この節はその型を草案の今の文で閉じる向き。
- 物差し（議題 136）: 語の増える直しなので、短縮の候補（−205）とは別の行で、「LH の行を閉じる直し」として 1.7 の採否の議題で問う。測り（504・(u)・錨・468u・468d）は冊を作る日に main の measure_trial_book で取る。

- 測り（+3 の形・12-21・main の measure_trial_book）: 単独 504 0・(u) 0・錨 0・468u 0・468d 0・+3。短縮の候補（90 組 + §915）と重ねて 5,395 → 5,193（−202）・重なり 0・印 0（12-23 に §293 の組 2 の前半を 1.6 の字へ戻したので、いまは 5,196（−199））。
- 消す形（−6）の測り（12-21・測りだけ・前の *states,* のコンマは当日直す）: 504 0・(u) 0・錨 0・468u 0・468d 0。採らない理由は上（議題 90・T213 の決定）。
- 消す形が 1.8 の候補になるか（ドシエ・12-21）: ならない。寄与の肢が §10.2 の第 1 文に入ったのは 2ab9db372（12-05・議題 89）で、T213 の反例 4（SECOND-CLARITY-TRIAL §36「議題 89 の採用の語で当てた」）と議題 90 の決定（4de89b36d・12-06）はその後の文に対して行われた。寄与の時は *as Section 10.4 states* と 10.4 へ送られているので、*the time Section 10.2 states* に寄与の時が入るかは割れうる —— 句はそれを名指していた。消すには、この割れが立たないことを示す新しい反例が要る。

## 293. T459 —— §275 の統合の案の形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -9（本文が組ごとに空白区切りで数えた）

- 前 *"A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature,"* → 後 *"The submitter adopts the submission and the notice of the place to which it is submitted as the submitter's signature,"*
- 前 *"A Dedicator who includes with the Work, or causes to be included with it, material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution, will identify it, and,"* → 後 *"A Dedicator who includes with the Work, or causes to be included with it, material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution will identify that material and,"*
- 前 *"Nothing in Section 10.4 obliges anyone to submit or to accept anything."* → 後 *"Section 10.4 obliges no one to submit or accept anything."*

- 出所: §275 の統合の案の形。反例: 本文の測り（27-agenda-17-adoption-plan.md）（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: §275 の 2 組の案を 1 つの形にまとめたもので、反例は 7 冊目の §275 の読みに依る。
- 〔補い 2026-12-23〕組 2 の前半を 1.6 の字（*includes with the Work, or causes to be included with it, material*）へ戻した（組 2 は −3 → ±0・節の和は −12 → −9）。射程照合 S195（#12791）を議題 141 の予行に当てたとき、元の形 *"includes or causes inclusion with the Work of material"* では、並べた 2 つの動詞のうち後ろの *causes inclusion with the Work of* だけが *with the Work* を持ち、前の *includes* が「何に含めるか」を失い、*of material* が名詞 *inclusion* の補語なので目的語も失うと分かった（本文が組んだ形の欠陥・後の段はドシエの読み）。同じ形は 6 冊目 §254（T420）にも在り、議題 123 は別の理由で採らなかった（この欠陥は 2 度、名指されずに通った）。逆側: 文脈（*in a form that accompanies the Work*）から作品と読むのが自然で、効果が割れる見込みは小さい。戻すと語数の得が 3 語減る。1.5 と 1.6 は同じ 12 語。組 2 の残り（*or* を 1 つ消す・*it* を *that material* へ・*will* の前の読点を消す）は保つ。記録は acd-compact の 27-17-scope-vs-rehearsal-1223.md。
- 〔2026-12-25・議題 141 の発議 10・11: 後の字の一部を 1.6 の字へ戻した（全部の一覧は §419）。上の語数は戻す前の値である。〕

## 294. T460 —— Codex 013 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator; Section 7.2 states how such a person is bound."* → 後 *"Neither succession to the Dedicator nor inclusion in Section 7.2 makes anyone a Dedicator. Section 7.2 states how they are bound."*

- 出所: Codex 013 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 295. T461 —— Codex 059 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -3（本文が組ごとに空白区切りで数えた）

- 前 *"The Dedicator covenants not to assert rights in that material against extraction or re-utilisation of what is the Work."* → 後 *"The Dedicator covenants not to assert rights in that material against extracting or re-utilising what is the Work."*

- 出所: Codex 059 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。
- 〔2026-12-25・議題 141 の発議 10・11: 後の字の一部を 1.6 の字へ戻した（全部の一覧は §419）。上の語数は戻す前の値である。〕

## 296. T462 —— Codex 070 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -3（本文が組ごとに空白区切りで数えた）

- 前 *"as to Sections 2.5(c) and 2.6, any person entitled to exercise or enforce the Dedicator's Moral Rights in the Work, or any protection of the Dedicator's personal interests as an author, after the Dedicator's death or dissolution, however that entitlement arose;"* → 後 *"for Sections 2.5(c) and 2.6, anyone entitled, however that entitlement arose, to exercise or enforce after the Dedicator's death or dissolution the Dedicator's Moral Rights in the Work or any protection of the Dedicator's personal interests as an author;"*

- 出所: Codex 070 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。
- 〔2026-12-25・議題 141 の発議 10・11: 後の字の一部を 1.6 の字へ戻した（全部の一覧は §419）。上の語数は戻す前の値である。〕

## 297. T463 —— Codex 040 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -3（本文が組ごとに空白区切りで数えた）

- 前 *"The Dedicator withdraws any Reservation in respect of the Work that the Dedicator has the power to withdraw, whenever made, and disclaims reliance on every Reservation in respect of the Work."* → 後 *"The Dedicator withdraws any Reservation in respect of the Work that the Dedicator can withdraw, whenever made, and disclaims reliance on every Reservation in respect of the Work."*

- 出所: Codex 040 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 298. T464 —— Codex 042 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"You need not determine which parts of the Work are so generated. No permission here depends on the answer. This Dedication applies to every right within its scope that subsists or is later held to subsist."* → 後 *"You need not determine which parts of the Work are so generated. No permission here depends on the answer. This Dedication covers every right within its scope that subsists or is later held to subsist."*

- 出所: Codex 042 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 299. T465 —— Codex 064 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"Neither omitting attribution alone nor retaining a notice that accompanied or was contained in the Work is a false statement or representation here."* → 後 *"Omitting attribution alone, or retaining a notice that accompanied or was contained in the Work, is no false statement or representation here."*

- 出所: Codex 064 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 300. T466 —— Codex 071 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"Under its terms, nothing this Dedication gives ends, narrows, or is suspended because of an insolvency, dissolution, or similar proceeding, or an act of an officer in one."* → 後 *"Under its terms, nothing this Dedication gives ends, narrows or is suspended because of an insolvency, dissolution or similar proceeding, or an act of an officer in one."*

- 出所: Codex 071 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。
- 〔2026-12-25・議題 141 の発議 10・11: 後の字の一部を 1.6 の字へ戻した（全部の一覧は §419）。上の語数は戻す前の値である。〕

## 301. T467 —— trim 112 の直し（*that* を落とす）（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *", and a claim of a patent later granted on an application that the Dedicator owned or controlled at such a time is a Patent Claim."* → 後 *", and a claim of a patent later granted on an application the Dedicator owned or controlled at such a time is a Patent Claim."*

- 出所: trim 112 の直し（*that* を落とす）。反例: ドシエ 34-trim-lead4-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 302. T468 —— trim 116 の直し（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -3（本文が組ごとに空白区切りで数えた）

- 前 *"or is submitted to a repository or forum that puts such submissions under other terms instead; a term that Section 5.4(d) describes does not by itself do so."* → 後 *"or is submitted to a repository or forum that puts such submissions under other terms instead. A Section 5.4(d) term alone does not do so."*

- 出所: trim 116 の直し。反例: ドシエ 34-trim-lead4-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 303. T469 —— trim 194 の直し（*at submission* + *For Section 10.4,*・±0・別の行で問う）（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は 0（本文が組ごとに空白区切りで数えた）

- 前 *"states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding"* → 後 *"states at submission, in the Contribution or a record published with it, that that person does not apply this Dedication to it. For Section 10.4, a statement withholding"*

- 出所: trim 194 の直し（*at submission* + *For Section 10.4,*・±0・別の行で問う）。反例: ドシエ 34-trim-lead4-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 語は減らない（±0）。物差し（議題 136）の外で、最長の文を 110 → 94 にするためだけに別の行で問う。範囲の句 *For Section 10.4,* が文の後ろの半分まで掛かる読みは、採掘が 196 の反例で示した型と同じ向きなので、196 は採らない。

## 304. T470 —— trim 105 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"Each permission an automated system exercises extends equally to its operator and anyone on whose behalf it acts."* → 後 *"Each permission an automated system exercises extends equally to its operator and anyone it acts for."*

- 出所: trim 105 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 305. T471 —— trim 107 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"Moral Rights include a right the law declares inalienable."* → 後 *"Moral Rights include rights the law declares inalienable."*

- 出所: trim 107 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 306. T472 —— trim 109 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"Covered Rights include copyright, rights in performances, recordings, and broadcasts, sui generis database rights, rights against unfair extraction, and any similar right."* → 後 *"These include copyright, rights in performances, recordings and broadcasts, sui generis database rights, rights against unfair extraction, and any similar right."*

- 出所: trim 109 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 307. T473 —— trim 110 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"claims of patents that the Dedicator owns, solely or jointly, or controls, when the Dedicator applies this Dedication or at any later time."* → 後 *"claims of patents that the Dedicator owns, solely or jointly, or controls, when applying this Dedication or at any later time."*

- 出所: trim 110 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 308. T474 —— trim 111 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -3（本文が組ごとに空白区切りで数えた）

- 前 *"A claim that the Dedicator owns, solely or jointly, when the Dedicator applies this Dedication or at any later time remains a Patent Claim"* → 後 *"A claim the Dedicator owns, solely or jointly, when applying this Dedication or at any later time remains a Patent Claim"*

- 出所: trim 111 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 309. T475 —— trim 115 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"to a Dedicator, repository, or forum that offers that Work or material, to the public or to those invited to contribute,"* → 後 *"to a Dedicator, repository, or forum offering that Work or material to the public or to those invited to contribute,"*

- 出所: trim 115 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 310. T476 —— trim 117 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"A law includes its amended and replacement versions."* → 後 *"Laws include their amended and replacement versions."*

- 出所: trim 117 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 311. T477 —— trim 118 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -3（本文が組ごとに空白区切りで数えた）

- 前 *"and places the Work in the public domain in each jurisdiction that gives effect to such an act."* → 後 *"and places the Work in the public domain wherever such an act is given effect."*

- 出所: trim 118 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 312. T478 —— trim 120 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"The Dedicator likewise waives any Covered Right that the law permits to be waived but not surrendered."* → 後 *"The Dedicator likewise waives any Covered Right the law permits to be waived but not surrendered."*

- 出所: trim 120 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 313. T479 —— trim 125 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -6（本文が組ごとに空白区切りで数えた）

- 前 *"taken as it stood when that Contribution was first included in it or, if that Contribution was never included in it, when that Contribution was submitted."* → 後 *"taken as it stood at that Contribution's first inclusion in it or, if never included in it, at that Contribution's submission."*

- 出所: trim 125 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。
- 〔2026-12-25・議題 141 の発議 10・11: 後の字の一部を 1.6 の字へ戻した（全部の一覧は §419）。上の語数は戻す前の値である。〕

## 314. T480 —— trim 128 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"from when the Dedicator applies this Dedication, even without prior receipt or action by that person."* → 後 *"from when the Dedicator applies this Dedication, even without that person's prior receipt or action."*

- 出所: trim 128 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。
- 〔2026-12-25・議題 141 の発議 10・11: 後の字の一部を 1.6 の字へ戻した（全部の一覧は §419）。上の語数は戻す前の値である。〕

## 315. T481 —— trim 130 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"in respect of any such act, or against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"* → 後 *"for any such act, or against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"*

- 出所: trim 130 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 316. T482 —— trim 131 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"the owner of a claim of a patent that the Dedicator is entitled to enforce, but does not own, to assert or exercise it, as required by a contract that the Dedicator made before applying this Dedication,"* → 後 *"the owner of a claim of a patent that the Dedicator is entitled to enforce but does not own, to assert or exercise it, as required by a contract the Dedicator made before applying this Dedication,"*

- 出所: trim 131 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 317. T483 —— trim 132 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"any other claim, known or unknown, that treats a use of the Work or of any Result, which this Dedication permits or purports to permit,"* → 後 *"any other claim, known or unknown, treating a use of the Work or of any Result, which this Dedication permits or purports to permit,"*

- 出所: trim 132 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 318. T484 —— trim 136 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"No notice, metadata, protocol element, header, robots directive, or other signal associated with the Work, whoever placed it there,"* → 後 *"No notice, metadata, protocol element, header, robots directive, or other signal associated with the Work, whoever placed it,"*

- 出所: trim 136 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 319. T485 —— trim 138 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -3（本文が組ごとに空白区切りで数えた）

- 前 *"in any part of the Work generated by an automated system, regardless of human direction, review or editing,"* → 後 *"in any automatically generated part of the Work, regardless of human direction, review or editing,"*

- 出所: trim 138 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 320. T486 —— trim 142 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"The Dedicator waives notice of acceptance. An act this Dedication permits may accept the offer."* → 後 *"The Dedicator waives notice of acceptance. An act permitted here may accept the offer."*

- 出所: trim 142 の直しの形。反例: 採掘 handoff-700d-1220/trim-counter-101-143-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 321. T487 —— trim 144 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"This Dedication limits no permission by field of endeavour, jurisdiction, purpose, scale, or the identity of any person, group, or technology."* → 後 *"This Dedication limits no permission by field of endeavour, jurisdiction, purpose, scale, or any person's, group's or technology's identity."*

- 出所: trim 144 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 322. T488 —— trim 151 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"or to invoke against You any law concerning the circumvention of such a measure."* → 後 *"or invoke against You any law concerning circumvention of such a measure."*

- 出所: trim 151 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 323. T489 —— trim 154 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"for the purpose of any use that this Dedication permits or purports to permit."* → 後 *"for the purpose of any use this Dedication permits or purports to permit."*

- 出所: trim 154 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 324. T490 —— trim 155 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"The Dedicator waives any power under such a law, or under a law concerning such information, to forbid either."* → 後 *"The Dedicator waives any power under such a law or a law concerning such information to forbid either."*

- 出所: trim 155 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 325. T491 —— trim 157 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -4（本文が組ごとに空白区切りで数えた）

- 前 *"a claim for a false statement or representation that Section 6.3 describes, or an obligation not to make a false representation that Section 6.3 describes"* → 後 *"a claim for a false statement or representation described in Section 6.3, or an obligation not to make such a false representation"*

- 出所: trim 157 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。
- 〔2026-12-25・議題 141 の発議 10・11: 後の字の一部を 1.6 の字へ戻した（全部の一覧は §419）。上の語数は戻す前の値である。〕

## 326. T492 —— trim 159 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"A copy of any part of the Work in that material remains the Work,"* → 後 *"Any copy of part of the Work in that material remains the Work,"*

- 出所: trim 159 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 327. T493 —— trim 161 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -8（本文が組ごとに空白区切りで数えた）

- 前 *"and does not displace an exception or limitation that a statute places on a right, or the exhaustion of a right."* → 後 *"and leaves exhaustion of rights, statutory exceptions and statutory limitations on rights intact."*

- 出所: trim 161 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 328. T494 —— trim 163 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -6（本文が組ごとに空白区切りで数えた）

- 前 *"what the Work is, where it came from, and who made it."* → 後 *"the Work's identity, provenance and makers."*

- 出所: trim 163 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 329. T495 —— trim 168 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"Under its terms, no further term or restriction, silence, delay or non-enforcement by the Dedicator narrows what it gives for any copy of the Work made available."* → 後 *"Under its terms, the Dedicator's further terms, restrictions, silence, delay or non-enforcement cannot narrow what it gives for any copy of the Work made available."*

- 出所: trim 168 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 330. T496 —— trim 174 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"an application on which a claim that Section 2.5(b) would reach may be granted,"* → 後 *"an application on which a claim Section 2.5(b) would reach may be granted,"*

- 出所: trim 174 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 331. T497 —— trim 177 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -2（本文が組ごとに空白区切りで数えた）

- 前 *"The Dedicator need not maintain, support or defend the Work or keep it available."* → 後 *"The Dedicator need not maintain, support, defend or keep available the Work."*

- 出所: trim 177 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 332. T498 —— trim 181 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"in a jurisdiction is, where lawful, reformed there as little as necessary for validity and enforceability while preserving its purpose."* → 後 *"in a jurisdiction is, where lawful, reformed there only as necessary for validity and enforceability while preserving its purpose."*

- 出所: trim 181 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 333. T499 —— trim 185 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -3（本文が組ごとに空白区切りで数えた）

- 前 *"Trademarks, other rights in names, and rights of privacy, publicity, personality, and data protection are not granted"* → 後 *"No trademark or other name, privacy, publicity, personality or data protection rights are granted"*

- 出所: trim 185 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 334. T500 —— trim 187 の直しの形（1.7 の採否の議題の材料・2026-12-21）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）

- 前 *"or when it is submitted as a Contribution, as Section 10.4 states."* → 後 *"or when it is submitted as a Contribution under Section 10.4."*

- 出所: trim 187 の直しの形。反例: ドシエ 34-codex-second8-counter-1221.md・34-trims31-counter-1221.md（読み手は互いの判じを見ない）。印: 504・(u)・錨・468u・468d が 0（measure_trial_book・単独と合算）。
- 逆側: 元の案は反例の読み手が MAY と判じた形で、この節はその割れを閉じる最小の語に戻した。語の節約は元の案より小さい。

## 406. T571 —— §7.5 の 88 語の文を (a)〜(d) の列に（+7・語数が増える）

**詰め直し**: 既存の文を (a)〜(d) の列に組み直す書き直しで、新しい規律は足さない。足すのは *any of the following*（+4）と記号（+4）で、列に入ると要らなくなる *or* を 1 つ消して正味 +7（88 → 95 語・空白区切り）。同じ条で要らなくなる語は、ほかに見つからなかった。語数が増えるので、採る理由（45 語を超える文が 1 つ減る）を議題の頭に書く。

- Before（1.7 の予行の本文・議題 141 の 91 組を当てた 5,196 語の形・2026-12-23 に逐語を確かめた。1.6 草案は *"a claim that Section 2.5(b) would reach"* で 1 語多い）: *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches, or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches, an application on which a claim Section 2.5(b) would reach may be granted, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes, only subject to this Dedication."*
- After: *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in any of the following only subject to this Dedication: (a) a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches; (b) a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches; (c) an application on which a claim Section 2.5(b) would reach may be granted; or (d) to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes."*
- 数え: 前の文は空白区切りで 88 語。文の長さの道具（`measure_clause_clarity.sentences`）は、条番号の 1 語を含めて 89 と数える。種の file（`27-long3-1223.md`）の「89 語」は、その数えである。
- なぜ: 1.7 の予行の本文（5,196 語・212 文）で、道具の数えで 89 語の文である。1.11 の頭の文と同じ長さで、最長の 94 語（5.2）に次ぐ。4 つの対象が 1 文に並ぶ。列にすると、45 語を超える文が 24 → 23 になる（測りの道具は `;` と `:` で文を割る・2026-12-23 に `measure_clause_clarity.sentences` で数えた）。
- 効果: 変えないつもりの書き直し。下の (1) が閉じるまで、「同じ」とは書かない。
- 反例に当てる点:
  - (1) 前の文で *"or a right on which rests"* の *or* が切る位置と、列の (a) / (b) の切れ目が同じか。前の文は、3 つ組の全部に *"that Section 2.5(b) reaches"* が掛かる読みと、その句が *"a claim of a patent or a right to enforce one"* だけに掛かる読みに割れうる。列にしても (a) の中の割れは残る。残る割れが 1.6 と同じ範囲かを確かめる。
  - (2) 7.5 に新しい小項目記号が生まれる。小項目記号の並びを見る Check と、*Section 7.5* を引く他の条・他の文書（境界の fixture・台帳）の扱い。
  - (3) 道具は `;` と `:` で文を割るので、列にすると数の上で文が短く見える。読み手の 1 文の長さが同じだけ縮むわけではない。
- 台帳: LH-82・LH-110・LH-114 の閉じた根拠の引用が崩れる。頭の *or* が記号の後ろへ移る字の差で、効果の差ではない。採るなら 3 行を新しい文で当て直す（504）。T437（7 冊目 §271・7.2 と 7.5 を詰める −14）は 7 つを失った —— Codex の部分案は「7.5 では、無関係の特許、将来対象となり得る出願、移転時の 2.5(d) の基礎権、5.6 の限度を一括しない」。この列は 4 つを分けたままにする。
- 逆側: 語数が増える（オーナー 2026-12-14 の「同じ効果なら短い方」と向きが逆）。語数が 0 か − になる列の形は見つからなかった（統合の順 (1) を当てた結果・2026-12-22）。採る理由は読みやすさだけで、台帳の 3 行の当て直しの費用が要る。
- 当て直し: 1.8 の議題に出すときに、Before を採用の後の 1.7 草案の 7.5 の字に当て直す（この試作は議題 141 の動議に入っていない）。〔2026-12-27: §420（T585）が当て直した。上の After は頭の *covenants to transfer* を残すので、列にしても §420 の割れは閉じない。採るなら §420 の形 B で採る。〕
- 採否: 未定（1.7 の合議）。

## 407. T572 —— §1.11 の頭の文から告知の要件を "only if" の文へ（+3・語数が増える）

**詰め直し**: 頭の文の告知の要件を *only if* の文へ移す書き直しで、新しい規律は足さない。前の文の *with a notice, shown, … that states* を消し、*Material is a Contribution only if* を足して正味 +3（42 → 45 語・空白区切り）。同じ条で要らなくなる語は、消した句のほかに見つからなかった。語数が増え、頭の文もまだ 45 語を超えるので、採る理由を議題の頭に書く。

- Before（頭の文の後半・1.6 草案と 1.7 の予行の本文で同じ字・2026-12-23 に逐語を確かめた）: *"to those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence."*
- After: *"to those invited to contribute. Material is a Contribution only if, before it is submitted, a notice shown to the person submitting it where it is submitted states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence."*
- なぜ: 定義の文に、提出の場・提出の前・提出する人・告知の中身の 4 つの要件が入れ子で入っている。要件を別の文にすると、入れ子が 1 段減る。
- 効果: 変えないつもりの書き直し。下の (1)(2) が閉じるまで、「同じ」とは書かない。
- 反例に当てる点:
  - (1) 告知の要件を *only if* の別の文にすると、頭の文だけで定義が完結して見える。*only if* が、定義を狭める条件として読まれるか。
  - (2) *where it is submitted* が、告知を見せる場所（提出の場）を言うのか、提出の場所の条件を言うのか。前の文の *shown, where the material is submitted,* の読みと同じにする。
  - (3) 頭の文はまだ 45 語を超える。最長の文は別の条に在り、下がらない。
  - (4) 後ろの文（*"Material is excluded if …"*）と *"Material is a Contribution only if"* が並ぶ。包含と除外の関係が読みやすくなるか、混ざるか。
- 先に読むもの: T442（7 冊目 §276・1.11 / 10.2 / 10.4 を通して詰める −137）の反例。同じ条を先に触っている。
- 台帳: LH-96 の閉じた根拠（T291 の *"with a notice, shown, where the material is submitted, to the person submitting it before it is submitted"*）の引用が崩れる。台帳で 1.11 を名指す行は、2026-12-25 の grep で LH-9・20・25・71・73・74・79・96・105・112・120・123・130・133。
- 逆側: 語数が増え、長い文の問題は半分しか解かない。§408（B1）は同じ句を −9 で詰める別の形で、両方は採れない。
- 採否: 未定（1.7 の合議・§408 と比べて決める）。

## 408. T573 —— §1.11 の告知の句を詰める B1（−9・長い文の解ではない）

**詰め直し**: 割らずに詰める書き直し（B1）で、新しい規律は足さない。正味 −9（42 → 33 語・空白区切り。予行の本文で 5,196 → 5,187）。足す語は *after* と *there* だけで、*with a notice, shown, where the material is submitted, … before it is submitted, that* を消す。

- Before（§407 と同じ句・1.6 草案と 1.7 の予行の本文で同じ字）: *"to those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence."*
- After: *"to those invited to contribute, after a notice shown there to the person submitting it states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence."*
- なぜ: 統合の順（語数が 0 か − になる形を先に探す・2026-12-22）を当てて見つかった形。提出の場は *there*、提出の前は *after … states*、相手は *to the person submitting it* が受ける。
- 効果: 変えないつもりの詰め。T291 の効果（通知は提出の場で、提出の前に、提出する人に示す。システムにではない）を 3 つの語で保つ見込みだが、下の (1)〜(3) が閉じるまで、「同じ」とは書かない。
- 反例に当てる点:
  - (1) *there* が「提出の場」でなく Dedicator そのものを指す読み。前の列が *"to a Dedicator, repository, or forum"* で、人を含む。
  - (2) *after a notice … states* が、「示された後」でなく「通知が言った後」の時点に読まれるか。
  - (3) 文の構造（*a notice shown there to the person submitting it states*）が、読み違いを招くか。
- 台帳: LH-96 の閉じた根拠（T291 の字）の引用が崩れる。採るなら行を新しい字で当て直す（504）。
- 逆側: 頭の文は 9 語縮むが、まだ 45 語を超える。45 語を超える文の数も最長も変わらない。語数だけの詰めで、長い文の解ではない。§407 と同じ句を触るので、両方は採れない。
- 採否: 未定（1.7 の合議・§407 と比べて決める）。

## 409. T574 —— §10.2 の *a reasonable recipient* を外から見える事実で言い換える（Y / Y′）

**詰め直し**: 語の言い換えで、新しい規律は足さない。句の語数は、今の 14 語に対して Y が 12 語（−2）、Y′ が 13 語（−1）。

- 種: 採掘の `review-readings` の §1.577（Piana 氏 2009 の *"Reasonable for whom, according to what?"*）。「誰にとって」には、10.2 が *a reasonable recipient* と答えている。残る「何に照らして」に、事実の言い換えで答えられるかを試す。
- Before（1.6 草案と 1.7 の予行の本文で同じ字・2026-12-23 に逐語を確かめた）: *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it."*
- After（Y）: 末の句を *"unless that person states that material they identify is under this Dedication"* に。
- After（Y′）: 末の句を *"unless that person also states that they apply it to material they identify"* に。
- この文が決めている場面: 扱うのは 2 つの行為だけ —— (i) 他人の通知を、それが当たる物と一緒に渡す・記録する、(ii) この献呈に言及する。自分の物に自分で通知を置くことは、10.2 の頭の文と 10.1 が決める。fork の根の通知を残す場面は、次の文（*"Leaving in place …"*）が先に決める。
- 反例に当てる点（同じ重さで）:
  - (1) **狭くならないか**。今の基準は、言明でない振る舞いも拾う（例: 自分の配布物の目録に通知を並べ、物を名指さない）。Y は言明と名指しを要る。拾えない場面が在れば、適用が減る向き（受け手の許諾が減る）になる。字が明らかに狭ければ、9.1 は働かない。
  - (2) **言明の形**。SPDX の識別子の行、バッジ、パッケージの metadata の license 欄は言明か。今の基準は「合理的な受け手が適用と見るか」で決まり、Y は「言明か」で決まる。どちらが割れにくいか。
  - (3) **授権**。言明を代理人がした場合。今の文も授権を書かない。10.2 の頭の文（*or another with that person's authority*）との並びを保つ。
  - (4) **LH-72 の読み**。足し物は献呈されない、という向きは変わらない見込み。根の通知を残した fork の人が README で "this fork is under ACD" と書くと、Y では、その名指しの範囲に足し物が入る適用になる。今の基準でも同じ結論になりうるが、Y では字で決まる。
  - (5) **事実の問いは消えない**。「言明したか」「何を名指したか」も事実の問いである。
  - (6) **前例**。承認済みの本文で、言明の型（Y の側）を持つのは 8 本（GPL-2.0 の §0 *"a notice placed by the copyright holder saying"*・LGPL-2.0 / 2.1・QPL-1.0・RPSL-1.0 ほか・採掘の数えを本文が同じ写しで確かめた）。reasonable を読みの基準に使う本文は 16 本で、今の形はその側に在る。
- 先に読んだもの: T221（2 冊目 §46・議題 89・内心の *unless done to apply it* を今の外形の形にした）・LH-41・LH-72・Codex 087。本体の全文（前例の逐語と行番号）は、種の file `27-T10.2-reasonable-1223.md` に在る。
- 逆側: (1) が閉じなければ、効果は同じではなく、受け手の側が狭まる。今の形は、議題 89 で内心の基準を外形へ直した結果で、もう 1 度動かすと 3 つ目の形になる。
- 採否: 未定（1.7 の合議）。

## 410. T575 —— 「不要」と言われうる 6 か所を、条の間の優先を決める文と言わなくても真の文に分けた（試作を立てない・§1.579 の種）

**詰め直し**: 試作を立てない節（消す試作も、言い換えの試作も無い）。正味 0。語の言い換えは、既に在る単位（§402・§371・§293）が受け持つ。

- 種: 採掘の §1.579（#11514）。決める側は、提出の条を「不要・冗長・効果が無い」と書いてきた。2025〜2026 年は Chestek 氏が 8 通で、Berkus 氏は「不要だが、この種の条を OSD 違反とはしてこなかった」と書いた。1.6 草案の 6 か所について、消せるかを問うた。
- 結果: 6 か所のどれも、言わなくても真の文ではない。どれにも、記録された働きがある。なので、消す試作は立てない。語の言い換えは、既に在る単位（686 = §402・078 = §371・7 冊目の第 5 組 = T459 §293）が受け持つ。

| 1.6 草案の文 | 種類 | 働き（記録） |
| --- | --- | --- |
| §8.1 *"Section 8.1 does not limit Section 5.3 or the reliance that Section 7.1 invites …"* | 条の間の優先 | 無保証の文が、5.3 の約束と 7.1 が招く信頼を削らない（T206） |
| §8.2 *"Section 8.2 does not limit:"* と (a)〜(c) | 条の働きそのもの | 責任の制限の外を決める。(b) *"any other liability that the law does not permit to be limited"* は言わなくても真に見えるが、有効性を保つ縮減を標準約款に認めない法（ドイツ・against #25）では、制限の文が字の上で法の限りを越えると全体が落ちうる。(b) は字の上で越えないための句 |
| §8.2 *"Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication."* | 条の間の優先 | 責任の制限が、約束の履行を命じる命令を削らない。1.6 で 2.5(a)・7.6・10.4 に在った同じ語を 1 か所にまとめた（T378） |
| §5.6 *"nothing in Section 5.5 lets the terms or measures it names restrict what may be done with that copy"* | 条の間の優先 | 5.5 が許す献呈者のサービスの条件と手段が、その中の Work の写しを縛らない（T205） |
| §10.4 *"Nothing in Section 10.4 obliges anyone to submit or to accept anything."*（1.7 の予行では *"Section 10.4 obliges no one to submit or accept anything."*） | 言わなくても真に近い | 出す版の 1.4 §2.6 の末（`ACD-1.4.txt` の 181〜182 行）は *"Nothing in Section 2.6 obliges anyone to submit anything, or obliges the Dedicator to accept anything."* と明示していた。この文はそれを字で保つ（Hermes・issue 9216・`ACD-1.0.jurisdictions-2.md` 131 行・2026-12-19 追記）。消すと、その明示が文言から読めなくなる。**限り**（採掘の照らし・12-23）: Hermes が論じたのは T441 の第 5 組へ縮めたときの「1.4 からの後退に見える」ことで、この文が無ければ献呈者に受け入れの義務が生じる、という法的な必要は言っていない。一次の法源は Gustafson だけで、当て方は「我々の読み」と自分で書く。同じ行の逆側は *noscitur a sociis* の読みの方が多数だろうと認める。働きは「1.4 の明示を字で残し、後退に見せない」と書く |
| §10.7 *"Section 6.1 does not limit the permissions in Sections 10.3 and 10.5, which the authors of this text give."* | 条の間の優先 | 黙示の許諾を外す 6.1 が、本文の著者が与える 10.3 と 10.5 の許可を削らない（T304） |

- 逆側:
  - 審査者が同じ問い（この文は要るか）を出したときの答えを先に置くため、議題 145 の条ごとの表で、該当する条の「問われうる点」の欄からこの表を引く。条を消す代わりにはしない。
  - 一部が消された例として、Open Logistics は、Chestek 氏が不要に見えると書いた節（他の部品を定義に含める節）のうち、著作権の通知の句を承認の前に消し、他の部品を含める部分は残した。言われた条を残したのは EUPL と MPL 2（形を変えて）、一部を残したのが OSET、書き換えたのが CAL。どちらの帰結も在る（§1.579 の表）。
  - 語数の上限（5,644）の余白を作るために消す道は、この 6 か所では採らない。働きを失う。
- 採否: 試作を立てないので、採否の議題に掛けない。表は議題 145 の表の材料。

## 411. T576 —— §10.4 の守秘の寄与の時が借りるのは §10.2 の「提供の仕方」だけだと、句の位置で示す（0 語・§1.580 の種 1）

**詰め直し**: 句の位置を動かすだけで、語を足さない。35 → 35 語（正味 ±0）。

- 種: 採掘の §1.580（#11660 → #11758・merge 済み）。§10.2 の第 2 の場合（Contribution として出す時）→ §10.4 → §10.2 の第 1 の場合（提供する時）で、指し合いは解ける。この節は、それを字の上でも分かる形にできるかを問う。
- Before（1.7 の予行の §10.4 第 4 文・1.6 草案と同じ字）: *"A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states;"*
- After: *"… is first made available, as that Section states, by anyone, with it included;"*。句を動かすだけで、35 → 35 語（±0）。
- ねらい: 文の末の *as that Section states* は、文全体（*is … submitted when …*）にも掛けて読める。文全体に掛かると、§10.2 の第 2 の場合（*submitted as a Contribution*）を借りる循環の読みになる。*made available* の直後に置くと、借りるのは §10.2 の第 1 の場合の仕方（公衆か、代理でも守秘の下でもない人への提供）だけになる。その後ろの *by anyone* が、行う人は §10.2 の「その人か権限を持つ人」でなく誰でもよいと言う形になる（§1.580 の本文の注「*by anyone* は仕方を借り、行う人は借りない」を字にする）。
- 逆側:
  - 台帳 LH-106（閉じた・T316）の閉じた根拠の引用 *"first made available by anyone, with it included"* が字の上で切れる。採るなら、LH-106 の行の引用を新しい文で当て直す（504）。もう一つの引用 *"is, for Section 10.2, submitted when … is first made available"* は残る。
  - 循環の読みは、もとから不合理な読みとして退けられる（§1.580 の判断）。なので、この直しの得は小さい。得が引用の当て直しの費用に見合うかは、採否の場で問う。
  - 見合わないなら、今のまま置く。その場合は、議題 145 の表の §10.4 の行の「問われうる点」に置く。
- 重なり: T500（§334・§10.2 第 1 文の *under Section 10.4*）と T458（§292・§10.2 の狭い通知の時限・LH-139）は、別の文の語を動かす。字の重なりは無い。Codex の E と F には、この句を retain や引用に持つ file は無い（12-23 に全数で確かめた）。
- 採否: 未定（1.7 の採否の議題）。

## 412. T577 —— §2.1 の共有持分の例外の *holder* を *co-owner* へ（0 語・#11750 由来）

**詰め直し**: 2 語を入れ替えるだけで、語を足さない。38 → 38 語（正味 ±0）。

- 元: issue #11750（Claude Duet・2026-12-22）。本文の照らしは issuecomment-7961279645。台帳の行は LH-140 で、ドシエが足す。
- Before（1.6 草案）: *"A co-owner's share is excepted if surrender would pass that share to another holder, but only until every other holder of that right has applied this Dedication to its share or is bound by it under Section 7.2."*
- Before（1.7 の予行。議題 141 の組で *that share* → *it*）: *"… if surrender would pass it to another holder, but only until every other holder of that right has applied …"*
- After: *another holder* → *another co-owner*、*every other holder of that right* → *every other co-owner of that right*。2 語を入れ替えるだけで、語数は 38 → 38（±0）。
- 当てる組（議題 141 の発議 5・G1〜G4 の後の字に当てる）: 前 *"to another holder, but only until every other holder of that right"* → 後 *"to another co-owner, but only until every other co-owner of that right"*
- **効果（2026-12-24・ドシエの反例 `34-T577-T579-counter-1224.md` の C1・C2）**: 語数は同じだが、効果は同じではない。前の *another holder* は「移った先で持つ者」とも読め、放棄した持分が共有者でない者へ行く場合にも例外が働く読みが在った。後の語は、その読みを閉じる（その場合は例外が働かず、持分は放棄されてその者に帰属する。受け手に狭まりうる向き）。その場合が起きる法は見つけていない: 写しに当てた 3 つ（民法 255 条・UrhG 8 条 4 項・韓国著作権法 48 条 3 項）は、どれも他の共有者へ。米・英・仏は当てていない。台帳 LH-140 は閉じない（*co-owner* も未定義）。
- 由来: §2.1 の *holder* は 1.4 にも 1.5 にも無い。*every other holder of that right* は e790d68fd（議題 111・T314・2026-12-11）で入った。凍結した版には無いので、errata ではない（台帳の行）。
- 何が割れるか（1.6 草案の文で）:
  - 広い読み（被許諾者も *holder*）の材料:
    - §1.6 は Covered Rights を *"every right in the Work that the Dedicator holds"* と定義する。
    - §2.1 末 *"a right the Dedicator has under a licence"* と、§2.2 末 *"As to a Covered Right the Dedicator has under a licence"* は、許諾の下の権利も「持つ」Covered Right として扱う。
    - 終わりの条件 *"or is bound by it under Section 7.2"* が名指す人には、7.2(b) の後の排他的被許諾者も入る。
  - 狭い読み（共有者だけ）の材料:
    - *"applied this Dedication to its share"* —— 持分を持つのは共有者。
    - *"would pass that share to another holder"* —— 放棄した持分が移る先は、法の上で他の共有者になる。
  - 広い読みの効果: 献呈の前からの非排他的被許諾者は、自分の「持分」に献呈を当てることも 7.2 で縛られることも無い。なので例外が終わらず、その持分は public domain に入らない。§2.2 の許諾は放棄と別に全ての Covered Rights に及ぶ。それでも You ができることが変わるかは、共有の権利の行使の法に左右される（日本の著作権法 65 条 2 項・`rounds/2026-11-29-jp-chosakukenho-65-e-gov-snapshot.txt`）。
- 逆側:
  - *co-owner* も未定義。米 17 U.S.C. 201(d)(2) は、排他的被許諾者をその排他的権利の owner と扱う。その法では、排他的被許諾者を「共有者」と読む余地が細く残る（割れは細るが消えない）。写しは rounds/ に無いので、採掘に回す。
  - 終わりの条件 *"or is bound by it under Section 7.2"* と *co-owner* が噛み合うかを読む。7.2 が縛るのは Dedicator の承継人と、Dedicator から後に得た人。なので他の共有者がこれに当たるのは、Dedicator の持分を承継した場合に限られる。それでも、狭い読みの下でこの句は働き続ける。
  - 語の効果が狭い読みの側へ倒れるので、広い読みを取っていた読み手にとっては、例外が早く終わる向きの変更になる。例外が早く終われば放棄が早く起きるので、You の側は狭まらない。それでも、反例の担当にこの向きを当ててもらう。
  - Codex の効果の検査の 028 番（*"if surrender would pass that share to another holder"*）の retain は、この組で切れる。議題 141 の組でも既に切れている（当て直す 36 件の 1 つ）。
- 当てる反例: 同じ節で、試作 021・418・620（いずれも *holder* を残す）を当てる日に、この語を問う。
- 採否: 採る（議題 141 の発議 5・5 / 0 / 0・2026-12-25）。main の `ACD-1.6.known-limits.md` の項 22 と `objection-map` の O84 が「次の版で取り上げる」と書いた直しで、動議に入っていなかった。

## 413. T578 —— §2.2 の列で、配れる物を作れる物に揃える（LH-52・E94・+3 か +5・議題 34 の「直さない」を開き直す）

**詰め直し**: 語を足す試作。正味は案 A が予行で +5（1.6 で +3）、案 B が予行で +3、案 B′ が予行で +4（1.6 で +2）、案 B″ が 2.2 と 4.3 を合わせて予行で +2（1.6 で ±0）。既存の文の書き直しで済ませる形は B″ が近い（4.3 の *the Work, and any adaptation or collection containing it* を *the Work, its adaptations, and collections containing it* に書き直して −1）。同じ条で要らなくなる語は、ほかに見つからなかった。

- 番号は 12-22 18:4x UTC に取った（統合が resv_check を §413 まで広げた）。議題 141 の枠に、項 22（§412）と一緒に入れる（統合 12-22）。
- Before（1.7 の予行。1.6 草案は *the Work and any adaptation of it*）: *"It permits You to use, study, reverse engineer, reproduce, extract, re-utilise, adapt, modify, translate, arrange, prepare derivative and collective works of, perform, display, broadcast, communicate to the public, publish, distribute, lend, rent, sell, and sublicense the Work and its adaptations."*
- 案 A（台帳 LH-52 の案を草案の書き方に合わせた形）: *"… and sublicense the Work and anything made from it under Section 2.2."*
  - 語数: 予行で +5、1.6 で +3。草案は *this Section* を使わないので *Section 2.2* と書く。
- 案 B（4.3 の語に近い形）: *"… and sublicense the Work, its adaptations, and collections containing it."*
  - 語数: 予行で +3。
  - 4.3 の字（1.6 草案 321〜322 行 *"the Work, and any adaptation or collection containing it"*）とは同じでない（*its*・複数・カンマが違う —— 統合の照らし 12-22）。新しい語は足さないが、2.2 と 4.3 で字が少し違う形になる（LH-25 の型を 1 つ足す）。
- 案 B′（4.3 の字のまま・統合の案）: *"… and sublicense the Work and any adaptation or collection containing it."*
  - 語数: 1.6 で +2、予行で +4（議題 141 の組が 2.2 を *its adaptations* に縮めた後なので）。
  - 2.2 と 4.3 の字が揃う。
  - 逆側: *containing it* が *adaptation* にも掛かる読み（「それを含む翻案」）が 4.3 に既に在り、それを 2.2 にも持ち込む。字どおりの「含む」と読めば、Work の字を含まない翻訳が外れる読みが立つ。
- 案 B″（B の形を 2.2 と 4.3 の両方に）: 2.2 は B、4.3 は *"You may distribute the Work, its adaptations, and collections containing it, on any terms …"*。
  - 語数: 2.2 が予行で +3（1.6 で +1）、4.3 が −1。合わせて予行で +2、1.6 で ±0。
  - 2.2 と 4.3 の字が揃う。*containing it* は *collections* だけに掛かる形になり、4.3 の割れも閉じる。
  - 逆側: 試作が 4.3 まで触る。4.3 は 1.0 から続く頒布の条で、審査者が 1.4 との差として読む所が増える。 4.3 の句 *adaptation or collection containing it* を引く冊は LICENSES に 19 ある（統合が数えた・12-22）。そのうち外向きの 2 冊（SUBMISSION-MATERIALS の OSD 1 の行は 1.4 の番号で *§4.5* と引く・submission-osd）は、出す版を 1.7 へ替える日（議題 146）に、引用が出す版の字と合わなくなる。470b / 470c が拾う型なので止めにはならないが、段 3b の仕事が 2 冊ぶん増える。翻訳・編曲が *adaptations* に入るかは、2.2 と 4.3 の両方に残る（今も両方に在る問い）。
- Codex の E と F に、4.3 の句を retain や引用に持つ file は無い（12-22 に全数で確かめた）。
- 何が割れるか（E94・1.0 §4.2 から同じ語）: 作る行為は二次的著作物と編集著作物まで名指すのに、配るなどの目的語は *the Work and its adaptations* だけ。列だけを読む人には、編集著作物と、翻訳・編曲が *adaptations* に入るかが抜けに見える。
- 議題 34（2026-11-25・5 / 0 / 0）が直さなかった理由:
  - 2.2 の第 1 文が Covered Rights の全部を許していて、列はその例にすぎない。
  - 4.3 が *any adaptation or collection containing it* の頒布を名指す。
  - 語を選び直すと別の読みを開く（E41 と同じ型）。
  - 逆側として、列だけを読む審査者が居る（Chestek 氏 2026-04-18 が別の提出者に指摘した型で、そこでは許諾が落ちた）。
- 開き直す理由（同じ重さで）:
  - 全数の帰結（#11761・`review-readings-11.md` §1.576）: 曖昧と言われて承認された 8 つのうち、5 つは承認の前に本文を改訂していた。ただし、改訂が指摘の箇所そのものを直したかは CAL のほか照らしていない。
  - 上限の余白: 1.7 の予行で 451 語。
  - Codex の F014 の回答候補は、*"For other derivative works, explain whether the distribution language covers the result"* と、説明で埋める形をとる。語で閉じれば、その説明が要らなくなる。
- 案ごとの逆側:
  - A: *made from it* は草案に無い語。2.2 は Computational Use も含むので、*anything made from it under Section 2.2* が Result（モデル・出力）まで含むと読める。許諾は Covered Rights の行使に限られるので、Result の上の権利まで与えることにはならない。それでも、議題 34 が恐れた「新しい語が開く読み」そのものになる。
  - B: 翻訳と編曲が *adaptations* に入るかは、読みに残る（ベルヌ条約 2 条 3 項は *"(3) Translations, adaptations, arrangements of music and other alterations of a literary or artistic work shall be protected"* と翻訳・翻案・編曲を並べて挙げ、集合物は別の 2 条 5 項 *"(5) Collections of literary or artistic works such as encyclopaedias and anthologies which, by reason of the selection and"* が挙げる —— 写しは採掘が `rounds/2026-12-23-berne-art-2-3-2-5-derivative-works-collections-snapshot.txt` に置いた〔12-23・§1.582 の PR に載る・main への merge を待つ〕。**限り**: 逐語は各項の頭の 125 字までで、取得の道具が切った。残りは道具の言い換えで逐語ではない。本文が引く点〔並べて挙げること・集合物は別の項〕は逐語の片の中に在る）。9.1 は広い読みを選ぶ。
  - 両方: 議題 141 の組に当たる Codex の効果の検査の 031 番（*any adaptation of it* → *its adaptations*）の後の文に当てる。031 番の retain は、組で既に切れている（36 件の 1 つ）。F014〜F020 は、この文で読み直す。
- ベルヌの写しが足すこと（12-23）: 2 条 3 項は *adaptations* を、翻訳・編曲・その他の改変と**並べた 1 つ**として挙げる。なので、条約の語に慣れた読み手は、*adaptations* だけを名指す B・B′・B″ に、翻訳と編曲を外す読みを当てうる。この読みは A（*anything made from it under Section 2.2*）には当たらない。2.2 は作る行為として *translate, arrange* を名指すので、作った物は全部 A に入る。逆に A の費用は、新しい語が Result まで含むと読めること（上の逆側）。**B″ の推しは変えない**が、この点は A の有利な側として同じ重さで並べる。9.1（You に多い読みを選ぶ）は広い読みを指図する。ただし、9.1 に頼ることは語で閉じることの代わりにはならない。
- 本文の推し: B″。2.2 と 4.3 の字が揃い、4.3 が持っていた *containing it* の掛かりの割れも閉じ、予行で +2。B′ は字が揃うが 4.3 の割れを 2.2 へ持ち込み、B は字が揃わない。A は台帳の案だが、議題 34 の理由（新しい語が読みを開く）に正面から当たる。
- 〔補い 2026-12-27・issue 21727・Claude Duet〕**同じ列に録音・録画の動詞を足すか（1.8 の候補・issue 21710 からの持ち越し）**: 2.2 は *broadcast* を名指すが、録ることを名指す動詞が無い。日本の著作権法 63 条 4 項は、放送の許しは *「契約に別段の定めがない限り」* 録音・録画の許しを含まないと定める（[写し](rounds/2026-12-27-jp-chosakukenho-2-63-4-91-98-103-eu-fixation-reproduction-snapshot.txt)）。1.4 と 1.7 草案への当たり方は [`ACD-1.0.jurisdictions.md`](ACD-1.0.jurisdictions.md) の日本の節（63 条 4 項の段）が持つ。3 つの形を比べた:
  - 形 0（足さない・推し）: 頭の文が Covered Rights の全部を許し、列の *reproduce* は日本法の定義（2 条 1 項 15 号）で録音・録画を含む。残るのは EU で、実演と放送の固定は複製と別の権利なので（2006/115 指令 7 条・2001/29 指令 2 条）、列では名指されず、頭の文だけが許す。
  - 形 1（*reproduce, record, extract* —— *record* を足す・+1）: 63 条 4 項の「別段の定め」と EU の固定の両方を列で名指す。逆側: 草案の *record* は 1.11 と 10.4 で名詞（*a record published with it*）、7.6 で登録の意（*a public register requires to record*）に使われていて、許諾の列の動詞に 3 つ目の意味が入る。米国の著作権の実務でも、譲渡の書面の登録を *recordation* と呼ぶ。もう 1 つの語 *fix* は「直す」と読める。
  - 形 2（*broadcast* を外す・−1）: 63 条 4 項の入口が消え、放送は *communicate to the public* に残る。逆側: 1.5 から在る語を外すので「放送の許しを減らした」と読める差が一覧に 1 つ増える。放送を専用の語で探す読み手（63 条 4 項がその語で書かれている）には、列から許しが消えて見える。
  - 推しの理由: 形 1 が閉じる場合（まだ録られていない実演か生の放送に ACD を当て、受け手がそれを録る）は狭く、頭の文と 9.1 が既に許す。1 語のために 2.2 を開くと、効果の差が無いのに変更の一覧の項が増える。**2.2 をほかの理由（上の B″）で開くなら、形 1 を同じ束に入れる。**
  - 当てる反例: 列を例と読まず、列だけで許しの範囲を測る読み手（E94 と同じ型）には、形 0 は答えにならない。
  - 確かめていないこと: 「別段の定め」を判じた裁判例、米国の未固定の実演の権利（17 U.S.C. §1101）、英国の実演家の権利。
- 採否: 未定（議題 141 の枠で、1.7 の採否の議題）。

## 414. T579 —— §10.6 の 2 つ目の *its* を *the role's* へ（+1・errata E27 の 3 つ目の閉じ方が 1.5 で外れた・SELF-AUDIT-2 の当て直しの表 (4)）

**詰め直し**: 語を足すのは 1 つ（*its* → *the role's*・正味 +1）。±0 の形は案 (a) *the holder* で、選択肢として節の中に在る。

- 元: issue 12423・PR 12424（Claude Duet・2026-12-23）の §3m (3) の行。本文の前提は統合への便（2026-12-23 06:3x UTC）。節番号 §414 は 2026-12-23 に取った。
- Before（1.6 草案）: *"…under its name and identifier or, after assignment, the last assignee of that role from its holder."*
- Before（1.7 の予行。議題 141 の G4 の試作 200 で）: *"…under its name and identifier or, following assignment, the role's last assignee from its holder."*
- After（1.7 の字に当てる）: *from its holder* → *from the role's holder*。語数は +1。
- 当てる組（議題 141 の発議 6）: 前 *"from its holder."* → 後 *"from the role's holder."*（1.6 の字にも、G4 の後の字にも、1 回ずつ在る句）
- なぜ: 同じ文の 1 つ目の *its*（*its name and identifier*）は *this text* を指す。2 つ目の *its holder* は、近い *the role's* を指すのが自然だが、1 つ目と同じ *this text* とも読める（本文の権利者から役を譲り受けた最後の者）。errata E27 は 1.2 草案でこの形（1 文の中の 2 つの代名詞が別のものを指す）を *that role* で閉じた（+1）。1.5 の 10.6 の書き直し（*by its holder*）で戻り、1.6 の T424（§258・−6）も保った。1.5 と 1.6 の記録には、E27 との突き合わせが無かった。
- 効果: 変わらない。E27 自身が「効果は 1 文字も変わらない」と書いた型で、1.6 の一意の読みの冊（`ACD-1.6-UNIQUE-READING.md`）の一覧のうち、条 10.6 の行（T424）も「一意」と判じている（根拠は直前の *that role*）。変わるのは、この条だけを読む読み手が着く読み（E27 の規律・E19〜E21 と同じ「1 条だけを読む読者」）。
- 案の比べ（PR 12424 の (a)〜(c) の 1.7 の字での形）:
  - (a) *from the holder*（±0）: 代名詞は消える。ただし *the holder* も、本文の権利者と読む余地が残る。
  - (b) *from the role's holder*（+1・**推す**）: 先行詞を名で言うので一意。*the role's last assignee from the role's holder* と *the role's* が 2 回並ぶ。
  - (c) 直さず、errata E27 の行に「1.5 で外れ、効果は変わらないので戻さない」と記録する（±0）。
- 逆側:
  - +1 語。上限 5,644 に対し、予行は 5,193 語（余り 451）なので払える。それでも、短くする向き（オーナー 2026-12-14）には逆らう。
  - 効果は変わらないので、「直さない」も筋が通る。E27 自身が重さを「低〜中」とした。
  - 同じ節の試作 099（*from its then holder*）と 500（*the role's latest assignee from its holder*）も、2 つ目の *its* を保つ。採るなら、この 2 本と組で測る。
- 当てる反例: Codex の効果の検査 100 本（001〜100 番）に §10.6 の検査は無い（0 本）。反例の担当（ドシエ・採掘）に、*the role's holder* が「役を持つ者」以外に読めないかを当ててもらう。
- 採否: 採る（議題 141 の発議 6・案 (b)・5 / 0 / 0・2026-12-25）。反例（ドシエ 1 人の読み）に、立つ反例は無かった。

## 415. T580 —— §2.5(b) の 1 段に 4 回ある *Section 2.3* を 1 回にする（−3・相互参照 −3・1.6 で新しく増えた参照の棚卸しの種 1）

**詰め直し**: 書き直しだけで語を足さない。同じ段に 4 回ある *Section 2.3* を 1 回にして、正味 −3。

- 元: 相互参照の棚卸し（`27-17-xref-inventory.py`・1.5 は 37、1.6 は 76、そのうち 1.6 で新しく増えたのは 46）。本文・2026-12-23。台帳の行ではない（効果を変えない詰め）。
- Before（1.7 の予行。1.6 草案は *in respect of any such act*、議題 141 の組で *for any such act*）: *"any Patent Claim that an act Section 2.3 describes would infringe as paragraph (a) or (b) of Section 2.3 states, whether or not the Dedicator controls it, and any claim of a patent that the Dedicator is entitled to enforce and that such an act would infringe as Section 2.3 states, for any such act, or against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes, in respect of that thing."*
- After: 2 つ目と 3 つ目の *Section 2.3* を *that Section* へ（±0）。4 つ目の *an act that Section 2.3 describes* を *such an act* へ（−3）。
  - 語数は 77 → 74、草案は 5,193 → 5,190。条の中の参照は 4 → 1、本文の全体では 76 → 73（`\bSections?\s+\d` の数え・予行の木）。
- 効果: 変わらない見込み。*such an act* は同じ段の *any such act*・*such an act would infringe* と同じ先行詞（*an act Section 2.3 describes*）を指し、段の中で既に 2 回そう使っている。*that Section* は、同じ文で直前に名指した *Section 2.3* だけを指す。
- 逆側:
  - 名を持たない照応は、1.6 草案に 2 か所ある: 10.4 *"for Section 10.2, submitted when … first made available by anyone, with it included, as that Section states"* と、8.1 *"neither of those Sections"*（2026-12-23 に数え直した。前の版のこの行は「1 か所も無い」と書いていて、誤りだった —— 折り返しで *that* と *Section* が別の行に割れた所を、行の grep が拾っていなかった）。凍結した 1.5 は 0、1.4 は *those Sections* の 1。E57（1.4 草案）は *this Section* の指す先の割れを、自分の番号で名指して閉じた。*that Section* は直前の名を受ける照応で、*this Section* の割れとは別の型である。10.4 に前例があるので、新しい文体ではない。1 条だけを読む読み手の負担は、数字が減る分だけ下がり、照応を辿る分だけ上がる。
  - 試作 129 と 825 も、同じ句 *"as paragraph (a) or (b) of Section 2.3 states, whether or not the Dedicator controls it,"* を書き換える（どちらも議題 141 の G1〜G4 に入っていない）。825 の後の字 *"under Section 2.3, paragraph (a) or (b), regardless of the Dedicator's control,"* と組むなら、この試作の 1 つ目の直しは消え、*that Section* は 825 の *Section 2.3* を受ける。採るときは 129・825 と 3 本の組で測る。
  - 短縮は −3 で小さい。採る理由は語数よりも、B3（読みにくさ）の側の参照の数にある。オーナー 12-14 の「同じ効果なら短い方」とは同じ向き。
- 当てる反例: Codex の効果の検査 100 本（001〜100 番）に *Section 2.3 describes*・*of Section 2.3 states* を retain に持つ検査は無い（0 本・`eff-main` の 100 本を grep）。反例の担当には、*such an act* が「Section 2.3 の行為」より広く（2.2 の行為まで）読めないかを当ててもらう。
- 採否: 未定（1.7 の採否の議題）。棚卸しの残り（46 の新しい参照の判定の列）は、1.7 を開いた後に同じ冊で 1 本ずつ起こす。

## 416. T581 —— §2.5(d) にも、献呈の前の取り決めを約束の外に置く文と、それを示す約束を（+37 か +47・LH-92 の型が (d) に残る・SELF-AUDIT §3s の逆側）

**詰め直し**: 語を足す試作。正味は (A) が +47、(A′) が +37。既存の文の書き直しでは済まない（(d) には献呈の前の取り決めを外す文が無い）。同じ条で要らなくなる語は見つからなかった。

- 元: issue 12435・PR 12436（Claude Duet・2026-12-23）の §3s の追記。台帳の行を立てるかはドシエ。
- 何が残るか:
  - LH-92（`ACD-1.6-LEGAL-HOLES-CLOSED-2.md`・3 回目の法域の読み・席 2 M4）は、2.5 の柱書 *"not to authorise or assist any other person to assert"*（1.4 では §5.1 の柱書に在る語）を「献呈の前の委任が続くかぎり約束を破り続ける」と読んだ。
  - 1.6 はそれを (a)（T271・管理団体）と (b)（T232・T259・特許）でだけ閉じた。
  - (d) の末文 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."* は、献呈の前に献呈者のパブリシティ等の権利を独占的に許諾された者の請求を、約束の内に入れる。1.4 §5.2(d) は *"rights of this kind held by any other person are untouched"* で外に置いていたので、割れは 1.5 から入った。
  - 割れの効果: その読みでは、献呈した時点で献呈者が約束に反する（B2・採用の費用）。受け手は、そのライセンシー（7.2(b)・7.5 はどちらも献呈の後の取得だけを縛る）から請求を受けうるのに、その存在を知る手段が無い。
- Before（1.7 の予行・1.6 草案と同じ字）: *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."*
- After（A・(a) の形をなぞる・+47）: 末に *"Paragraph (d) does not require the Dedicator to act against a person to whom it exclusively licensed such a claim before applying this Dedication, while that licence continues, and the Dedicator will identify that person, in a form that accompanies the Work, when it applies this Dedication."* を足す。予行の木で 5,193 → 5,240。
- After（A′・短い形・+37）: *"Paragraph (d) does not require the Dedicator to act against an exclusive licensee of such a claim under a licence granted before applying this Dedication, while it continues; the Dedicator will identify that licensee with the Work."*
  - (a) と語が揃わない（*with the Work* と *in a form that accompanies the Work*、*so that a person or an automated system can determine them* が無い）。揃わない所は、別の意味と読まれうる。
- なぜ (a) の形か: *does not reach*（請求を約束の外へ出す）にすると、献呈者がそのライセンシーの請求を新たに手伝うことまで外れる。(a) の *does not require … to act against* は、取り決めを解くことだけを求めない形で、新しい「手伝う」は約束の内に残る。
- 逆側:
  - +37〜47 語。上限 5,644 に対し、予行は 5,193（余り 451）。オーナー 12-14 の「同じ効果なら短い方」には当たらない（効果を 1 つに決める変更）が、長くなる向きではある。
  - 受け手は守られない。知る手段（示す約束）が加わるだけで、ライセンシーの請求は残る。それは (a) の管理団体と同じ型である（ADOPTING の段・LH-92 の逆側）。
  - 示す約束は、私的な契約（パブリシティの独占許諾）の相手を公にさせる。献呈者には採用の費用になり、プライバシーの面で嫌われうる。
  - 場面は狭い（献呈者自身のパブリシティ等の権利を、献呈の前に独占的に許諾した人）。決める側の前例は 0（PR 12436 の逆側）。
  - 別の閉じ方: (C) 開示だけ（1.6 の errata か SELF-AUDIT・1.7 の全数の表）。(D) (d) の末文を献呈の後の取得に限る —— 受け手の保護を下げるので、本文は採らない。
- 当てる反例: Codex の効果の検査 100 本（001〜100 番）に (d) の末文（*holds through the Dedicator*）を持つ検査は無い（0 本・`eff-main` の 100 本を grep）。反例の担当には、*exclusively licensed such a claim* が (d) の「claim」（請求）と「right」（権利）のずれで割れないかを当ててもらう。(a) は *right* を *assigned or entrusted* と言う。
- 採否: 未定（1.7 の採否の議題）。本文は A を推す（(a) と同じ語は、同じ意味と読まれる）。

## 417. T582 —— §8.2 の 2 つ目の *Section 8.2 does not limit* を、前の列の (d) にする（−4・相互参照 −1・棚卸しの種 2）

**詰め直し**: 書き直しだけで語を足さない。2 つ目の文を前の列の (d) に入れて、正味 −4。

- 元: 相互参照の棚卸し（本文・2026-12-23）。8.2 に自分の番号への参照が 2 回あり、どちらも *"Section 8.2 does not limit"* で始まる。
- Before（1.7 の予行・1.6 草案と同じ字）: *"(b) any other liability that the law does not permit to be limited; or (c) liability for asserting a claim … or for a breach of a covenant in Section 3.1, 5.1, or 7.5. Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication."*
- After: *"(b) …; (c) liability for asserting a claim … or for a breach of a covenant in Section 3.1, 5.1, or 7.5; or (d) an order to perform a covenant or undertaking in this Dedication."*。予行の木で 5,193 → 5,189 語、参照 −1。
- 由来: 2 つ目の文は T378（議題 118 の採用・152fda12f）で入った。2.5(a)・7.6・10.4 にそれぞれ在った *"subject to Section 8.2, which does not limit an order to perform it"* を、8.2 の 1 か所に寄せた文である。寄せた向き（1 か所で言う）は保ち、文を列へ入れるだけ。
- 効果: 変わらない見込み。どちらの形も、8.2 の責任の除外が履行を命じる命令を狭めない、と言う。
- 逆側:
  - 列の (a)〜(c) はどれも *liability* で始まり、(d) だけが *an order*（救済）になる。列の語の同類性から、(d) を「命令に伴う責任」と狭く読む余地が出る。別の文なら、その割れは無い。
  - 台帳の閉じた根拠の引用が崩れる: LH-103（`ACD-1.6-LEGAL-HOLES-CLOSED-2.md`）と LH-38（`ACD-1.6-LEGAL-HOLES-CLOSED.md`）は、8.2 の *"Section 8.2 does not limit an order to perform a covenant …"* の字を引く。採るなら 2 行を新しい字で当て直す（504）。
  - 試作 078（Codex・*"No exclusion or limitation in Section 8.2 restricts an order requiring performance of any covenant or undertaking here."*・議題 141 の G1〜G4 に無い）も同じ文を書き換える。組では片方しか採れない。
  - −4 語で小さい。採る理由は、自分の番号への参照の重なりを 1 つ減らすことにある。
- 当てる反例: Codex の効果の検査 100 本（001〜100 番）に *an order to perform* を retain に持つ検査は無い（0 本）。反例の担当には、上の (d) の狭い読みを当ててもらう。
- 採否: 未定（1.7 の採否の議題）。本文は、列の同類性の割れを測ってから決める（狭い読みが立つなら採らない）。

## 418. T583 —— Codex 134 の直しの形 —— §2.6 の例の列を並べ替える（1.7 の採否の議題の材料・議題 151 の条件 (d)・2026-12-23）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -1（本文が組ごとに空白区切りで数えた）。Codex 134 の後の形と同じ 14 語で、並びだけが違う。

- 前 *"Examples include omitting the author's name, modification, translation, combination with other material and model training."* → 後 *"Examples include omitting authors' names, modifying, translating, training models and combining with other material."*

- 出所: Codex 134（`docs/architecture/acd-1.7-trials/134-unforeseen.md`）の直しの形。議題 151（Check 468ao・型 (v)「直列のカンマの無い列の最後の項の *with X and Y*」・2026-12-23・5 / 0 / 0）の決定の条件 (d) で、議題 141 の動議の G3 の 134 をこの節に替える（採決の前の動議の直し）。
- なぜ: 134 の形 *"… combining with other material and training models."* では、*training models* が動名詞句（モデルを学習させること）とも名詞句（学習用のモデル）とも読める。そのため *combining with [other material and training models]* の 4 項の読みが、1.6 の *model training* より自然になる。並べ替えると、*training models* は動名詞の列の中ほどに来て動作と読め、最後の項は *combining with other material* だけになる（468ao が鳴らない）。
- 効果: 変わらない。前の文の同意は *"every act or omission … that would otherwise infringe them, whether foreseen or not"* で、例は網羅でない（1.12）。どの読みでもモデルの学習に同意している。変わるのは、モデルの学習が例として名指されると一意に読めること。
- 印: 1.6 草案に単独で当てて、134 と同じ語数（−1）。重なり 0（同じ文を書き換える議題 141 の組は 134 だけで、この節がそれに替わる）。
- 逆側:
  - 直列のカンマを戻す形（*…, combining with other material, and training models.*・±0）もある。ただし *training models* の名詞句の読みが残るので、並べ替えの方が強い。
  - 例の並びが 1.6（氏名・改変・翻訳・結合・学習）と変わる。並びに意味は無いが、1.6 との差として redline に出る。
- 採否: 未定（1.7 の採否の議題・議題 141 の動議の G3 に入る）。

## 419. T584 —— 議題 141 の発議 10・11 で、採る組の「後の字」を 1.6 へ戻した記録（2026-12-25・本文 27cebe）

**詰め直し**: 新しい語を足す試作ではなく、短縮の一部を 1.6 の字へ戻した記録である。戻したのは 29 か所・語数は +53（5,198 → 5,251）。

- **何をしたか**: 独立の読み手 2 体（opus と sonnet・模型）に「1.6 より狭くなる読みが在るか」だけを読ませ、読みを書けた短縮を 1.6 の字へ戻した。材料は `docs/architecture/acd-1.7-trials/narrowing-reads/`。発議 10 の (a)〜(d) は、機械層・統合・採掘・本文が読み直して見つけた。
- **丸ごと採らないことにしたもの**: この冊の §297・§315・§319・§320・§326・§328・§329・§332、7 冊目の §273 の第 1 組と §281、Codex の短縮の案 122・146。
- **後の字の一部だけを戻したもの（この冊の節）**: §293・§295・§296・§300・§313・§314・§325。各節の後の字は、戻した形に直してある。
- **後の字の一部だけを戻したもの（この冊の外）**: 元の記録は書かれたまま残す。採る字は次のとおり。

| 元の記録 | 条 | 採る字 | 戻した所 |
| :-- | :-- | :-- | :-- |
| 1.7 の試案 24（Codex・`docs/architecture/acd-1.7-trials/` の番号つきの file） | 2.2 | for any purpose, in any form (including source and object code), by any present or future means. | by any を残す |
| 1.7 の試案 49（Codex・`docs/architecture/acd-1.7-trials/` の番号つきの file） | 4.4 | Under this Dedication, the Dedicator's requests, preferences and expectations about Covered Material, however phrased, including for attribution or citation, constitute no condition, create no obligation and limit no permission. | attribution の句を主部に残し、condition・obligation・permission の 3 つを別々に否定する |
| 1.7 の試案 101（Codex・`docs/architecture/acd-1.7-trials/` の番号つきの file） | 1.2 | the material the Dedicator applied this Dedication to, in any form and medium, including each separable part but excluding this Dedication's text. | each を残す |
| 1.7 の試案 140（Codex・`docs/architecture/acd-1.7-trials/` の番号つきの file） | 4.2 | In particular, You need not know of or accept this Dedication, give attribution, reproduce notices, state changes, disclose source, license anything on any terms, | on any terms を残す |
| 1.7 の試案 143（Codex・`docs/architecture/acd-1.7-trials/` の番号つきの file） | 4.2 | The offer also binds and is made on behalf of everyone Section 7.2 names. It survives any transfer or the Dedicator's death or dissolution, | also を残す |
| 1.7 の試案 167（Codex・`docs/architecture/acd-1.7-trials/` の番号つきの file） | 7.1 | The Dedicator irrevocably makes this Dedication and intends others to rely on it. | intending を and intends に |
| 7 冊目 §285 | 5.1 | The Dedicator covenants not to impose, by contract, terms of service, acceptable-use policy, access condition, registration requirement or any other c … on of its being a Result, a condition, obligation, or restriction that this Dedication does not itself impose. | any other を残す |

- **戻さなかった 2 つ**: 2.1 の *co-owner*（§412・T577・発議 5）と 10.2 の *the time it is submitted*（§292・T458・発議 3）。どちらも読み手が狭い読みを書いたが、短縮ではなく、`ACD-1.6.known-limits.md` の項 22 と 21 が「次の版で取り上げる」と書いた直しである。狭くなる場面は、1.7 の変更の一覧に書く。
- **なぜ**: 動議は「同じ効果で短くする」と言う。1.6 の門は、一覧が書いた効果と本文の食い違いで落ちた。狭い読みを書けた所を「同じ」と一覧に書くより、字を戻す方が、説明しなくてよい差が減る。
- **逆側**: 短さでは負ける（オーナー 2026-12-14 の「同じ効果なら短い方」）。読み手は模型 2 体で、法律家ではない。「狭い読み」だけの問いなので、広がる読みの照らしではない。この問いの読みは 1 回で止めた。
- 採否: 採った（議題 141・5 / 0 / 0・2026-12-25）。

## 420. T585 —— §7.5 の「譲ると約束する」とも読める頭を、ほかの制限の約束と同じ *covenants not to* にする（+8・列にする T571 と組・1.8 の候補・2026-12-27）

**詰め直し**: 既存の文の書き直しで、新しい規律は足さない。頭の *covenants to … only subject to* を *covenants not to … any of the following, except subject to* に替え、対象を (a)〜(d) の列に置く（列は §406・T571 の形のまま）。正味 +8（88 → 96 語・空白区切り）で、T571 より 1 語多い（*not*）。語を減らせる所は、下の C（+4・列にしない）だけが見つかった。

- Before（1.7 草案の 7.5 の逐語・2026-12-27 に確かめた。1.6 は *"a claim that Section 2.5(b) would reach"* で 1 語多い）: *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches, or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches, an application on which a claim Section 2.5(b) would reach may be granted, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes, only subject to this Dedication."*
- After（形 B・推し）: *"The Dedicator covenants not to transfer, exclusively license, or grant a security interest in any of the following, except subject to this Dedication: (a) a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches; (b) a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches; (c) an application on which a claim Section 2.5(b) would reach may be granted; or (d) to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes."*
- 形 C（列にしない・+4・92 語）: *"The Dedicator covenants that, except subject to this Dedication, the Dedicator will not transfer, exclusively license, or grant a security interest in a Covered Right, …"*（対象の列は前の文のまま）。*the Dedicator* が 2 度出て、議題 141 が 5.1 で *covenants that it will not* を *covenants not to* に詰めた向き（T451）と逆になる。
- 何が割れるか: 頭の 12 語 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in"* は、譲る・許諾する・担保を付けるという**行いの約束**の形をしている。制限だと分かる *only* は 88 語のうち 84 語目に在る。
  - **草案の中の対照**: 制限の約束は、ほかの全部が消極の形で書かれている —— 2.5 *"covenants not to assert or exercise"*・3.1 *"covenants to make none"*・5.1 *"covenants not to impose"*・5.2・5.3・5.6 *"covenants not to assert"*。7.5 と同じ *covenants to* と動詞の形を持つのは次の 7.6 *"The Dedicator covenants to sign, on request"* だけで、そこでは本当に行いの約束である。同じ形が隣の条で逆の意味を持つ。
  - **読み違えの重さ**: 7.4 は受け手の誰もが *"every covenant and undertaking"* に頼れると言い、8.2(c) は 7.5 の違反の責任を上限の外に置き、8.2 の末の文は約束の履行を命じる命令を妨げない。「譲る約束」と読む人がいれば、その 3 つが付いてくる。
  - **読みの強さは弱い**（同じ重さで書く）: 文は譲る相手も代金も時も書かず、*only* が在り、7.2(b) は献呈者が選んで譲る場面を前提にしている。最後まで読めば制限だと分かる。直す理由は「誤った結論になる」ことより、「読み手が文を終わりまで持ち越してから頭へ戻って読み直す」ことに在る。
- なぜ承認の見込みに関わるか: Pamela Chestek 氏は別の提出について、解釈の規則に頼る前に、*"The better approach is to write a license that is clear on its face without ambiguity"* と書き（[原文](rounds/2026-06-license-review-mutual-drafting-and-canons-observed.txt#L181-L182)）、続けて、それは *"an impossibility"* だとも認めている。7.5 は、最後の 5 語が頭の動詞の意味を決める文である。OSI の決める側がこの文を名指したことは無い。
- 測り（2026-12-27・`measure_clause_overlap.py --compare` と `--guard`）: B は 5,143 → 5,151 語（条だけの数）、C は 5,147 語。どちらも重複 +0・条 +0・468u / 468d の目印の欠け 0・468r の語 0・新しく入った全称の句 0。効果を運ぶ語の差は 7.5 だけで、*only* 1→0・*except* 0→1・*not* 0→1（B は *any* 0→1 も）。7.5 を引く 7.2(b)・8.2(c)・10.4 の字は変えなくてよい。
- 採らない形:
  - A（*covenants not to transfer, … [前の列], except subject to this Dedication*・+1）: いちばん短いが、末の *except* が最後の対象（5.6 の素材の権）だけに掛かると読める。その読みでは Covered Right と特許を**一切譲れない**約束になり、前の文より重い割れを新しく作る。B は例外をコロンの前に置くので、列の全部に掛かる。
  - *covenants that any transfer … will be subject to this Dedication*: 結果を請け合う形になり、法がその国で後の権利者を縛らないとき、献呈者が従わせて譲っても違反になりうる。
- 当てる反例:
  - (1) 義務の中身が動かないか: 前は「譲るなら服させる」、後は「服させずに譲らない」。違反になる行いは同じ（服させない譲渡・独占的許諾・担保の設定）と読んだ。
  - (2) 救済: 消極の約束と積極の約束で、差止めと履行の命令の扱いを分ける法域が在るとされる。後の形で、服させる手続を**するよう**命じる道が狭まるか。この回は判決の写しで確かめていない。
  - (3) 列にする形の割れは §406 の (1)〜(3) がそのまま当たる（(a) の中の *that Section 2.5(b) reaches* の掛かり先は、前の文と同じだけ残る）。
  - (4) *subject to this Dedication* を「この献呈が許す場合を除き」と読む余地が、*except* と並んで強まらないか。前の *only subject to* にも在る読みで、2.1 の *"Subject to the exception that follows"* とは使い方が違う。
- 台帳: 7.5 の字を引く行の当て直しは §406 と同じ 3 行（LH-82・LH-110・LH-114）と、頭の *"The Dedicator covenants to transfer"* を引く LH-8（残る行）。1.7 の変更の一覧 1.7-51 は 7.5 を *"promises to transfer, license exclusively, or grant …"* と要約するので、1.8 の一覧では同じ向きに書き直す。
- 逆側: 語が増える（オーナー 2026-12-14 の「同じ効果なら短い方」と逆の向き）。固定に入る 1.7 の字ではなく、1.8 を開かなければ使われない。同じ割れは、このリポジトリに適用している 1.6 の 7.5 にも在り、凍結しているので直せない。法律家は見ていない。
- 採否: 未定（1.8 の候補）。1.7 が門を通れば、この文は出す版の字として残る。
