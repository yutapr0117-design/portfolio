# B15・対象適格 — ソフトウェアだけで完結する配布に学習やデータセットが必要か

**差し替え検討先**　[ACD-1.0.submission.md L232](https://github.com/yutapr0117-design/portfolio/blob/6d39c4a4ffffdc798ec4b2ad1dd8a94a64d91c23/LICENSES/ACD-1.0.submission.md#L232)。対象の列挙が消えると、旧版の software への説明をそのまま移せない。一般的な小さなプログラムで実際の許諾経路を示す必要がある。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L79-L82) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L226-L232) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L234-L240)

A program supplied as editable code and a compiled binary is within the express list of forms. Follow modification and redistribution without using the computational-use definition as a prerequisite.

**Trial 1.8**　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) · [§10.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L553-L555)

Use a command-line converter with no model, training data or network service. The grant names source and object code, modification and sale. A recipient can modify and redistribute the converter without an ML purpose. The general definition remains broad.

## 判定を分ける事実

同一の変換器から学習用データと学習機能を全て外し、修正、コンパイル、バイナリ販売を追う。各行為の根拠が学習専用の語を使わずに残るかを確認する。

## 反対の読みと採否

ソフトウェアにも使える実例は、広い対象が審査上受け入れられるという保証にならない。特定の配布で編集用ソースが入手できるかは OSD 2 で独立に検証する。

---

基準の main から語が動いた参照条は §4.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.3 294df6eeccabc675904a52ab07e9019933dfdbad7dfa1e30e47a6b6bcac4862f -->
<!-- source 1.4 4.2 5f758734dafdbc0133ec6dc6d5c07001fc01da994e099c4eae376edb0f6cfff7 -->
<!-- source 1.4 4.3 36dee2d46ee361052decd374313a0f4da6c79c21aa700001afa002289e7c9e63 -->
<!-- source 1.8 1.2 887078f978a543a9425967828f45cdfe705833b2639d490518ff3f88d402d027 -->
<!-- source 1.8 2.2 d1a9d05d5cdeebdb4a48c303f47c2749307c33fb5ab898d75c1fba99b0695969 -->
<!-- source 1.8 4.2 48fee6e98548db9f77c8cdfc37570e52a26afc8f23321c25d78f25766204c170 -->
<!-- source 1.8 10.3 6c91f849148825a0794207af372fbd73c5336e30caf00215ad76007c2bfc8ca8 -->
