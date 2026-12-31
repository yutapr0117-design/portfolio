# B10・代替可能性 — 学習済みモデルの配布と第三者による別モデルの学習を分ける

**差し替え検討先**　[ACD-1.0.submission.md L222-223](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission.md#L222-L223)。MG0 との比較で、配布対象自体をモデルから学習用ソフトへ入れ替えると、出発点と出力側の許諾を同時に変えてしまう。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L109-L115) · [§8.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L411-L425)

The relevant edge runs from a particular Work to a feature of a later model or output. A grant over an already released model answers a different question unless it also covers that edge.

**Trial 1.8**　[§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84-L88) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272)

Hold the initial model M fixed as the Work. Distil N from M, then distribute N without M. First test a claim over a feature N learned from M. Repeat with an independently supplied feature. Re-run both on the actual competing text before claiming a difference.

## 判定を分ける事実

両方の候補で出発点を同じ M にする。M→N の許諾、受領条件、訴訟時の存続を別欄にする。M 自体の再配布だけの一致では代替と判定しない。

## 反対の読みと採否

相手の確定文が同じ範囲と限界で三点を充たすなら、名称や利用場面の説明差を理由に独自性を維持せず、§E.2 の取下げ判断に戻す。相手の現況はこの比較では認定しない。

---

基準の main から語が動いた参照条は §2.3、§4.1。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.7 52e1d6d1361435b82dae7136b35438ae28854c18044cad7c4b9f8cefca75a901 -->
<!-- source 1.4 8.4 ac19420f26e169c82ad1536b5274eeb3e2285073b5e9e43ca85be20b984a07f1 -->
<!-- source 1.8 1.8 50a5a87df9e2074bb14ebc724d5f5c9acea47e45a4d6eac54888a5322ea59616 -->
<!-- source 1.8 1.9 463c616641f1fa3f114082fe62cadf393ad3f6d7405147e1f4c86d90a3ba90d5 -->
<!-- source 1.8 2.3 6fa56909efa6de943a4ff6a6513477ad270ad22ef521e7930cb49ac70c6a2e04 -->
<!-- source 1.8 4.1 720800b05a1ca7f0eacb64d0b7ffa61185e63b654f833ccb0c7fe0c441f6fa15 -->
