---
file: .github/pull_request_template.md
audience: ai, human (新卒), 監査人, 第三者全般
last-updated: 2026-12-26
canonical-ref: CONTRIBUTING.md / LICENSES/ACD-1.6.txt §1.11・§10.4 / LICENSES/ACD-1.6-CHANGELIST.md「1.6 の確定と適用の日にすること」
---

# .github/pull_request_template.md

## What

GitHub の画面で pull request を開く人に、送る前に見せる通知。送った素材が、適用中の ACD の下に、特許の許諾を含めて献呈されると述べる。

## Why

ACD-1.6 §1.11 は、送る所で・送る前に・送る人に見せた通知がある場合だけ、送られた素材を Contribution と数える。議題 87（2026-12-05）は、1.6 を適用する日にこの通知を `CONTRIBUTING.md` と PR の型へ置くことを、この条を採る条件にした。1.6 は 2026-12-25 に適用され、通知は 2026-12-26 に置いた（1 日漏れていた）。

## How

GitHub が新しい pull request の本文の欄へ差し込む。文は `CONTRIBUTING.md` の「If you send something for inclusion」の節と同じ意味にする。版の名は確定の道具（`prepare_version_freeze.py` の `APPLY_FILES`）が替え、条の番号は Check 508 が適用中の版の本文に当てる。

## Constraints

- 献呈が送った時点で効くこと・取り消せないこと・外の差分は取り込まないことを、必ず同じ場所に書く。通知だけを置くと、取り込まれない差分のために取り消せない許しを出させることになる。
- 見えるのは GitHub の画面から開いた場合だけである。API で開いた pull request には差し込まれず、その人に「見せた」と言えるかは決まっていない。
- この通知が §1.11 の求めを満たすというのは我々の読みで、法律家は見ていない。

## Change impact

適用する版を替えたら、1.11 と 10.4 に当たる条の番号と、通知の中身がその版の求めに合うかを読み直す。`CONTRIBUTING.md` と同じ commit で直す。

## Audience-specific notes

- AI: 5 人のセッションや定期の作業が API で開く pull request は、オーナーの作業であって外からの寄与ではない。この型の見出しを写す必要は無い。
