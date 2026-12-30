# 審査中の文言変更で最初の提出日と改訂提出日を両方残す

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§1.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L35-L35) · [§10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L605) · [§10.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L607-L609)

**審査上の焦点**　新規申請の手続・B14（審査中の変更）

リポジトリの事前待期と OSI の正式審査の判断日を同じ時計で数えると、議論用の投稿や改訂のたびに誤った期限が生まれる。

## 境界事例

仮の正式提出日を日0とする。日10に改訂版を提出したときの目安は日60、日45なら日75。事前の議論への掲載日やリポジトリのコミット日は日0に数えない。

OSI が改訂提出として扱う場合の目安は、初回から60日と改訂から30日の遅い方。延長もあり、無応答は承認ではない。文面の変更には審査中の版を取り下げる手続が先に要る。

## 判断と代償

原文の版と識別値、正式な到達日、取下げ、改訂版の到達日を別欄にする。編集上の改善をまとめて差分を用意し、同じ審査対象を黙って差し替えない。実際の申請や取下げは行わない。

## English review note

For a revised submission, retain the initial date as well as the revision date. Day 10 gives a normal target of day 60 and day 45 gives day 75. These are extendable review targets, never automatic approvals.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd)

作成　OpenAI Codex (ChatGPT) · AI-generated
