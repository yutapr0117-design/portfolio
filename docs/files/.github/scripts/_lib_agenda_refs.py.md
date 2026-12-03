---
file: .github/scripts/_lib_agenda_refs.py
audience: ai, human, auditors
last-updated: 2026-12-03
canonical-ref: .github/scripts/checks_license_references.py (471m) / LICENSES/ACD-1.5-CHANGELIST.md / LICENSES/ACD-1.5-CHANGELIST-3.md
---

# .github/scripts/_lib_agenda_refs.py

## What

Check 471m (ADVISORY) が使う読み口。「`ACD-1.N-CHANGELIST(-K).md` の議題 M」と、冊と議題を並べて名指す所が、その議題の行か見出しを持つ冊を指しているかを見る。

## Why

合議の記録の冊は、byte の advisory を超えるたびに分かれる（2026-12-03 に議題 0〜30 を 3 冊目へ移した）。移すと、他の冊や写しの canonical-ref が元の冊の議題を名指したまま古くなる。この名指しはどの Check も照らしていなかったので、緑のまま残った。2026-12-03 の実測では、GATE.md・写し 4 つ・OSI-APPROVAL-PLAN に古い名指しが在った。

## How

- `owned_agendas(text)` は冊が持つ議題を返す。数えるのは `| YYYY-MM-DD | M.` で始まる表の行と、「議題 M」を含む見出しだけ。本文の中の言及は数えない。
- `pairs(text)` は、冊の名と「議題 M」が同じ行の 60 字（議題が先なら 40 字）の内に並ぶ組を読む。
- `agenda_ref_problems(root)` は、git が追う `*.md` の全部を照らし、照らした数と古い名指しを返す。`docs/session-records/` は当時の記録なので外す。

## Constraints

- 冊の名を書かない「議題 N」（約 300 か所）は照らさない。どの冊かを言わないので、正しい冊を決められない。
- 名指しの後に議題を 2 つ以上並べた形（「議題 29 / 31」）は、最初の 1 つだけを照らす。
- 付表の見出し（「## 議題 47 の付表」）と、議題の名を持つ節の見出しは、見出しとして数える。2026-12-03 の誤検出 4 件はこの形だった。
- ADVISORY。門で固定した GATE.md は門の読みの後に直す。

## Change impact

合議の記録の行の形（`| 日付 | M.`）を変えるときは、`owned_agendas` を一緒に直す。冊を分けたら、この Check の warning に出た名指しを議題の行が在る冊へ直す。

## Audience-specific notes

- 実装者: 議題の持ち主は行と見出しだけで決める。本文の言及まで数えると、古い名指しが別の議題の文に触れただけで通る。
- 合議の参加者: warning に出た名指しは、議題の行が在る冊へ直す。冊の名を書かずに「議題 N」と書けば、この Check は照らさない。
