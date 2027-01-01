# §10.5(b)　再符号化で否定の範囲が変わる句読点の消失を許さない

[1.8 草案 §10.5(b)（L605–606）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L605-L606) · [新規基準 8](https://opensource.org/licenses/review-process)

words が同じでも、列挙を区切る記号が消えれば例外の範囲が変わり得る。変更された本文を同名で頒布できるかという識別上の問題になる。

## 改稿候補

再符号化の例外に語順と本文の句読点の保存を加え、同項冒頭が許す組版の変更と分ける。

対象の句（改行と連続する空白は一つの空白として照合）

> a re-encoding identified as such and leaving the words unchanged;

置換案

> a re-encoding identified as such and preserving the words, their order and the punctuation of the text;

## 読みが変わる境界

- UTF 変換で語句、順序、本文の句読点が保たれ、変換であると表示したものは引き続きこの例外で頒布できる。
- 変換で括弧の対が落ちて例外の境界が不明になった場合、語の一覧が同じでもこの例外には依拠できない。

## 採用した場合の代償

見た目が近い引用符への機械置換も対象外になり得る。マークアップ記号と本文の句読点を区別する作業が増える。

---

ACD-VERB31-100 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +7 語（5,249 → 5,256 語）。草案への反映と変更一覧の更新は採決後。
