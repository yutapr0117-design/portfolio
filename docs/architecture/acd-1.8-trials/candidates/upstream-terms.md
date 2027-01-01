# §4.3　別ライセンスの改変部分と元の献呈部分を再配布時に区別する

[1.8 草案 §4.3（L291–295）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L291-L295) · [OSD 3](https://opensource.org/osd)

Those terms govern what You give の what は、渡す媒体全体とも新たに与える権利とも取れる。再配布者の条件が元の権利に及ぶと読むと、抽出した元コードの再利用が不明になる。

## 改稿候補

再配布条件の帰属を権利の出し手で区切り、元の不行使約束や放棄にも明示的に触れる。

対象の句（改行と連続する空白は一つの空白として照合）

> Those terms govern what You give and do not narrow what the Dedicator gives.

置換案

> Those terms govern Your grants without narrowing anything the Dedicator gives, including waivers and covenants.

## 読みが変わる境界

- 独自条件のプラグインと同梱しても、元の ACD 部分について献呈者が行った不行使約束は狭まらない。
- プラグイン作者の新規部分に対する権利まで ACD で当然に付与されるわけではない。

## 採用した場合の代償

媒体の売買契約など許諾以外の取引の扱いはこの文から読めなくなる。私的合意全般の無効を宣言する案ではない。

---

ACD-VERB31-95 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +1 語（5,249 → 5,250 語）。草案への反映と変更一覧の更新は採決後。
