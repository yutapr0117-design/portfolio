# OSD 8 — 初回取り込み前後でホストが入れ替わるプラグインの特許範囲

**差し替え検討先**　[ACD-1.0.submission-osd.md L154](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L154)。製品から切り出した部品の複製許可だけを見ても、どのホストとの組合せが寄与者の特許許諾に入るかは決まらない。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§2.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L140-L141) · [§8.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L388-L395)

A separable part remains within the Work. Patent causation turns on subject matter as made available. The grant has no special first-inclusion snapshot for a contributed plug-in.

**Trial 1.8**　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586)

For a contribution dedicated solely through §10.4, §2.3(a) identifies the combination partner at first inclusion, or submission if never included. A later package name is irrelevant. A later host API outside that snapshot presents a distinct patent question.

## 判定を分ける事実

提出時 H0、初回取込み H1、再配布時 H2 とする。初回取込み済みなら H1、未取込みなら H0 を基準にする。プラグイン単体の許しは同じまま比べる。

## 反対の読みと採否

§2.3(b) の独立の経路は別途検討する。製品名による限定がないことだけで、組合せ対象を固定する実質上の影響を否定しない。

---

基準の main から語が動いた参照条は §2.3、§10.4。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 2.1 b246bf6b929a4c192b16d1414fba24bb83979ad4c96ae61a17f76224c8b641ec -->
<!-- source 1.4 8.1 af259dab9254a5ea997f8abe9f1c9e13b85a0a30e3814269f611bd51437c08cb -->
<!-- source 1.8 1.2 887078f978a543a9425967828f45cdfe705833b2639d490518ff3f88d402d027 -->
<!-- source 1.8 2.3 6fa56909efa6de943a4ff6a6513477ad270ad22ef521e7930cb49ac70c6a2e04 -->
<!-- source 1.8 10.4 e3024ccf21bf270b0c961ec12e28fba57a4df385d35a58218f9f91329966f385 -->
