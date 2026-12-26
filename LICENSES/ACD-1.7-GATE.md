---
file: LICENSES/ACD-1.7-GATE.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-GATE.md (写した元の門)
---

# ACD-1.7 を出す版に替える前の門

写した元: `LICENSES/ACD-1.6-GATE.md`（sha256 9d84aefac4356ccb9629cbf33b92b1e18ed83001f6c63730e9db17ff214472bb）。GATE-TEXT と GATE-PROMPT は版の名（ACD-1.6・1.6）だけを ACD-1.7・1.7 へ替えて写した（`prepare_gate_reading.py --new-gate 1.7`・2026-12-25）。日付・候補の名・議題の番号を持つ行は写した元の事情だったので、議題 179 と 173 の決定に合わせて書き直した（2026-12-25・本文）—— 書き直した文は 4 人が一読してから固定する。

<!-- GATE-TEXT -->
この門は、1.7 の読みの前に 5 人の合議（議題 179・2026-12-25・5/0/0・丙）で決めた。**結果を見る前に決めた門**で、形は 1.6 の門（2026-12-25 に 1 回読み、席 A の無い HIGH 1 で不合格）と同じで、それより緩くない。「1.7 の門も同じ形で、緩くしない」は、1.6 の結果を見る前の議題 76（2026-12-04）で決めてあった。ただ丁の形そのものは、1.5 の読みで n8 を読んだ 2 体の結果を見た後に選んだ門で（2026-11-25・議題 29）、議題 24 の門（HIGH 0）より緩い —— 1.7 もその形を引き継いだ。その事実は `ACD-1.0.against-2.md` #332 にも在る。1.6 の門と違うのは渡す一覧の書き方だけで（1.4 との最終の差で条ごとに書き直した・議題 173）、門の規則ではない。その書き直しは **1.6 の門の結果を見た後に決めた** —— 落ちた理由（一覧の項どうしの食い違い）を知ったうえで直した物である。直したのは落ちた項だけではなく、1.6 の一覧の 133 項の全部を 1.7 と 1.4 の字に当て直した。**1.7 の本文の採決（議題 141）も、同じ日の、結果の後である。** 採ったのは効果を変えない短縮が大半で（5,395 語 → 5,251 語）、1.6 の門の 2 席が HIGH と読んだ効果 5 つは動かしていない。1.7 が落ちたときの 1.8 の門も同じ形で、この門より緩くしない。門を選んだ後は、この文と、読み手へ渡す指示文と、草案の本文と、変更の一覧（`CHANGES-ACD-1.7.txt`）を固定し、動かせば 7 日を数え直す。

1. 出す版は、門を通るまで ACD-1.4 のまま動かさない。1.7 は草案として置く。読むのは、固定の印から 7 日置いた後に 1 回（議題 179 —— 時機は議題 76 の「別の議題で決め直す」に従って決め直した。OSI の行動規範の改定はまだ出ていない）。**7 日の間に OSI の規則の改定か、OSI からの返信が届いたら、門を読まずに止めて**、それを読んでから時機を決め直す（議題 179 の条件）。比較元は出す版（SUBMISSION-TARGET）・候補は 1.7 草案・一覧は `CHANGES-ACD-1.7.txt`（FROM ACD-1.4・議題 71・173）。
2. 読む前に 7 日置く。**7 日は、印を打った日（GATE-PIN の since・UTC）から数える。** 印は、草案の本文と一覧の直しが main に入り、かつ下の条件が全部そろうまで打たない。**印を打つ前に満たす条件**（議題 179）: 届いている PR・issue・zip の行き先が全部索引に在って、開いている分が 0 であること（議題 185: **2026-12-25 12:00 UTC までに届いた分**を数える。その後に届いた物は、固定する 4 つの物〔草案の本文・変更の一覧・この文・指示文〕の誤りを指すのでない限り、固定を待たせない。この読みは、初めの条件を決めた後に足した —— 別の AI の PR が 1 時間に 1〜2 本届き、1 本採るのに約 1 時間かかるので、0 の瞬間を待つと来ないことが在るため）／開示の一覧（`ACD-1.7.known-limits.md`）と台帳を 1.7 の字で読み直し、その直しが main に在ること／固定の commit で、整合の検査の全部と安全網の probe が緑であること。
3. 読むのは**1 回だけ**。独立の読み手 2 体で、互いに見せず、下の指示文だけを渡す。読み手は、これまでの読み（1.5 と 1.6 の門の 2 体ずつと、1.7 の採る組の比べ読み〔not-a-gate・議題 141〕と、本文が 1.6 より狭く読める所だけを探した 2 体〔narrowing-reads・議題 141〕と、一覧を見せない読み 3 体〔議題 173〕）をした読み手とは**別の agent**（別の起動で、ドシエも会話も持たない）で、それらの読みの結果は渡さない（議題 76 の条件）。A と B は模型も分ける（A = opus、B = fable。fable が使えなければ opus で読み、使えなかったと結果に書く）。模型が違うと重さの尺度もずれうるので、結果の行の下に、どちらの模型がどの重さを付けたかを並べて書く。B も opus で読んだときは、2 体の独立の度合いが落ちることを結果に書く。報告が 1 文字でも届いたら 1 回に数え、回し直さない（途中で切れた・指示文のとおりでない報告は、差の数えが終わっていないので不合格）。1 文字も届かなかったとき（利用上限・道具の故障で読み手が始まらなかった）だけは数えず、起きたことを結果に書いて回す。生の出力は reports に置く。
4. 数え方: 一覧に無い HIGH と、PARTLY LISTED の HIGH は、どちらの読み手が出しても「無い HIGH」に数える。数は 2 体で合算も平均もせず、席ごとに数え、席ごとに判定する（1 席でも合格の条件を満たさなければ不合格）。LISTED でも、その項目は自分の場面を正しく書いていないと読み手が言った HIGH は「無い HIGH」に数える。数は報告の先頭の行でなく、差ごとの印から数える。MEDIUM と LOW は合否に使わず、全部を記録する。重さは読み手が一覧を開く前に決めたものを使う。
5. 合格: 一覧に無い HIGH 0・PARTLY LISTED の HIGH 0・一覧に在る HIGH は 1 件ごとに、残すことに 5 人が**全員一致**（理由と逆側を合議の記録〔`ACD-1.7-CHANGELIST.md`〕に書く）。1 人でも反対なら不合格とし、6 項に従う（読みの後は本文も一覧も動かさない。動かせば誰も読んでいない本文になる）。条を 1.4 の語へ戻せるのは、7 日を数え始める前の採決だけである（1.5 の議題 32 と同じ）。
6. **落ちたら** 1.4 のまま出す版を替えない。1.7 は提出しない版のまま残し、改善は 1.8 草案で続ける。**1.7 の門は 2 度読まない**。1.8 の門はこの門と同じ形で、緩くしない。落ちた後に門を言い換えて読み直さない。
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

<!-- GATE-PIN: version=1.7 since=2026-12-26 days=7 body-sha256=24e7256c4b28fba7bf63e2e2d654f5a4e2ce4275076687b3f37747e170981e32 changes-sha256=fce50120526d437ea71a56cdfd7859e0b72b07eee645894b14adc507e864b222 text-sha256=4a6b92de552ffa731d29ea6041e4061ab3a782b9b166e39d718d4f6fee8787e1 prompt-sha256=352f3cae9d145194e8194e057cb7ed85a4cdc8a4afef625e3aec4b5eccdce8c8 -->

## 読みの結果（1 回だけ）

<!-- GATE-RESULT: none -->
