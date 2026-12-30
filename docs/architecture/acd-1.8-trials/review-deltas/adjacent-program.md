# OSD 9 — 外部ランタイムの参照だけで同梱物の識別義務が生じるか

**差し替え検討先**　[ACD-1.0.submission-osd.md L155](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L155)。同じ依存関係でも、利用者が別途取得する外部プログラムと、取込み用に届いた対象外の実体を配る場合で事実が違う。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L121-L128) · [§2.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L168-L182) · [§4.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L248-L255)

The identification undertaking concerns specified excluded submissions included with the Work. Permission to choose distribution terms does not itself answer whether a particular third-party file must be identified.

**Trial 1.8**　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586)

Section 10.4 also names material submitted for inclusion that never qualified as a Contribution. A dependency URL alone does not establish that the referenced binary was submitted or included. Trace the binary separately from the manifest.

## 判定を分ける事実

同じ依存先について、URL だけ、投稿されたが未同梱、通知不足で寄与にならず献呈者が同梱、を順に試す。三例目で識別義務を確認し、外部ソフトの利用条件と分ける。

## 反対の読みと採否

参照先の内容を自動的に同梱するビルドなら配布物の中を確認する。URL という表記だけで対象外とは結論しない。

---

基準の main から語が動いた参照条は §1.11、§4.3、§10.2、§10.4。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.9 97c36bb46c77261962f8fc0b7814cbffa4a80936d3f161bd9dbc8aa53252a9e7 -->
<!-- source 1.4 2.6 b5c12144c25867e6326798334a7fbfa7ce8d5b1791d0cdeec18546b3e174139a -->
<!-- source 1.4 4.5 4cbff2a334f0ea71fc70e9b874ebc1be4c532d21caa73e7795b50ac679cc3e86 -->
<!-- source 1.8 1.11 a78a05e8223e8c3975f9e0846625445c3652b6c6eed816e9d6ea837bd2307fd0 -->
<!-- source 1.8 4.3 19d2e88cf049adeef0e93902662fa9aae58a7ac717ae36e5a07e3d4ecdddf496 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
<!-- source 1.8 10.4 e3024ccf21bf270b0c961ec12e28fba57a4df385d35a58218f9f91329966f385 -->
