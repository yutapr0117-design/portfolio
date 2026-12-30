# OSD 3 — 差分だけを渡すとき再構築後の全ファイルに誰の許しが届くか

**差し替え検討先**　[ACD-1.0.submission-osd.md L149](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.0.submission-osd.md#L149)。修正差分に付けた表示を適用後のファイル全体に広げると、上流の権限まで変更者が処分したと読める。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§2.7](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L184-L188) · [§4.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L226-L232) · [§4.5](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L248-L255) · [§16.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L648-L661)

A modifier can distribute an adaptation. Notice placement and the modifier’s rights still bound what the modifier contributes. A patch format does not convey title to the context lines.

**Trial 1.8**　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§4.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L288-L291) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551)

Read the patch author’s notice against the identified insertions. A build tool reconstructing a file from that patch and a separate upstream copy supplies no new authority. A later release of the combined file can be a separate application event.

## 判定を分ける事実

同じ変更を文脈行ありの差分と文脈行ゼロの差分で配る。適用先・権利者・指定した追加行が同じなら、文脈行数だけで上流の権利処理を変えない。

## 反対の読みと採否

上流自身が同じ条文を適用済みなら根拠は二つある。改変可能性を認めつつ、変更者の表示だけで全体を再許諾できるとの説明を退ける。

---

基準の main から語が動いた参照条は §4.3、§10.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 2.7 1e7acdb00510df98dd32bd2aca63b223ce27e6deb7926258e12ed9a78d637ebb -->
<!-- source 1.4 4.2 5f758734dafdbc0133ec6dc6d5c07001fc01da994e099c4eae376edb0f6cfff7 -->
<!-- source 1.4 4.5 4cbff2a334f0ea71fc70e9b874ebc1be4c532d21caa73e7795b50ac679cc3e86 -->
<!-- source 1.4 16.2 82f491615ac5b656b530cd790cffe26479f10442b1110b0fcc49afc4943d09f1 -->
<!-- source 1.8 1.3 d1fb144a8f43e06b7d1b2879cc0fb5533d34c7feb00711e683da2c4705190933 -->
<!-- source 1.8 2.2 d1a9d05d5cdeebdb4a48c303f47c2749307c33fb5ab898d75c1fba99b0695969 -->
<!-- source 1.8 4.3 19d2e88cf049adeef0e93902662fa9aae58a7ac717ae36e5a07e3d4ecdddf496 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
