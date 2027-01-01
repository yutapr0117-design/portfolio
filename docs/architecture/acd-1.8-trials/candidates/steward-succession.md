# §10.6　管理者が同じ地位を二度譲った場合に新版を公表できる人を定める

[1.8 草案 §10.6（L612–614）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L612-L614) · [新規基準 1](https://opensource.org/licenses/review-process)

last assignee を日付だけで決めると、譲渡後に同じ職を別人へ譲る文書を出した場合に最新の日付が優先すると読める。

## 改稿候補

最初の公表者から順に、譲渡時にその地位を有する人による譲渡だけをたどる。

対象の句（改行と連続する空白は一つの空白として照合）

> or, following assignment, the role's last assignee from the role's holder.

置換案

> or, following assignment, the last assignee in an unbroken chain of assignments starting with that person, each made by the holder of the role at the time of assignment.

## 読みが変わる境界

- 甲から乙への有効な譲渡後に甲が丙にも譲ったと述べても、再取得がなければ後の文書だけで丙には移らない。
- 乙が正式に甲へ戻した後なら、甲から丙への連鎖は成立し得る。§10.5(c) の版番号等の要件は別に満たす。

## 採用した場合の代償

受け手は古い譲渡までたどる負担を負う。記録欠落時の代替管理者は設けず、既存の Work への許諾も更新しない。

---

ACD-VERB31-50 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +18 語（5,249 → 5,267 語）。草案への反映と変更一覧の更新は採決後。
