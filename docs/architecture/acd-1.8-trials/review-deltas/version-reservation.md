# B12・版の再利用 — 前任者が使用済みの版番号だけを新識別子に流用できるか

**差し替え検討先**　[FAQ.md L410-416](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/FAQ.md#L410-L416)。版と識別子の組が新しいことと、双方がそれぞれ未使用であることは違う。引継ぎで照合単位が変わり得る。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§16.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L669-L689) · [§16.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L691-L694)

The Steward exception refers to prior publication by this or a former Steward and to drafts identified as such. A registry keyed only by the new pair cannot test each component’s history.

**Trial 1.8**　[§10.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L588-L605) · [§10.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L607-L609)

The words neither of which make two checks material. For reuse of the reserved name, test the version and the identifier independently against earlier non-draft publications by all Stewards. A fresh identifier does not cure a reused version.

## 判定を分ける事実

旧版番号と新 ID、新版番号と旧 ID、両方未使用、明示した草案だけでの使用を比較する。最初の二例を新しい組というだけで通さない。

## 反対の読みと採否

履歴に草案の表示が無い場合は例外を推定しない。役職の承継を示す証拠と、版の使用歴を示す証拠も分ける。

---

基準の main から語が動いた参照条は §10.5、§10.6。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 16.4 31ef441fe55aab6eb0f3f92948eb6f3da115960b40ea64fa191d2a594adfed81 -->
<!-- source 1.4 16.5 afdb2b04e4b769a2112352eb22cdfa08d1cce287588324b467249be2bb1d4296 -->
<!-- source 1.8 10.5 37046d026b5cf8fa46e17f3353abf4b146d579c27801ad3f22a0a39a22b3c56b -->
<!-- source 1.8 10.6 4118e749b86452a5a9e971e23409edefc11c0233389b2f3086e85a7c6273215c -->
