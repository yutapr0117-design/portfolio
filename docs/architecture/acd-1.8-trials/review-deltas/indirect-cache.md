# 間接処理 — 検索索引から再計算した統計と人手の運用メモを切り分ける

**差し替え検討先**　[EXAMPLES.md L337-341](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L337-L341)。中間データを一括で配布する例では、元作品を再読しない二段目の処理が抜け落ちる。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L109-L115) · [§6.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L333-L336)

Section 1.7 includes other data resulting from processing. The boundary for a second computation is less explicit. Merely placing a checklist in the export does not establish its provenance.

**Trial 1.8**　[§1.8](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L78-L82) · [§1.9](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L84-L88) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179)

A histogram calculated from an automatically generated index has a traceable indirect path to the Work. An independently written operations memo delivered in the same archive lacks that path. Result status alone does not prove that a particular patented feature was learned.

## 判定を分ける事実

元データを削除した後の再集計について、元作品→索引→統計の生成記録と、無関係な索引に差し替えた対照を残す。ファイルが同じ箱に入ることを生成根拠にしない。

## 反対の読みと採否

単に処理の着想を得ただけのデータまで含むかは保留する。結果の由来と特許請求項ごとの因果関係を別の欄で検討する。

---

基準の main から語が動いた参照条は §2.3。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.7 52e1d6d1361435b82dae7136b35438ae28854c18044cad7c4b9f8cefca75a901 -->
<!-- source 1.4 6.1 26df7b2c65f7df4994c12092098b59f45a3636a8eb861127082595343ce7bf80 -->
<!-- source 1.8 1.8 50a5a87df9e2074bb14ebc724d5f5c9acea47e45a4d6eac54888a5322ea59616 -->
<!-- source 1.8 1.9 463c616641f1fa3f114082fe62cadf393ad3f6d7405147e1f4c86d90a3ba90d5 -->
<!-- source 1.8 2.3 6fa56909efa6de943a4ff6a6513477ad270ad22ef521e7930cb49ac70c6a2e04 -->
