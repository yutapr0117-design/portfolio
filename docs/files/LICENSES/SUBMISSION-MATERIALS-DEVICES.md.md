---
file: LICENSES/SUBMISSION-MATERIALS-DEVICES.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-26
canonical-ref: LICENSES/SUBMISSION-MATERIALS.md / LICENSES/ACD-1.4.txt / LICENSES/ACD-1.0.gap-census.md
---

# LICENSES/SUBMISSION-MATERIALS-DEVICES.md

## What

**`SUBMISSION-MATERIALS.md` §1c の最後の小節「承認済みに無い仕掛けと、本文が述べる理由」の分冊（2026-12-03 新設）。** ACD-1.4 が承認済みのライセンスに無い仕掛け 8 つを、条・本文が述べる理由・承認済みとの比較・逆側の 5 列で並べた表と、「新しくない仕掛け」の段、「この表が establish しないこと」。Phipps 氏の *novel devices*（OSI の裁量）への備え。**送る文面ではない。** **2026-12-22 に末尾へ足した表**: 出す版を 1.7 か 1.8 へ替える日に、親の §1c の理由 6 つ・この表の 8 行・基準 8 条が引く 1.4 の文が 1.6 草案でどこへ行ったか（逐語）、理由がどう変わるか、直す所、逆側を並べた当て直しの表（issue 10147）。記録で門ではない。 **同じ日に足した 2 つ目の表**: 親の §1c の OSD 10 条の表と想定問答の OSD 逐条（`ACD-1.0.review-responses.md` §3）が、`ACD-1.6-CHANGELIST-3.md` の OSD 逐条の表と 1 つ目の表の外で引く 1.4 の文の、1.6 草案での行き先（issue 10574）。OSD 10 の行の「だけを除く」が 1.6 では言えないこと（5.4 の除外が 4 つ）を含む。 **2026-12-26 に末尾へ足した節**: 上の表と `ACD-1.6-CHANGELIST-3.md` の OSD 逐条の表が引く 1.6 の語のうち、1.7 草案に同じ字で無い 14 か所を 1.7 の語で引き直し、変更の項を 1.7 の一覧の番号へ当てた（issue 21585）。

## Why

親の文書が byte の予算（Check 495・advisory 120,000）の 8 B 手前（119,992 B）まで来て、別の AI の 1 行の link（+47 B）で advisory を越えるところだった。上限（160,000）の手前で分けた（教訓「肥大化は BLOCKING の手前で処理する」・2026-11-29 の OBJECTIONS の分冊と同じ型）。

## How

小節の 18 行を 1 字も変えずに移した（親から消した行が全部この file に在ることを突き合わせた）。親の §1c には同じ見出しと、ここへの指し先の 1 段を残した。OSD 10 条・新規ライセンスの基準 8 条の表と「足りないもの」は親に残る（472l が親の §1c の頭の FAQ の引用を名指しで読む）。表の数（141 本のうち 0 本・AI を名指す本は 0）は Check 476c が `SUBMISSION-MATERIALS*.md` の家族で census と照らす。

## Constraints

- 貼れる英文を置かない（親と同じ・B14）。
- 「承認済みとの比較」の数は census（`ACD-1.0.gap-census.md`）から導く。手で書き換えない（476c）。
- 逆側の列を落とさない。表は「新しい仕掛けには本文が理由を述べている」を示すだけで、理由が正しいことも、OSI が裁量をどう使うかも示さない。

## Change impact

表の条番号は提出対象（`ACD-1.0.submission.md` の SUBMISSION-TARGET）の版に当てる。提出対象を替えた日に、条と引用を新しい版の本文で照らし直す。 その日の直し先は末尾の当て直しの表に行ごとに在る。1.7 で本文が動けば、表の 1.6 草案の列をその版の語で引き直す。

## Audience-specific notes

- **オーナー**: 申請の日に *novel devices* を問われたときに引く表。親の §1c の OSD 10 条・基準 8 条の表と合わせて読む。
- **実装者**: 行を足すときは、引用が 1.4 の本文に在ること（470b）と、数が census と合うこと（476c）を同じ PR で見る。
