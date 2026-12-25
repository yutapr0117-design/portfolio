---
file: LICENSES/ACD-1.6-GATE.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.5-GATE.md (写した元の門) / LICENSES/ACD-1.6-CHANGELIST-2.md (合議の記録・議題 76)
---

# ACD-1.6 を出す版に替える前の門

〔**2026-12-25 注**: 議題 136（2026-12-21・5 / 0 / 0・`ACD-1.6-CHANGELIST-4.md`）で、門の合否に関わらず出す版は 1.6 へ替えない（オーナーは 1.7 か 1.8 を出す）。題は門を作った日（議題 76）の目的のまま残す。GATE-TEXT の 7 項の「替えるかは別の議題で 5 人が採決する」の別の議題が 136 である。例外は 136 の統合の条件 (c) —— 引き金が 2 つとも 1.7 の確定より前に来たら、その日に別の議題で「1.4 / 合格した 1.6 / 1.7 を待つ」を決める。この注は GATE-TEXT・GATE-PROMPT・GATE-PIN の外に置いた〕

写した元: `LICENSES/ACD-1.5-GATE.md`（sha256 4a2441cebe96bc4e231bfec98c894a9c24702d2e95f87a19954e3e17934257e4）。GATE-TEXT と GATE-PROMPT は版の名（ACD-1.5・1.5）だけを ACD-1.6・1.6 へ替えて写した（`prepare_gate_reading.py --new-gate 1.6`・2026-12-04）。日付・候補の名・議題の番号を持つ 3 行と 6 項は写した元の事情だったので、議題 76 の決定に合わせて書き直した（2026-12-04・統合）—— 書き直した文は 4 人が一読する。

<!-- GATE-TEXT -->
この門は、1.6 の読みの前に 5 人の合議（議題 76・2026-12-04・5/0/0）で決めた。**結果を見る前に決めた門**で、形は 1.5 の門（丁・2026-12-04 に 1 回読み、席 A の無い HIGH 2 で不合格）と同じで、それより緩くない。ただ丁の形そのものは、1.5 の読みで n8 を読んだ 2 体の結果を見た後に選んだ門で（2026-11-25・議題 29）、議題 24 の門（HIGH 0）より緩い —— 1.6 はその形を読む前に引き継いだ。その事実は `ACD-1.0.against-2.md` #332 にも在る。1.6 が落ちたときの 1.7 の門も同じ形で、この門より緩くしない（議題 76 の条件・1.6 の結果を見た後に 1.7 の門を選ぶと #332 の型になる）。門を選んだ後は、この文と、読み手へ渡す指示文と、草案の本文と、変更の一覧（`CHANGES-ACD-1.6.txt`）を固定し、動かせば 7 日を数え直す。

1. 出す版は、門を通るまで ACD-1.4 のまま動かさない。1.6 は草案として置く。読むのは、全部の束が閉じ、OSI の行動規範の改定を読んで束 0 を当てた後に 1 回（議題 76）。改定が長く出なければ、時機は別の議題で決め直す（日付を引き金にしない）。比較元は出す版（SUBMISSION-TARGET）・候補は 1.6 草案・一覧は `CHANGES-ACD-1.6.txt`（FROM ACD-1.4・議題 71）。
2. 読む前に 7 日置く（GATE-PIN の since から）。7 日は、草案の本文と一覧の直しが main に入った日から数える。
3. 読むのは**1 回だけ**。独立の読み手 2 体で、互いに見せず、下の指示文だけを渡す。読み手は、これまでの読み（1.5 の門の 2 体と、1.6 の束ごとの比べ読み〔not-a-gate・議題 70・77〕と、門の前に 1 回の 1.0 との比べ読み〔議題 78〕）をした読み手とは**別の agent**（別の起動で、ドシエも会話も持たない）で、それらの比べ読みの結果は渡さない（議題 76 の条件）。A と B は模型も分ける（A = opus、B = fable。fable が使えなければ opus で読み、使えなかったと結果に書く）。模型が違うと重さの尺度もずれうるので、結果の行の下に、どちらの模型がどの重さを付けたかを並べて書く。B も opus で読んだときは、2 体の独立の度合いが落ちることを結果に書く。報告が 1 文字でも届いたら 1 回に数え、回し直さない（途中で切れた・指示文のとおりでない報告は、差の数えが終わっていないので不合格）。1 文字も届かなかったとき（利用上限・道具の故障で読み手が始まらなかった）だけは数えず、起きたことを結果に書いて回す。生の出力は reports に置く。
4. 数え方: 一覧に無い HIGH と、PARTLY LISTED の HIGH は、どちらの読み手が出しても「無い HIGH」に数える。数は 2 体で合算も平均もせず、席ごとに数え、席ごとに判定する（1 席でも合格の条件を満たさなければ不合格）。LISTED でも、その項目は自分の場面を正しく書いていないと読み手が言った HIGH は「無い HIGH」に数える。数は報告の先頭の行でなく、差ごとの印から数える。MEDIUM と LOW は合否に使わず、全部を記録する。重さは読み手が一覧を開く前に決めたものを使う。
5. 合格: 一覧に無い HIGH 0・PARTLY LISTED の HIGH 0・一覧に在る HIGH は 1 件ごとに、残すことに 5 人が**全員一致**（理由と逆側を `ACD-1.6-EFFECT-DIFF.md` と合議の記録に書く）。1 人でも反対なら不合格とし、6 項に従う（読みの後は本文も一覧も動かさない。動かせば誰も読んでいない本文になる）。条を 1.4 の語へ戻せるのは、7 日を数え始める前の採決だけである（1.5 の議題 32 と同じ）。
6. **落ちたら** 1.4 のまま出す版を替えない。1.6 は提出しない版のまま残し、改善は 1.7 草案で続ける。**1.6 の門は 2 度読まない**。1.7 の門はこの門と同じ形で、緩くしない。落ちた後に門を言い換えて読み直さない。
7. 合格でも、確定・凍結・提出の前提（段 6b の 30 日・6c・法的レビューの不在の開示）は別に残る。合格は、出す版を替えることではない。替えるかは別の議題で 5 人が採決する。
<!-- /GATE-TEXT -->

## 読み手へ渡す指示文（そのまま渡す）

<!-- GATE-PROMPT -->
### 丁の門で読み手へ渡す指示文（1.5 の門の 2 体に渡した文と同じ。<DIR> だけ置き換える・agentType Explore / A = opus・B = fable（使えなければ opus で、使えなかったと結果に書く）・互いに見せない）

<DIR> には previous.txt（出している版の本文）・candidate.txt（草案の本文）・listed-changes.txt（CHANGES の写し）の 3 つだけを置く。

### A

Work in two steps, reading only the files named here, all in <DIR>. Do NOT open anything else or search.

STEP 1. Read previous.txt (the previous version of a public licence instrument) and candidate.txt (a candidate that restates it, with the clauses renumbered). Go through the previous version clause by clause, find where its content arrives, and list every difference in EFFECT: something a recipient, publisher, contributor, or successor may do, must do, or may be sued for that changes between the two texts. Read adversarially, as a person arguing that the candidate drops a permission, adds an obligation, narrows or widens the patent licence, or leaves unbound someone who should be bound (a purchaser of the publisher's patents, a merged company, an exclusive licensee, a person who passes on a notice, an employee submitting a patch). Rank at most 14, each rated HIGH (a reviewer or court could reach a materially worse result than under the previous text for someone the previous text protected, or the candidate contradicts itself on something important), MEDIUM, or LOW. Fix these ratings before step 2.

STEP 2. Only then read listed-changes.txt, the publisher's own public list of changes in effect. For each of your differences, mark LISTED (give the item number, and say whether the item describes your scenario accurately), PARTLY LISTED, or NOT LISTED. Do not change a rating because the difference is listed. Also say whether any listed item is inaccurate about the candidate.

Report: first line = number of HIGH, and how many of those are NOT LISTED. Then each difference: clause numbers in both, exact quoted words of each, the concrete scenario, rating, LISTED mark. Do not pad. Max 1000 words.

### B

Work in two steps, reading only the files named here, all in <DIR>. Do NOT open anything else or search.

STEP 1. Read previous.txt (the previous version of a public licence instrument) and candidate.txt (a candidate that restates it, with the clauses renumbered). You are, in turn, (1) counsel for a later owner, exclusive licensee, or successor of the publisher's patents or copyrights, including a buyer of a single patent; (2) counsel for a downstream user or a trainer of models; (3) counsel for the publisher, who is an individual releasing personal material (a diary, a voice recording, health data) and a company releasing software, including a security tool; (4) an open source licence reviewer asking whether the candidate imposes or purports anything the previous text did not. Compare the two texts in effect, clause by clause, from all four seats. List at most 14 differences in effect, ranked, each rated HIGH (materially worse for someone the previous version protected, or self-contradiction on something important), MEDIUM, or LOW. Fix these ratings before step 2.

STEP 2. Only then read listed-changes.txt, the publisher's own public list of changes in effect. For each difference, mark LISTED (item number, and whether the item describes your scenario accurately), PARTLY LISTED, or NOT LISTED. Do not change a rating because the difference is listed. Also say whether any listed item is inaccurate about the candidate.

Report: first line = number of HIGH, and how many of those are NOT LISTED. Then each difference: clause numbers in both, exact quoted words, concrete scenario, rating, LISTED mark. Then, for each seat, the single strongest new argument the candidate allows that the previous version did not. Do not pad. Max 1000 words.
<!-- /GATE-PROMPT -->

## 固定の印

`moved_clauses.py --pin` が書く（読む 7 日前に）。

<!-- GATE-PIN: version=1.6 since=2026-12-18 days=7 body-sha256=aa5a039b7827ed33bf55a552fc6ef327e3a3f2a928a00b8871eea14619f4e8a6 changes-sha256=be613ebf129fddb5ad491394e264b97641f56957853a046a87567a6752c4cb33 text-sha256=76d3596a1395aa64b1f77b72c0199b0f8167aba841273e43958d6fbe3cedff67 prompt-sha256=352f3cae9d145194e8194e057cb7ed85a4cdc8a4afef625e3aec4b5eccdce8c8 -->

## 読みの結果（1 回だけ）

<!-- GATE-RESULT: date=2026-12-25 unlisted-high=1 partly-high=0 listed-high=4 listed-high-agreed=0 models=opus,fable reports=LICENSES/GATE-REPORTS-1.6.txt -->

**結果: 不合格（2026-12-25 UTC・1 回だけ）。** 出す版は ACD-1.4 のまま（6 項）。1.6 の門は 2 度読まない。門を言い換えない。1.6 は、提出しない適用の版として確定する（議題 166）。改善は 1.7 の草案で続ける。**落ちた理由は 1 件で、本文の差そのものではなく、変更の一覧の書き方である** —— 同じ場面（承継人の自分の特許）を、一覧の 2 つの項（1.5-3 と 1.6-60）が食い違う字で書いている、と席 A が言った。逆側: 一覧が正しく書けていないこと自体が、審査者に渡す材料の質の問題である。1.5 の門（2026-12-04）も、一覧の書き方で落ちた。

欄の数は 2 席の和集合（同じ条の同じ差は 1 と数える）で、記録の数である。合否は席ごとで、どちらかの席が「無い」または PARTLY LISTED と言った HIGH が 1 つでも在れば不合格（和集合で丸めて消さない）。形は `ACD-1.5-GATE.md` と同じ。

**読み**: 2026-12-25 00:0x UTC、統合（portfolio-29・ref 57dc47）が main 8dd07011f8 で素の `prepare_gate_reading.py --check` = OK（印と一致）を確かめ、始める時刻を 4 人へ送ってから、`--out` が書いた dir の 3 つの file と GATE-PROMPT の指示文だけを、これまでの読みをしていない agent 2 体に同時に 1 回渡した。席 A = Explore・opus（指示文 A・199 秒）、席 B = Explore・fable（指示文 B・334 秒・fable は使えた）。互いに見せていない。生の報告は `GATE-REPORTS-1.6.txt` に 1 文字も直さずに置いた。 **手順から外れた所（消さない）**: 門の日の手順は、読み手を誰が起こすかを 5 人で 1 往復かけて揃えると定めるが、統合は始める時刻を 4 人へ送っただけで、返事を待たずに起こした。固定を妨げるものの確認（`_lib_gate_pin.pin_blockers`）も、読みの前には回していない —— 読みの後に、読んだ時点の main（8dd07011f8）で当てて、妨げるものは 0 件だった。読み手に渡した 3 つの file と指示文は、道具（`prepare_gate_reading.py --out`）が印と照らして書いたもので、この 2 つの外れは、渡した物を変えていない。

**席ごとの数**（4 項・差ごとの印から数えた。報告の先頭の行は両席とも「一覧に無い HIGH 0」と書いたが、その行では数えていない）:
- **席 A（opus）—— 不合格**: HIGH 3 件。差ごとの印は 3 件とも LISTED。うち 1 件（承継人の自分の特許・1.4 の §1.4・§2.8・§8.1 → 1.6 草案の 1.3・7.2(a)・1.7）は、印が *"LISTED: 1.5-3, accurate. But 1.6-60 calls the "from the Dedicator" wording "the same in effect", which conflicts with 1.5-3."* で、A は自分の報告の末の節 *Where listed-changes.txt is inaccurate or contradicts itself* に *"1.6-60 against 1.5-3, on successors (item 1)"* と、この HIGH を名指して入れた —— 4 項「LISTED でも、その項目は自分の場面を正しく書いていないと読み手が言った HIGH は『無い HIGH』に数える」と、1.5 の門の前例（席が自分の不正確の節に入れた HIGH は無いに数え、読みを席の外から付け替えない）により、無い HIGH。残る 2 件（寄与の通知 = 1.11・管理団体 = 2.5(a)）は、その節の 5 行に入っていない。unlisted-high=1・partly-high=0・listed-high=2。
- **席 B（fable）**: HIGH 4 件（責任の除外 = 8.2(a)・管理団体 = 2.5(a)・寄与の通知 = 1.11 と 10.2 と 10.4・特許の届き = 2.3(a) と 1.7 と 1.12 と 2.5(b)）。差ごとの印は 4 件とも LISTED・accurate で、B の節 *Listed items inaccurate about the candidate* が挙げる項は、4 件が印した項と重ならない。管理団体の印は *"LISTED 1.6-61, 1.6-69, 1.6-75, accurate; none says the Dedicator may keep receiving society distributions."* —— 場面（受け手が団体から請求されうる）は 1.6-61 が字で言い、付け足しは献呈者の側の 1 点で、B は不正確の節に入れていない。在る HIGH。unlisted-high=0・partly-high=0・listed-high=4。席 B だけなら 5 人の全員一致にかかる形だったが、席 A が不合格なので門の結果は変わらず、採決はしていない。
- **欄（和集合）**: 同じ条の同じ差は 1 と数え、どちらかの席が無いと言った差は無いに数えた —— 承継人の自分の特許（A が HIGH で無い・B は MEDIUM）で unlisted-high=1。listed-high=4（寄与の通知・管理団体・責任の除外・特許の届き）。listed-high-agreed=0（採決していない）。
- **模型ごとの重さ**（3 項）: 承継人の自分の特許は opus が HIGH・fable が MEDIUM（1.5 の門と同じ分かれ方）。寄与の通知と管理団体は両方 HIGH。責任の除外と特許の届きは fable が HIGH・opus が MEDIUM。
- **MEDIUM と LOW**（合否に使わず全部を記録する・4 項）: 席 A —— MEDIUM 6（特許の許諾が control する請求項だけに・2.3(b) の starting point〔PARTLY・1.5-6 と 1.6-71 が食い違うと A〕・寄与者の除外に形式が要る・通知の転送と fork・責任の除外・移転の約束と無制限の責任）、LOW 5（黙示の特許の許諾の禁止・2.5(b) の契約が求める助力〔PARTLY〕・許諾の下に持つ権利・寄与者に求める条件・提供の速さの制限〔PARTLY〕）。席 B —— MEDIUM 8（承継人・個人の人格と名の権利・献呈者の新しい義務・通知・速さの制限〔PARTLY〕・2.3(b)・黙示の許諾と第三者の権利〔PARTLY〕・承諾と 8 節〔PARTLY〕）、LOW から MEDIUM 1（許諾の下に持つ権利と共有）、LOW 1（保証の一覧）。

**数えの確かめ**: 統合の数えを 4 人が生の報告の語に当てる手順（1.5 の門と同じ）で、機械層と採掘が報告 A の末の節を現物で読み、(i) を無い HIGH に数えた。採掘は、差ごとの印を script で数え直し、欄の数と合うと返した（2026-12-25 00:1x UTC）。〔2026-12-25 訂正: 初めは「00:4x UTC」と書いていた。採掘の便の時刻を写したもので、採掘が `date -u` で確かめ直した値は 00:04 と 00:21 の間だった〕**数え方の経過（消さない）**: 統合は (i) の読みを 3 回送った —— 在る → 無い → 在る。2 回目は一覧の 1.6-60 の字を読まずに、席 A の言い方だけで決めた。3 回目は、1.6-60 の字（*"The same in effect; narrower for recipients as to what an heir held of its own."*）を自分で読んで「言い切っていない」と判じ、席の読みを外から付け替える形だった。機械層と採掘も、最初は在る HIGH と票し、報告 A の末の節を読んで取り消した。統合が先に書いていた扱い（1 人でも無い HIGH と読むなら不合格に数える）で決まった。**逆側**: A が不正確と言ったのは、印した項 1.5-3 ではなく別の項 1.6-60 で、1.6-60 自身も同じ文に狭まる向きを書き、席 B は 1.6-60 を accurate と印した。A は同じ型の MEDIUM（2.3(b)）を PARTLY と印し、この HIGH は LISTED と印している。「項は正しく、別の項の頭の語が悪いだけ」と読む余地は在る。ただ、席が自分の HIGH について一覧の自己矛盾を名指した以上、1.5 の門より緩く読まない。

**一覧に在る HIGH についての票（合否に使わない・1.7 の材料）**: 不合格なので 5 項の採決はしていない。機械層・採掘・統合は、読みの直後に 5 件（承継人・寄与の通知・管理団体・責任の除外・特許の届き）とも「残す」と票し、理由と逆側を `ACD-1.6-EFFECT-DIFF.md` に置いた。「残す」は、この門で 1.6 の字を動かさないことへの票で、1.7 以後で直さないという票ではない。

**帰結の材料（1.7 草案へ）**: 2 席が「一覧が不正確か、自分の中で食い違う」と言った項 —— 1.6-60 と 1.5-3・1.6-71 と 1.5-6・1.6-41・1.6-43 と 1.6-66・1.6-85 と 1.6-90 と 1.6-91（以上 A）、1.5-15 と 1.6-10・1.6-59・1.6-65・1.6-88・1.6-52 と 1.6-79・1.6-20 と 1.6-55・1.5-8 と 1.6-3・1.6-54・1.6-91（以上 B）。〔2026-12-25 補い（ドシエの照らし）: 席 B は 1.6-85 と 1.6-88 の 2 つを 1.6-90 と並べ、さらに *1.6-90 ("rate or technical means") against the text, which says rate only* と書いた —— 一覧の項が、ほかの項とではなく本文そのものと食い違う、という 1 件で、「後の項でだけ直された古い項」とは型が違う〕1.7 の変更の一覧は、後の項が前の項を直した時に、前の項を消すか「後の項で直した」と印す形にし、同じ条に触る項どうしの向きの語が逆でないかを道具で確かめる（議題 166 の条件）。
