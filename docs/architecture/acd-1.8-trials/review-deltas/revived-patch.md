# 寄与の再提出 — 議論専用とした差分を後日同じ内容で再提出した場合

**差し替え検討先**　[EXAMPLES.md L39-45](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L39-L45)。内容のハッシュが同じという理由で古い除外を永久に引き継ぐと、提出者の新たな意思表示を見落とす。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L121-L128) · [§2.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L168-L182)

A maintainer’s change of mind does not turn an earlier discussion into an intentional submission for inclusion. A new act by the author is a different event even if the patch bytes match.

**Trial 1.8**　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586)

Create two intake records. On the second check purpose, authority, notice including the patent licence and any exclusion carried with the submission. A discussion label embedded in the patch can persist even when a label in an earlier thread does not.

## 判定を分ける事実

初回のスレッドだけに議論専用とある場合と、パッチ自体の先頭にも残る場合を比較する。再提出の時点に何が添付されていたかで除外の有無を調べる。

## 反対の読みと採否

再投稿者が保守者だけなら原作者の権限を別に確認する。二回目の成立から一回目の公開許可を遡って推定しない。

---

基準の main から語が動いた参照条は §1.11、§10.2、§10.4。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.9 97c36bb46c77261962f8fc0b7814cbffa4a80936d3f161bd9dbc8aa53252a9e7 -->
<!-- source 1.4 2.6 b5c12144c25867e6326798334a7fbfa7ce8d5b1791d0cdeec18546b3e174139a -->
<!-- source 1.8 1.11 a78a05e8223e8c3975f9e0846625445c3652b6c6eed816e9d6ea837bd2307fd0 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
<!-- source 1.8 10.4 e3024ccf21bf270b0c961ec12e28fba57a4df385d35a58218f9f91329966f385 -->
