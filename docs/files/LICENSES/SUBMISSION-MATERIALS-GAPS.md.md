---
file: LICENSES/SUBMISSION-MATERIALS-GAPS.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-26
canonical-ref: LICENSES/SUBMISSION-MATERIALS.md / LICENSES/ACD-1.0.against.md
---

# LICENSES/SUBMISSION-MATERIALS-GAPS.md

## What

**`SUBMISSION-MATERIALS.md` §1b「gap ごとに、ACD 自身はそれを果たしているか」の分冊（2026-12-17 新設）。** ACD が約束することごとに、作用として果たしているのか、明示しているだけなのかを分けた表と、その前後の段（`against.md` #269 (a)）。**送る文面ではない。** 末尾（2026-12-26）は、出す版を 1.7 か 1.8 へ替える日の当て直し —— どの表も持たなかった 3 行と、1.4 の §6.5・前文の理由の文に寄りかかる答えの一覧。

## Why

親の文書が byte の予算（Check 495・advisory 120,000）を 546 B 越えた（§1.550 の反映の 1 段で）。上限（160,000）の手前で分けた（2026-11-29 の OBJECTIONS、2026-12-03 の DEVICES の分冊と同じ型）。§1b は名で読む Check が無く、この冊を読む Check と道具は `SUBMISSION-MATERIALS*.md` の glob で分冊も読む（機械層の予行・2026-12-17）。

## How

小節を 1 字も変えずに移した（親から消した行が全部この file に在ることを突き合わせた）。親の §1 には同じ見出しと、ここへの指し先の 1 段を残した。OSI が求める項目の表（463b が「| 項目 |」で読む）と §0d（468 が「## 0d.」で読む）は親に残る。

## Constraints

- 貼れる英文を置かない（親と同じ・B14）。
- 逆側の列を落とさない。表は「明示しているか・作用しているか」の分類で、作用が法的に正しいことは示さない（B1）。

## Change impact

表の条番号は提出対象（`ACD-1.0.submission.md` の SUBMISSION-TARGET）の版に当てる。提出対象を替えた日に、条と引用を新しい版の本文で照らし直す（1.7 草案での行き先は末尾の節に在る。1.8 で本文が動いたら引き直す）。

## Audience-specific notes

- **オーナー**: 審査者が「この文書は約束を実際に果たしているか」を問うたときに引く表。親の §1 の要件表と合わせて読む。
- **実装者**: 行を足すときは、引用が提出対象の本文に在ることを同じ PR で見る。
