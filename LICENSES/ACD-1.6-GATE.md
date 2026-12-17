---
file: LICENSES/ACD-1.6-GATE.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.5-GATE.md (写した元の門) / LICENSES/ACD-1.6-CHANGELIST-2.md (合議の記録・議題 76)
---

# ACD-1.6 を出す版に替える前の門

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

<!-- GATE-PIN: version=1.6 since=2026-12-17 days=7 body-sha256=54c6c39210515cf95eaa315d172e74d4cfc5698f7ff2c5b9aeda1836018877d2 changes-sha256=0df29c86466e2ed21345c271238359c63d5cca1efe433d504710dff8acc313db text-sha256=76d3596a1395aa64b1f77b72c0199b0f8167aba841273e43958d6fbe3cedff67 prompt-sha256=352f3cae9d145194e8194e057cb7ed85a4cdc8a4afef625e3aec4b5eccdce8c8 -->

## 読みの結果（1 回だけ）

<!-- GATE-RESULT: none -->
