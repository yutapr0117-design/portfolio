# 倒産時の継続 — 管財人によるサービス停止と取得済みコピーの許諾停止

**差し替え検討先**　[EXAMPLES.md L87-91](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L87-L91)。倒産後の継続という一語で、既存の権利が持続することとホスティングが継続することを説明すると、供給を保証したように見える。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§2.8](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L190-L194) · [§2.9](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L196-L201) · [§13.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L579-L580)

The text resists suspension in insolvency while disclaiming a duty of continued availability. An officer’s appointment and a later transfer of rights are separate events to document.

**Trial 1.8**　[§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424) · [§7.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L426-L428) · [§8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458)

Track the officer under §7.2(d), the buyer under the applicable transfer limb, and the person holding yesterday’s copy under §4.1. Section 7.3 protects what was given on the instrument’s terms. Section 8.1 supplies no promise to keep a download endpoint operating.

## 判定を分ける事実

昨日ダウンロードした利用者と、今日初めて入手を試みる利用者を比べる。サービス閉鎖だけから前者の失効も後者の提供請求権も導かない。

## 反対の読みと採否

倒産手続で強行法が何を許すかは未確認。管財人への拘束、譲受人への拘束、役務継続をそれぞれ独立して照会する。

---

基準の main から語が動いた参照条は §4.1、§7.2、§7.3、§8.1。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 2.8 027dc1617ae78720e7430deb12eba2cbc55272deb352cf657d74a3994ac45349 -->
<!-- source 1.4 2.9 a93a98d751754dfffaf290373a2d80eedce782cc1d283bc8d71daf77e2e9c4cb -->
<!-- source 1.4 13.3 ce455482c111758ff0593e16d8dc6e4322a8941c270f81e21e779f96d6259ed7 -->
<!-- source 1.8 4.1 720800b05a1ca7f0eacb64d0b7ffa61185e63b654f833ccb0c7fe0c441f6fa15 -->
<!-- source 1.8 7.2 0b78aa686391415e4aff93838204e698120f9289764125808706ae175f4ddf65 -->
<!-- source 1.8 7.3 7c7dbbb74aa12d1451ac4d45dcaa1b03eea3ef3abe7184edfd62b1651342631e -->
<!-- source 1.8 8.1 0cb4e1d97568f1603cff5792a3cf88c5fad5bd77b1270167ac8e0efe10588c08 -->
