# B10・因果関係 — 学習を経たという履歴だけで後付けの特許機能まで数えない

**差し替え検討先**　[ACD-1.0.submission.md L214](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission.md#L214)。受益者の説明で「モデルを作った」だけを示すと、争われた機能がどこから来たかという必要な立証を飛ばしてしまう。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L388-L395) · [§8.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L411-L425)

The closing sentences of §8.4 qualify the beneficiary example. A model may result from training on a manual even though the claimed feature came entirely from a later plug-in.

**Trial 1.8**　[§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L370-L376)

Start with the claim limitation, then trace its implementation. If the manual neither teaches nor embodies the feature and the independent plug-in supplies it, processing the manual alone cannot establish §2.3(b). Recheck the separate Work route before excluding all cover.

## 判定を分ける事実

同じ重みから外付け部品だけを外す。問題の機能が消える場合も、教材に当該機能の教示があるかを再点検する。重みの一致だけを因果関係の証明に使わない。

## 反対の読みと採否

教示があれば実際に学んだ証明だけが道ではない。訓練量の少なさで除外せず、教示・実装・抽出・学習の各根拠が不明なら未判定と記す。

---

基準の main から語が動いた参照条は §2.3。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 8.1 af259dab9254a5ea997f8abe9f1c9e13b85a0a30e3814269f611bd51437c08cb -->
<!-- source 1.4 8.4 ac19420f26e169c82ad1536b5274eeb3e2285073b5e9e43ca85be20b984a07f1 -->
<!-- source 1.8 1.8 50a5a87df9e2074bb14ebc724d5f5c9acea47e45a4d6eac54888a5322ea59616 -->
<!-- source 1.8 2.3 6fa56909efa6de943a4ff6a6513477ad270ad22ef521e7930cb49ac70c6a2e04 -->
<!-- source 1.8 6.1 f2d49659a7206a9614f1518380ffe4b809432e455ef9cb34f542993018def8be -->
