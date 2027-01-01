# §4.2　単純に拒絶した受け手も後で同じ申込みを承諾できるようにする

[1.8 草案 §4.2（L277–289）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L277-L289) · [OSD 7](https://opensource.org/osd)

異なる条件を提案しても申込みは続くが、代案を出さず拒絶した後にミラーから取得する場合は再提示が必要かが残る。

## 改稿候補

拒絶後にも申込みが残ることと、拒絶それ自体が承諾にならないことを明記する。

対象の句（改行と連続する空白は一つの空白として照合）

> A response that proposes different terms does not end the offer.

置換案

> Neither rejection nor a proposal of different terms ends the offer. Rejection alone does not accept it.

## 読みが変わる境界

- 拒絶から半年後に別の配布者から入手して利用を始めた人は個別の再提示を待たずに承諾を検討できる。
- 拒絶しただけの人には拒絶の表示から義務が生じない。有効な承諾の要件は準拠法に残る。

## 採用した場合の代償

受け手は拒絶を将来にわたる確定的な離脱と主張しにくくなる。承諾を必要としない経路の許しには影響しない。

---

ACD-VERB31-36 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +6 語（5,249 → 5,255 語）。草案への反映と変更一覧の更新は採決後。
