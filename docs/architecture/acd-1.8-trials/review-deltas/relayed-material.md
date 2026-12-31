# 寄与の帰属 — 上流の既存コードを転送しながら自作テストを付けた投稿

**差し替え検討先**　[EXAMPLES.md L243-249](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L243-L249)。一通の投稿に転送部分と新規部分がある場合、投稿者を丸ごと献呈者または単なる中継者に分類できない。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L121-L128) · [§2.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L168-L182) · [§16.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L648-L661)

The earlier definition and notice provisions call for tracing the material actually submitted and the rights the sender holds. An upstream notice can identify the original release without documenting the sender’s test code.

**Trial 1.8**　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586)

Apply the pass-through exception to the material the sender only relayed with another person’s notice. Then evaluate the sender’s new tests on their own. A valid intake warning and intentional inclusion can matter to those tests even when the original code has its own notice.

## 判定を分ける事実

元の関数を表示付きでそのまま転送する場合と、関数に手を入れた場合で比較する。自作テストは両方で同じとし、関数の差分だけを再評価する。

## 反対の読みと採否

書式変換だけを変更と数えるかは未決。転送部分に新規の特許許諾が生じたと即断せず、どの素材を誰が献呈したかを行別に残す。

---

基準の main から語が動いた参照条は §1.11、§10.2、§10.4。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.9 97c36bb46c77261962f8fc0b7814cbffa4a80936d3f161bd9dbc8aa53252a9e7 -->
<!-- source 1.4 2.6 b5c12144c25867e6326798334a7fbfa7ce8d5b1791d0cdeec18546b3e174139a -->
<!-- source 1.4 16.2 82f491615ac5b656b530cd790cffe26479f10442b1110b0fcc49afc4943d09f1 -->
<!-- source 1.8 1.3 d1fb144a8f43e06b7d1b2879cc0fb5533d34c7feb00711e683da2c4705190933 -->
<!-- source 1.8 1.11 a78a05e8223e8c3975f9e0846625445c3652b6c6eed816e9d6ea837bd2307fd0 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
<!-- source 1.8 10.4 e3024ccf21bf270b0c961ec12e28fba57a4df385d35a58218f9f91329966f385 -->
