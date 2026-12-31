# OSD 4 — ライセンスを文字列として組み込んだプログラムの改変

**差し替え検討先**　[ACD-1.0.submission-osd.md L150](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L150)。説明書とコードを別のファイルに置く例では、同じソースファイル内に規約表示の文字列がある場合を扱えない。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§10.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L492-L494) · [§16.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L669-L689) · [§16.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L696-L698)

Separate edits to executable logic from distribution of a modified instrument under its reserved name. The licence text rules address the latter even when the two travel in one source file.

**Trial 1.8**　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [§10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L605) · [§10.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L611-L614)

Section 1.2 expressly excludes the instrument’s text from the Work. Changing a branch in the display routine is different from changing permission words in a displayed licence. A wrapping-only edit has an express formatting safe case in §10.5.

## 判定を分ける事実

同じ画面で改行幅だけを変える、計算処理を変える、許諾語を削って元の名で再配布する、の三例を並べる。三例目だけ文書名の制限を照会する。

## 反対の読みと採否

ソースと同梱された全ての文字列を一律に除外しない。境界が曖昧なら表示される文書の変更と実行ロジックの変更を別の差分で示す。

---

基準の main から語が動いた参照条は §10.5。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 10.5 54c70208a2a6bad693fe7bd6187b69f63f9c922d185b08a70b78a74fb78e639d -->
<!-- source 1.4 16.4 31ef441fe55aab6eb0f3f92948eb6f3da115960b40ea64fa191d2a594adfed81 -->
<!-- source 1.4 16.6 b7b389e307893ada8ec8dabb63ecad04925249d0e4fe47f4c637f97242e46375 -->
<!-- source 1.8 1.2 887078f978a543a9425967828f45cdfe705833b2639d490518ff3f88d402d027 -->
<!-- source 1.8 10.5 37046d026b5cf8fa46e17f3353abf4b146d579c27801ad3f22a0a39a22b3c56b -->
<!-- source 1.8 10.7 4c4f64365f151f7d424345c717e4d9f03ffbebcaa4f70797e8995d01662a411d -->
