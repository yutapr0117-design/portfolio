---
file: LICENSES/SUBMISSION-MATERIALS-DECIDERS.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-27
canonical-ref: LICENSES/SUBMISSION-MATERIALS.md / LICENSES/ACD-1.0.review-readings-10.md
---

# LICENSES/SUBMISSION-MATERIALS-DECIDERS.md

## What

**`SUBMISSION-MATERIALS.md` §1c の終わりの 2 小節「決める側の文に当てた有利な側」の分冊（2026-12-21 新設）。** 決める側の人（委員長・委員・OSI の役の人）がほかのライセンスの審査で書いた文のうち、ACD の設計（出力に請求を生じさせない・受諾なしに効く・更新の条項を持たない など）に有利に当たるものを、逐語の link と逆側つきで並べる。**送る文面ではない。どれも ACD を読んだ文ではない。**

## Why

親の文書が byte の予算（Check 495・advisory 120,000）の手前まで来た（2026-12-21 の小節で 118,956 B）。上限（160,000）の手前で分けた（教訓「肥大化は BLOCKING の手前で処理する」・2026-12-03 の DEVICES、2026-11-29 の OBJECTIONS の分冊と同じ型）。

## How

2 小節を 1 字も変えずに移した（親から消した行が全部この file に在ることを突き合わせた）。親の §1c には見出しと、ここへの指し先の 1 段を残した。引用は `rounds/` の写しの行へ link し、出どころの読みは `review-readings-10.md` の §1.551・§1.552・§1.555・§1.556。

## Constraints

- 貼れる英文を置かない（親と同じ・B14）。
- 各項の逆側を落とさない。ACD を読んだ文のように書かない。
- 引用は写しの行に当たること（472n・492 の型の照合）。行をまたぐ文は link の範囲もまたがせる。

## Change impact

項を足すときは、出どころの読みの節（`review-readings-*.md`）の「反映」の欄にこの file を書く（Check 501）。提出対象の版を替えた日に、項が引く ACD の条を新しい版の本文で照らし直す。1.7 草案での行き先は、冊の末の「出す版を 1.7 か 1.8 へ替える日の当て直し」の表に在る（2026-12-27）。上の項を足すか直すときは、この表の行も同じ PR で直す。

## Audience-specific notes

- **オーナー**: 申請の日に「この設計は前例があるか」と問われたときに引く材料。親の §1c の OSD 10 条・基準 8 条の表と、`SUBMISSION-MATERIALS-DEVICES.md` の仕掛けの表と合わせて読む。
- **実装者**: 決める側の人の役は `_lib_dossier` の名簿（DECIDERS・CHAIR_TERMS）で確かめてから書く。
