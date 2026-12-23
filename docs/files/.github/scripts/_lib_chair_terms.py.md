---
file: .github/scripts/_lib_chair_terms.py
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-23
canonical-ref: .github/scripts/checks_license_quotation.py
---

# .github/scripts/_lib_chair_terms.py

## What

License Committee の委員長の在任の表 `CHAIR_TERMS`（人ごとの YYYY-MM の始まりと終わり・両端を含む）と、その根拠の注、発言の月の役と合わない「委員長」「chair」「元委員長」「のちの委員長」を拾う `chair_term_misses(files)`（Check 505 の本体）。

## Why

2026-12-23 に `_lib_dossier.py`（予算 975 の 973 行・Check 52）から逐語で移した。根拠の注は委員長が替わるたび、根拠を引き直すたびに伸びる（2026-12-22 にも Berkus 氏の任命の議事録と McCoy Smith 氏の役の出所で数行ずつ足した）ので、表と照合を 1 本の file にした。

## How

`_lib_dossier.py` が同じ名で re-export するので、Check 505（`checks_license_quotation.py` の `from _lib_dossier import chair_term_misses`）と、文書が名指す `_lib_dossier.CHAIR_TERMS` はそのまま引ける。Check 505 の ERROR の文と docstring、Check の地図の 505 の行は、直す先としてこの file を名指す。

## Constraints

- **委員長が替わった日に、根拠と一緒にこの file の表を直す**。直さないと Check 505 が偽 RED になる（境目の月は両方の人を許して止めない）。
- 根拠の注は、引用でない自署・議事録の動議・OSI の頁を分けて書く。読みなのは始まりの月など、確かめていない所を「読み」「推定」と書く。

## Change impact

表を広げると「委員長」と書いた文を誤りとして拾わなくなり、狭めると正しい文を拾う。形（`forms`）を足すと拾う数が増える —— 足す前に対象の冊の全数で、増えた拾いが正しい記述か誤りかを確かめる（2026-12-17 の注）。

## Audience-specific notes

- **監査人**: 移した 2 つの名の source は main と byte で同じで、`_lib_dossier.py` の残りも不変（AST で照らした）。Check 505 の入力の上位集合（LICENSES と docs の md 3,396 冊）に main の版と分けた版を当てると、両方とも拾い 184・誤り 0 で同じ。表の 1 人の始まりを動かした対照では結果が動く。

- 2026-12-23（機械層・consistency の時間）: どの型も名と日付を持つので、名か日付の無い行は型に当てずに飛ばす。Check 505 の時間は 1.04 → 0.25 秒。旧と新を、実の冊と差し込みの 9 行（在任の外・のちの・英文の役が先・「」の中・名の無い・日付の無い）で回し、拾った数（178）と誤りは同じだった。
