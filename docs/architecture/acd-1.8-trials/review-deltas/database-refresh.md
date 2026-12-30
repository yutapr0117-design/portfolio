# B9・更新データ — 再抽出の自由を将来追加される行への自動適用と混同しない

**差し替え検討先**　[EXAMPLES.md L121-127](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L121-L127)。同じ URL の定期収集では、昔の行を何度取得できるかと、明日追加される行が適用対象かを分ける必要がある。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L79-L82) · [§2.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L140-L141) · [§7.1](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L376-L378) · [§7.2](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L380-L383)

Repeated extraction of the covered catalogue is express. That tells us little about whether the original notice also identifies a later release or supplier data introduced in it.

**Trial 1.8**　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) · [§1.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L57-L64) · [§1.12](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113-L121) · [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551)

Treat each addition as material with its own application time. Keep a stable row, a newly dedicated row and a newly imported row with an earlier narrow exclusion separate. The definition of Covered Rights does not turn all future content into the same Work.

## 判定を分ける事実

初回 100 行を毎日抽出する例と、翌日に 20 行を足す例で、追加分の表示と供給者の権限を確認する。元の 100 行への許しを新規 20 行に転記しない。

## 反対の読みと採否

更新全体を明示する表示の可能性もある。毎回の再表示を新たな条件にせず、版と対象を証明できる記録を確認する。

---

基準の main から語が動いた参照条は §1.6、§10.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.3 294df6eeccabc675904a52ab07e9019933dfdbad7dfa1e30e47a6b6bcac4862f -->
<!-- source 1.4 2.1 b246bf6b929a4c192b16d1414fba24bb83979ad4c96ae61a17f76224c8b641ec -->
<!-- source 1.4 7.1 87f37e34e1db0d0ee956d9f3c8d8bfa249eb9627eab009400962b252e78b2249 -->
<!-- source 1.4 7.2 8de342628204a5fe76eeed1c748706e974ae015f7181c8248b4f040a289b506f -->
<!-- source 1.8 1.2 887078f978a543a9425967828f45cdfe705833b2639d490518ff3f88d402d027 -->
<!-- source 1.8 1.6 32a24ce928d5501358c96b146cf6beb499ad1b8ec3cf133f0f45ada245e96f88 -->
<!-- source 1.8 1.12 b469c99f0c73a9b296cb09087061543b6b1bb782a662516cc3e373c550d50af1 -->
<!-- source 1.8 2.2 d1a9d05d5cdeebdb4a48c303f47c2749307c33fb5ab898d75c1fba99b0695969 -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
