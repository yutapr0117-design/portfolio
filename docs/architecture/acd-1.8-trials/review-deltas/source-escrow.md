# OSD 2 — ソースの預託先だけが編集可能な原本を持つ配布

**差し替え検討先**　[ACD-1.0.submission-osd.md L148](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L148)。編集原本を第三者へ渡した記録があっても、バイナリを受け取った人が原本を得られるとは限らない。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§4.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L226-L232) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L475-L478) · [§13.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L579-L580)

The source distribution grant, the absence of a duty to publish and the absence of continuing support answer three different questions. A deposit receipt is evidence of custody only.

**Trial 1.8**　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551)

A confidential escrow copy on its own may fail the availability limb of §10.2. Even where a separate public release already applied the instrument, a future insolvency trigger does not show that a recipient can obtain editable inputs today.

## 判定を分ける事実

バイナリ公開済みとし、生成器の入力を通常の利用者が今受け取れる場合と、倒産時だけ受け取れる場合を区別する。後者に現在の入手経路ありと記録しない。

## 反対の読みと採否

非公開の預託で公開済みバイナリの許しまで消すのも誤り。申請資料では許諾の対象と、入手できる版・経路・時点を別に記録する。

---

基準の main から語が動いた参照条は §4.2、§8.1、§10.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 4.2 5f758734dafdbc0133ec6dc6d5c07001fc01da994e099c4eae376edb0f6cfff7 -->
<!-- source 1.4 10.2 6b4c6734d51ed4bee55178525b5574a352657de79edef64196349f004ba2ff67 -->
<!-- source 1.4 13.3 ce455482c111758ff0593e16d8dc6e4322a8941c270f81e21e779f96d6259ed7 -->
<!-- source 1.8 2.2 d1a9d05d5cdeebdb4a48c303f47c2749307c33fb5ab898d75c1fba99b0695969 -->
<!-- source 1.8 4.2 48fee6e98548db9f77c8cdfc37570e52a26afc8f23321c25d78f25766204c170 -->
<!-- source 1.8 8.1 0cb4e1d97568f1603cff5792a3cf88c5fad5bd77b1270167ac8e0efe10588c08 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
