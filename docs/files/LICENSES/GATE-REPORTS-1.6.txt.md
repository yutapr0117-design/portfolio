---
file: LICENSES/GATE-REPORTS-1.6.txt
audience: ai, 監査人, 第三者全般
last-updated: 2026-12-25
canonical-ref: LICENSES/ACD-1.6-GATE.md（GATE-RESULT の reports=）/ .github/scripts/_lib_gate_pin.py（report_problem）
---

# LICENSES/GATE-REPORTS-1.6.txt

## What

ACD-1.6 の門（`LICENSES/ACD-1.6-GATE.md`）の読み（2026-12-25・1 回だけ）で、独立の読み手 2 体（A・B）が返した**生の報告**。統合は 1 文字も直していない。足したのは、席の区切りの行と、模型・時刻・渡した dir の 3 つの file の名だけ。

## Why

GATE.md 3 項は「生の出力は reports に置く」と定め、GATE-RESULT の `reports=` はこの file を名指す。結果の欄の数（一覧に無い HIGH・PARTLY・一覧に在る HIGH）は、この報告の差ごとの印から数えた —— 数の根拠を後から誰でも照らせるようにするため。`_lib_gate_pin.report_problem` が、repo の中の非空のテキストであることを確かめる。

## How (usage)

- 席ごとに、報告の先頭の行（HIGH の数）ではなく、差ごとの印（HIGH / MEDIUM / LOW と LISTED / PARTLY LISTED / NOT LISTED）から数える（GATE.md 4 項）。
- 門は不合格だったので、一覧に在る HIGH を残すかの採決はしていない。数えと票の記録は `ACD-1.6-EFFECT-DIFF.md` と `ACD-1.6-CHANGELIST-5.md` の合議の記録に在る。この file には無い。

## Constraints

- **直さない**。誤字や誤りが在っても、それが読み手の出力である。読みは 1 回だけで、回し直さない（GATE.md 3 項）。
- 名を `ACD-` で始めない —— `glob("ACD-*.txt")` で拾う Check（441・472・453b・490・470）と、逐語の照合の元（`verify_dossier_quotations` の `LICENSES/ACD-*.txt`）に入り、読み手の文が引用の「原文」として数えられてしまうため（機械層の勧め・2026-12-03）。

## Change impact

- この file を消す・空にすると、GATE-RESULT の `reports=` が解けず Check 504 / 確定の道具が止まる。
- 1.6 の門を 2 度読むことは GATE.md 6 項が禁じる。次の版の門の報告は別の file に置く。

## Audience-specific notes

- **監査人**: 2 体の報告は互いに見せずに得た。A = Explore・opus、B = Explore・fable（使えなければ opus と結果に書く）。
- **ai**: ここの文は読み手の意見であって、本文（ACD-1.4 / 1.6 草案）の文ではない。条の中身を引くときは本文から引く。
