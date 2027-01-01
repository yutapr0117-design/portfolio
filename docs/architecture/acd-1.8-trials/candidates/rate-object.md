# §5.5(b)　サービスの取得頻度制限が利用回数の上限に化ける余地を除く

[1.8 草案 §5.5(b)（L354–357）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L354-L357) · [OSD 1](https://opensource.org/osd)

rate of obtaining it の it をサービスや Work 全般と読めば、一度取得したコピーの実行回数にも上限が及ぶという議論が起こる。

## 改稿候補

供給者と対象物を明示し、§5.6 の取得後の自由と整合させる。

対象の句（改行と連続する空白は一つの空白として照合）

> except a term limiting only the rate of obtaining it.

置換案

> except a term limiting only how frequently that service supplies copies, subject to Section 5.6.

## 読みが変わる境界

- サービスが同じコピーを再配信する頻度だけを制限する場合は例外の候補になる。
- 一度得たコピーの起動を一日十回に制限したり、他者への転送回数を制限したりする条項はこの例外に入らない。

## 採用した場合の代償

how frequently は通信速度そのものを必ずしも含まない。帯域制御も含めたいかは別に判断する必要がある。

---

ACD-VERB31-96 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +5 語（5,249 → 5,254 語）。草案への反映と変更一覧の更新は採決後。
