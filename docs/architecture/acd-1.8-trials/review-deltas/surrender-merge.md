# B4・共有持分 — 共有者の最後の一人が約束に拘束される前後の放棄

**差し替え検討先**　[ACD-1.0.submission.md L233](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission.md#L233)。三つの仕組みが並立する説明に、放棄だけが待つ具体例を入れないと、許諾まで待つとの誤解が残る。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§2.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L154-L158) · [§3.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L205-L208) · [§4.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L242-L246)

The grant does not wait for a finding on surrender. Section 3.1 contains no express holding rule keyed to a transfer of a co-owner’s share to another co-owner.

**Trial 1.8**　[§2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128-L138) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§2.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L240-L245) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424)

Assume surrender would shift A’s share to B. Track the exception for A’s share until every other co-owner has applied the instrument to its share or is bound under §7.2. In the meantime examine what A can license independently.

## 判定を分ける事実

二人共有で B の同意が必要という仮定は置かず、放棄による持分移動の有無だけを変える。移動がある場合だけ待機の条件を確認し、A の許諾権限は別途確認する。

## 反対の読みと採否

B が一部の権利についてだけ拘束される場合に十分かは留保する。共有者全員の許諾状態を A 一人から推定しない。

---

基準の main から語が動いた参照条は §2.1、§2.7、§7.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 2.4 ceaf6acc80b1251e23977430233ad47eb5333f94cd380c22e04d50b2afe5666f -->
<!-- source 1.4 3.1 5602dac5315379bad89d60151cb9223d7ee2068ba69e153f9d9141388ca80614 -->
<!-- source 1.4 4.4 7fd5c3de20e8e725b94468f557299c24cda088b7824c680a9ab11edc8d535e31 -->
<!-- source 1.8 2.1 3114c4b5b0675007fcf642b07b38fe7896c5e578d786a7adb1ac6e3c615a5cdb -->
<!-- source 1.8 2.2 d1a9d05d5cdeebdb4a48c303f47c2749307c33fb5ab898d75c1fba99b0695969 -->
<!-- source 1.8 2.7 c6c30cac8a52dd55f1db8c63d60238726e1a46274daf7f8fbd796fd1b010114a -->
<!-- source 1.8 7.2 0b78aa686391415e4aff93838204e698120f9289764125808706ae175f4ddf65 -->
