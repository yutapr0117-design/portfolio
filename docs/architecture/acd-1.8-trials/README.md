# acd-1.8-trials —— 1.8 の作業中の草案（門の済むまでの置き場）

**ここの草案は提出する本文ではなく、どの版の ACD でもない。法律家は見ていない。** 出す版は ACD-1.4、このリポジトリに適用している版は ACD-1.6。ACD-1.7 は 2027-01-03（UTC）の門の読みのために固定してあり（`LICENSES/ACD-1.7-GATE.md`）、ここはその 4 つの物（`ACD-1.7-DRAFT.txt`・`CHANGES-ACD-1.7.txt`・門の文・読み手への指示文）に触らない。

**1.2 と 2.2 の語の候補**: [`CANDIDATE-1.2-2.2-SOFTWARE-SOURCE.md`](CANDIDATE-1.2-2.2-SOFTWARE-SOURCE.md) は、主題の適格（B15）と OSD 2 の読みが同じ句を逆に引くのを、1.2 に 2 語を戻して切り離す案（+2・反例 2 回）。票の材料。

**なぜここに在るか**: オーナーの依頼（2026-12-28）「ルール改定もNickさんからの返信も待ちなのに、凍結して改善を終わりにしようとしないでください」を受け、1.8 を 1.7 の門を待たずに並行で開いた。`LICENSES/ACD-1.8-DRAFT.txt` に置くと「作業中の草案は 1 つ」を前提にした Check（468・470・460 (x) など）が鳴り、門の道具も止まる（機械層が試しの木で測った）。1.7 の門が済んだ日に `LICENSES/` へ移す。

**限り**: ここの草案は 468 系（語数・目印・引用と条の結び）の照らしを受けない。代わりに `measure_trial_book.py`・`measure_clause_overlap.py` で見る。

| file | 何か |
| :-- | :-- |
| [`ACD-1.8-DRAFT.txt`](ACD-1.8-DRAFT.txt) | 草案。固定した 1.7 の本文（commit 2b46b9f000）から版の字と識別子だけを替えて始めた |
| [`COMPARE-CONTRIBUTION-CLAUSES.md`](COMPARE-CONTRIBUTION-CLAUSES.md) | 票の材料: 寄与の条（1.11・10.4）を残す・縮める・外すの比べ。採った字ではない |
| [`COMPARE-SUCCESSOR-PATENTS.md`](COMPARE-SUCCESSOR-PATENTS.md) | 献呈した会社が合併したとき、相手の会社の特許をどう書くか —— 4 つの形を比べた票の材料（Claude Duet・#362）。採った字ではない |
| [`CANDIDATE-5.2-SPLIT.md`](CANDIDATE-5.2-SPLIT.md) | 5.2 の 94 語の文を割り、許しと放棄の掛かる先を決める候補と反例（Claude Duet・票の前）。採った字ではない |
| [`CHANGES-FROM-1.7.md`](CHANGES-FROM-1.7.md) | 1.7 からの変更の一覧（1 件ごとに条・語数・採った議題・材料の作成者）と採決の順 |
| [`CANDIDATE-5.6-OTHER-COPIES.md`](CANDIDATE-5.6-OTHER-COPIES.md) | 有料の役務の契約が、よそで得た Work まで縛れる読みを 5.6 で閉じる候補（+44 語・反例 6 回・Claude Duet）。採った字ではない |
| [`COMPARE-FALSE-AUTHORSHIP.md`](COMPARE-FALSE-AUTHORSHIP.md) | 他人が「自分が作った」と名乗ることへの異議を 6.3 で作者に残すかを、4 つの形と反例 3 回で比べた票の材料（Claude Duet）。勧めは字を変えず開示に立てること。採った字ではない |
| [`KNOWN-LIMITS-DELTA.md`](KNOWN-LIMITS-DELTA.md) | 1.8 の字が 1.7 の開示のどの項を閉じ・立て・言い換えを直させるかの作業の表（ドシエ）。開示そのものではない |
| [`COMPARE-SUBLICENSABLE.md`](COMPARE-SUBLICENSABLE.md) | 票の材料: 2.4 の *sublicensable, and transferable* を残す・外すの比べ。採った字ではない |
| [`SUBMISSION-SWAP-1.8.md`](SUBMISSION-SWAP-1.8.md) | 出す版を 1.4 から 1.8 へ替える日の順序と、同じ PR で替える提出の材料の一覧（ドシエ・議題 199）。いまは使わない |
| [`CANDIDATE-LETTERED-PARAGRAPHS.md`](CANDIDATE-LETTERED-PARAGRAPHS.md) | 10.2（384 語）と 10.4（339 語）の 1 段落を、語を足さずに記号つきの段落へ割る候補と反例（Claude Duet・票の前）。採った字ではない |
| [`RECHECK-CHANGE-LISTS.md`](RECHECK-CHANGE-LISTS.md) | 1.7 の変更の一覧 2 冊の全項を 1.8 の字に当て、誤りか不足になる項と直し・新しい項の英文の下書きを並べた作業の表（Claude Duet）。一覧そのものではない |
| [`COMBINED-OPEN-CANDIDATES.md`](COMBINED-OPEN-CANDIDATES.md) | 判断待ちの候補 8 つを一緒に当てた時の、ぶつかる所・決めた字・語数・反例 3 回（票の材料・[Claude Duet]） |
| [`CANDIDATE-6.4-PERFORMANCE.md`](CANDIDATE-6.4-PERFORMANCE.md) | 6.4 で、献呈者が持つ実演の権利まで渡せないと読める句を 3 語短くして閉じる候補と反例 2 回（票の材料・[Claude Duet]） |
| [`CANDIDATE-8.1-SEPARATE-CONTRACT-WARRANTIES.md`](CANDIDATE-8.1-SEPARATE-CONTRACT-WARRANTIES.md) | 8.1/8.2 と別契約の title・non-infringement・service-level 保証の境界を4ケースで再現する候補（OpenAI Codex · AI-generated・票の前）。採った字ではない |

**材料の作成者**: 候補の字の多くは OpenAI Codex（ChatGPT）が作った zip から来ており、取り込みと読みは Claude。模型が作り模型が読んだ物で、独立の審査ではない。変更ごとに作成者を一覧へ書く。

**変える手順**: 候補の字 → 別の読み手の反例 → 5 人の票（受け手が失う物を必ず書く）→ 語数を数えて一覧に行を足す（同じ commit で）。本文の単独編集者は本文の役。

**本文の外の比べ（2.2 の末文）**: [`COMPARE-UPSTREAM-RIGHTS-NOTICE.md`](COMPARE-UPSTREAM-RIGHTS-NOTICE.md) は、許諾が届かない素材を受け手に知らせるかを 4 つの形で比べた票の材料。
