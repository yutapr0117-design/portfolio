# B1・借りた権利 — 原権利者が再許諾の対価を後から免除した場合

**差し替え検討先**　[ACD-1.0.submission.md L238](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission.md#L238)。holds の解釈を一つに決めても、借りた権利の放棄と後から与えられる再許諾権限の関係は決まらない。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L91-L100) · [§2.7](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L184-L188) · [§3.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L205-L208) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L222-L224)

The general definition and grant use holdings without a distinct copyright-side payment test. The question whether the licensee holds a relevant right precedes the effect of its source licence.

**Trial 1.8**　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L64) · [§2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128-L138) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229)

Assume the interest is a Covered Right held under a licence. Section 2.1 spares that interest. For §2.2 remove the upstream payment trigger and test again for a breach of any remaining obligation. Section 2.5(a) requires its own analysis.

## 判定を分ける事実

対価のみ、対価と承認義務の両方、どちらもない、の三契約を比較。対価免除後にも承認義務が残る契約を許諾可能と自動判定しない。

## 反対の読みと採否

控除されるのは借りた権利の範囲である。自作の追加部分と原権利者の部分を分け、既往の配布に遡る効力は法的審査の問いに残す。

---

基準の main から語が動いた参照条は §1.6、§2.1。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.5 369a752c9655d9478c744ef7c23ec6aae952dece055bab4175c32bb8cb7583f4 -->
<!-- source 1.4 2.7 1e7acdb00510df98dd32bd2aca63b223ce27e6deb7926258e12ed9a78d637ebb -->
<!-- source 1.4 3.1 5602dac5315379bad89d60151cb9223d7ee2068ba69e153f9d9141388ca80614 -->
<!-- source 1.4 4.1 9135729b4b70536c691b3a85b93f04b684d83b159af4af36bce6ed62474b4aa6 -->
<!-- source 1.8 1.6 32a24ce928d5501358c96b146cf6beb499ad1b8ec3cf133f0f45ada245e96f88 -->
<!-- source 1.8 2.1 3114c4b5b0675007fcf642b07b38fe7896c5e578d786a7adb1ac6e3c615a5cdb -->
<!-- source 1.8 2.2 d1a9d05d5cdeebdb4a48c303f47c2749307c33fb5ab898d75c1fba99b0695969 -->
<!-- source 1.8 2.5 7f464a5bbf59951a25ec333c2c38f2971d2fb74b0733bba5fd2d5649df947e23 -->
