# B7・支配の単位 — 販売だけ許諾できる日に製造の特許許諾まで示せるか

**差し替え検討先**　[EXAMPLES.md L67-73](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L67-L73)。関連会社から得た権限を有無だけで管理すると、一つの請求項に対する行為別の許諾範囲を見落とす。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L388-L395) · [§8.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L427-L433) · [§8.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L435-L443)

Section 8.5 tests the ability to grant these licences. The text gives less explicit guidance on splitting authority between acts. Ownership is also a separate path in §8.1.

**Trial 1.8**　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§2.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L190-L229)

Suppose the Dedicator never owns the patent. A parent authorises a royalty-free transferable licence to sell, on all required terms, but retains manufacture. Section 2.3 tests control for each act. Record manufacture separately if that authority arrives later.

## 判定を分ける事実

販売には全条件での授権があり、製造だけに対価が要る日を置く。翌日に製造の対価条件を外す。製造許諾の根拠が初めて確認できる日を販売の欄から転記しない。

## 反対の読みと採否

後発権限が過去の行為を救うかは別の問い。過去の製造を自動で許諾済みにせず、非所有者の執行権に基づく不行使の約束も別欄にする。

---

基準の main から語が動いた参照条は §1.7、§2.3、§2.4。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 8.1 af259dab9254a5ea997f8abe9f1c9e13b85a0a30e3814269f611bd51437c08cb -->
<!-- source 1.4 8.5 e3c5a18b0b689682bb3a68f4dabee98d77b0d6d41ffe1b17837fe96fd3187540 -->
<!-- source 1.4 8.6 5f37aa73b066b46b8b5295be5a39b15d07bd7d7fd2cef8ce90d338ae4a868937 -->
<!-- source 1.8 1.7 9fda38a23a97fb4416cd55f898b93037a45bccfc191bc6e5564e7358f1dd63c4 -->
<!-- source 1.8 2.3 6fa56909efa6de943a4ff6a6513477ad270ad22ef521e7930cb49ac70c6a2e04 -->
<!-- source 1.8 2.4 ffcc1d2c9a48bff4ab6f3a41099fed1e5a9160eb5b781bc95228466326dce804 -->
<!-- source 1.8 2.5 7f464a5bbf59951a25ec333c2c38f2971d2fb74b0733bba5fd2d5649df947e23 -->
