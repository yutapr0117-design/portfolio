# 責任制限 — 通常過失による人身損害と同じ障害で起きた休業損害

**差し替え検討先**　[EXAMPLES.md L493-497](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L493-L497)。旧版の法律上免責できない場合だけという限定を試案へ持ち越すと、同じ事故の二つの損害を取り違える。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§14.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L585-L592) · [§14.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L594-L599)

The express personal-injury language in §14.1 is tied to whether applicable law permits exclusion. A label such as safety incident cannot decide the answer for every loss arising from it.

**Trial 1.8**　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L450-L458) · [§8.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476) · [§9.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L480-L485)

Section 8.2(a) expressly sets aside death or personal injury resulting from negligence. Pure downtime in the same incident needs its own route. Section 9.1 excludes §8, so the broad-permission rule does not decide the liability question.

## 判定を分ける事実

通常過失、詐欺なし、重過失なしとし、人身損害と別会社の純粋な休業損害を分ける。免責を許す法を仮定したときの人身損害の差を示す。

## 反対の読みと採否

免責から外れることだけでは賠償義務は成立しない。損害の分類・因果関係・強行規定を残し、現実の事案への結論にしない。

---

基準の main から語が動いた参照条は §8.1、§8.2、§9.1。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 14.1 a990b4e814c5347b786863be8b68367e2794df18d4b6b225ac9b45fed825b54f -->
<!-- source 1.4 14.2 e3c1064125bf42f73cea86ed4a8300568a85ae2c6948d61a4e4cddec2e825f93 -->
<!-- source 1.8 8.1 0cb4e1d97568f1603cff5792a3cf88c5fad5bd77b1270167ac8e0efe10588c08 -->
<!-- source 1.8 8.2 b197b4a2c85618e9bd7bb7e7061880e35708b0966666c90bc957dc02790710d8 -->
<!-- source 1.8 9.1 0b53abc0bb7f689f650e9cdf179b522b051a0a667a91e5e4c5555e83d3698950 -->
