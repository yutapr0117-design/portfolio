# B10・追加許諾 — 任意選択の特許追補がミラーで外れたときに残る権利

**差し替え検討先**　[REVIEWERS.md L129-146](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/REVIEWERS.md#L129-L146)。短い追加許諾で同じ範囲を書けるとの反論に対し、追補が付いたか不明な場合と、付いた後に記録を失った場合を分けたい。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§4.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L257-L263) · [§8.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L397-L405) · [§8.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L411-L425)

A single instrument couples the express patent grant with the general licence. Failure to pass on a copy of the instrument is a proof problem. A release that never carried a proposed optional addendum poses a different issue.

**Trial 1.8**　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286)

Compare three releases with the same claimed feature. No addendum, a binding addendum with its copy later lost, and a binding addendum preserved throughout require separate evidence. Direct and durable language can be written into an addendum too.

## 判定を分ける事実

追加許諾にも同じ直接許諾・無条件・不終了の文を仮定する。付与時点の証明がそろえば、ミラーでファイルが欠けただけで ACD の法的優位を加点しない。

## 反対の読みと採否

追補の選択を忘れる実装リスクは実測が必要。書類の数だけで普及や確実性を主張せず、同等案の短さは採用に不利な材料として残す。

---

基準の main から語が動いた参照条は §2.3、§2.4、§4.1、§4.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 4.6 35db4888cbe35a7edc4fa8bed0eb6749290d904ab1b77fe79502acf457ef064d -->
<!-- source 1.4 8.2 fe1a06a0510e85ad0f6cd2b95c8bef712fb5269129247b0265242fe0191844a5 -->
<!-- source 1.4 8.4 ac19420f26e169c82ad1536b5274eeb3e2285073b5e9e43ca85be20b984a07f1 -->
<!-- source 1.8 2.3 6fa56909efa6de943a4ff6a6513477ad270ad22ef521e7930cb49ac70c6a2e04 -->
<!-- source 1.8 2.4 ffcc1d2c9a48bff4ab6f3a41099fed1e5a9160eb5b781bc95228466326dce804 -->
<!-- source 1.8 4.1 720800b05a1ca7f0eacb64d0b7ffa61185e63b654f833ccb0c7fe0c441f6fa15 -->
<!-- source 1.8 4.2 48fee6e98548db9f77c8cdfc37570e52a26afc8f23321c25d78f25766204c170 -->
