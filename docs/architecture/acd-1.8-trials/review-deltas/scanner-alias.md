# B11・識別子 — 大文字小文字の正規化と旧略称への変換を分離する

**差し替え検討先**　[ACD-1.0.submission.md L187](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission.md#L187)。識別子の大小を無視できることを根拠に、スキャナが短縮した文字列まで適用表示として認定する恐れがある。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§16.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L635-L646) · [§16.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L648-L661)

The 1.4 notice provision names the short form and a LicenseRef form. A recognition rule for that version is an unreliable template for a later identifier.

**Trial 1.8**　[§10.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L516) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551)

Test the notice as published, before any display alias. Lowercasing LicenseRef-Autonomous-Commons-Dedication-1.8 changes case only. Replacing the middle words with ACD changes the identifier. Check for an independent name-and-version notice before finding a gap.

## 判定を分ける事実

原データの完全形、小文字の完全形、短縮形だけ、短縮形に正式名と版を併記、の四入力で試す。識別子経路は前二件、最後は名称経路も読む。

## 反対の読みと採否

これは試案内の照合であり、SPDX の掲載や式の妥当性を証明しない。スキャナの別名表示しか残っていない場合は元の通知を探す。

---

基準の main から語が動いた参照条は §10.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 16.1 898d0a3ac8b8409e863af293bbe2f3fe201252ed36c025f611d1ea52027eb3b9 -->
<!-- source 1.4 16.2 82f491615ac5b656b530cd790cffe26479f10442b1110b0fcc49afc4943d09f1 -->
<!-- source 1.8 10.1 aa602ebd0491bb33cba078e1b7cda253fd65a7e95976008e591cdcf4b0c31603 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
