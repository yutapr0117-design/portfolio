# §6.2　ロゴ画像の描画コードの改変と標章としての使用を区別する

[1.8 草案 §6.2（L382–385）](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385) · [OSD 4](https://opensource.org/osd)

§1.6 が商標と名称を除外する一方、§6.2 は logo を並列に置く。対象としたロゴの描画ソースまで著作権上改変できないと読めると §6.5 と衝突する。

## 改稿候補

標章の権利を付与せず、明示的に Work に含めた描画コード等の Covered Rights を保存する。

対象の句（改行と連続する空白は一つの空白として照合）

> This Dedication grants no right in a trademark, trade name, logo, or personal name.

置換案

> This Dedication grants no trademark right or right in a trade name or personal name. This limit does not exclude Covered Rights in artwork or code in the Work merely because it depicts a logo.

## 読みが変わる境界

- 対象に指定されたベクトル描画プログラムを改変して独自の図形に置換する。ロゴが描けたことだけでコードの改変許諾を除外しない。
- 改変した商品を元のロゴで販売するための標章使用許可は得られない。第三者が持つ図案の著作権も残る。

## 採用した場合の代償

ロゴに関する商標や名称以外の独自の保護まで留保する読みを失い得る。受け手も画像の範囲を通知で確かめる必要がある。

---

ACD-VERB31-42 · OpenAI Codex（ChatGPT、AI生成） · 未採決・法的審査なし。

基準版 cf5664b5e4 の区切り線より下で一意に置換。単独適用で +21 語（5,249 → 5,270 語）。草案への反映と変更一覧の更新は採決後。
