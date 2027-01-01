# §7.2(b)　担保消滅後に別の資格で得た回収権限が旧担保の拘束を作るかを決める

[1.8 草案 §7.2(b)（L416–420）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L416-L420) · [新規基準 3](https://opensource.org/licenses/review-process)

担保設定時には行使権限がなく、消滅後に同じ銀行が別の委任で回収権限を得る例では、is or becomes の時間的な限界が不明である。

## 改稿候補

行使又は回収の権限が当該独占許諾又は担保権に由来する場合に結び付ける。

対象の句（改行と連続する空白は一つの空白として照合）

> if that licensee or secured party is or becomes entitled to enforce it or recover for its infringement against others;

置換案

> if that licensee or secured party is or becomes entitled, by virtue of that licence or security interest, to enforce it or recover for its infringement against others;

## 読みが変わる境界

- 完済で担保が消滅した後に別件の回収代理になっても、以前の担保だけから §7.2(b) の拘束を復活させない。
- 担保契約が債務不履行後だけ行使を認めるなら、その時点で同じ担保に由来する権限が生じる。権利の移転そのものの扱いは変えない。

## 採用した場合の代償

受け手は別契約による執行の委任まで捕捉する読みを失う。担保実行を表面上だけ別契約に分ける場合には実質的な由来の判定が必要になる。

---

ACD-VERB31-44 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +8 語（5,249 → 5,257 語）。草案への反映と変更一覧の更新は採決後。
