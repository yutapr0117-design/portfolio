# 守秘中の寄与 — 非公開で提出した差分の一部だけを製品に含めた場合

**差し替え検討先**　[KNOWN-LIMITS-DELTA.md L38](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/docs/architecture/acd-1.8-trials/KNOWN-LIMITS-DELTA.md#L38)。守秘の終了日を一つ持つ管理では、同時提出の二つの変更のうち、一方しか公開されないケースが隠れる。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L121-L128) · [§2.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L168-L182)

The contribution default does not spell out a special deferred clock for a confidential submission. Avoid assigning the draft’s public-inclusion test retroactively to that version.

**Trial 1.8**　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586)

Record submission and first qualifying availability with the contribution included. If a single confidential submission contains independent fixes A and B and only A ships, whether that counts as inclusion of the whole submission is a real scope question.

## 判定を分ける事実

A と B を別々に提出した対照では A の公開だけを認定する。一通で提出した場合に B まで適用済みかは未確定とし、提出時の権利と移転の履歴を保持する。

## 反対の読みと採否

提出単位説では未公開 B が巻き込まれ、全部取込み説では公開した A にも空白が生じる。識別できる部分ごとに時点を示す案を検討し、本文の既決事項にしない。

---

基準の main から語が動いた参照条は §1.11、§10.2、§10.4。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.9 97c36bb46c77261962f8fc0b7814cbffa4a80936d3f161bd9dbc8aa53252a9e7 -->
<!-- source 1.4 2.6 b5c12144c25867e6326798334a7fbfa7ce8d5b1791d0cdeec18546b3e174139a -->
<!-- source 1.8 1.11 a78a05e8223e8c3975f9e0846625445c3652b6c6eed816e9d6ea837bd2307fd0 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
<!-- source 1.8 10.4 e3024ccf21bf270b0c961ec12e28fba57a4df385d35a58218f9f91329966f385 -->
