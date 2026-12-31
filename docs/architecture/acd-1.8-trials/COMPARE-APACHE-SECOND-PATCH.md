# ACD 1.8 と Apache-2.0　採用済みの寄与者が送った二件目の未採用差分は初投稿と同じか

1.8 の申請資料を作るための比較案。提出対象の変更や採決を意味しない。例は仮定で、実際の採用例や法律家の意見ではない。

## 条件を固定する

権利者が公開の提案 Q を意図的に送り、取り込まれない。二つの履歴で変えるのは、無関係な提案 P が同じ権利者から以前に取り込まれたかだけ。別契約・除外表示はなく、本人はプロジェクトの原許諾者ではない。

## どの文が結論を変えるか

- [Apache-2.0 原文](https://opensource.org/license/apache-2.0)　§1 は Contribution の提出と Contributor の成立を別に定義する。P の採用は後者の判断を動かす。§5 の提出条件だけで §3 の特許の対象が決まるわけではない。Q 単独の必然的な侵害と組合せによる侵害も分ける。
- **ACD 1.8**　事前の特許告知など §1.11 の要件を満たすと、公開の Q は §10.4 によりそれ自体で適用され得る。§2.3(a) の組合せについて未採用時は提出時点の本体を見る。先の P による身分取得を前提にしない。

## 反対例

同じ未採用差分を、初めて投稿した人と過去に別の変更が採用された人について比べる。前者では Contributor の定義、後者では当該差分が §3 のどの請求項に関わるかが問題になる。

別の採用実績があれば二件目にも特許許諾が当然に生じるとは断じない。ACD でも、告知や権限が欠ける投稿まで許諾に数えない。

## Reviewer note

Prior incorporation can settle who qualifies as a Contributor under Apache without settling which claims cover a later patch. Under the draft, inspect the submission of Q itself, then its combination baseline.

[1.8 main L98–112](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L98-L112) · [1.8 main L176–181](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L176-L181) · [#22414 L557–565](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L565)

[新規基準7](https://opensource.org/licenses/review-process) · [新規基準3](https://opensource.org/licenses/review-process) · 作成　OpenAI Codex（ChatGPT） · AI-generated
