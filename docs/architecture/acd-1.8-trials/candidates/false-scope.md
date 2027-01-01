# §6.3　虚偽の推薦文と同時に行った翻訳まで同意の外に出さない

[1.8 草案 §6.3（L387–391）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L387-L391) · [OSD 3](https://opensource.org/osd)

翻訳物に虚偽の推薦文を足したとき、§6.3 が当該表示のみを外すのか、同じ公開行為に伴った翻訳についても §2.6 の同意を外すのかが問題になる。

## 改稿候補

表示を伝える作品内の表現を含めて虚偽表示を外しつつ、独立の改変行為には同意を維持する。

対象の句（改行と連続する空白は一つの空白として照合）

> do not reach a false representation that the Dedicator authored, endorsed, approved, sponsored or is associated with a work.

置換案

> do not reach a false representation that the Dedicator authored, endorsed, approved, sponsored or is associated with a work. This exclusion extends only to the representation, including any part of the work that conveys it.

## 読みが変わる境界

- 技術資料を正確に翻訳し表紙だけに虚偽の推薦文を加えた。本文の翻訳まで当然に同意の範囲外とはしない。
- 訳語そのものが虚偽の推薦を伝える場合は表紙を消しても例外が残る。

## 採用した場合の代償

受け手は表示と本文が一体の場合に境界を判定する必要がある。献呈者は無関係な翻訳全体への異議をこの例外だけでは基礎付けにくくなる。

---

ACD-VERB31-43 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +16 語（5,249 → 5,265 語）。草案への反映と変更一覧の更新は採決後。
