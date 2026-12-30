# 自動公開の権限 — 配布権限だけのエージェントが公開直前に適用表示を加えた場合

**差し替え検討先**　[EXAMPLES.md L251-259](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/EXAMPLES.md#L251-L259)。自動処理で許諾を受ける規定と、権利者に代わって許しを出す権限を同じ証拠で済ませてはいけない。

**比較する本文**　[1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt) は提出対象。1.8 は [試案の作業点](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。両者は別の文書で、以下は非規範の検討資料。

## What changes for the reviewer

**ACD 1.4**　[§1.4](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L84-L89) · [§1.6](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L102-L107) · [§16.3](https://github.com/yutapr0117-design/portfolio/blob/c2acad3ff12f70ea5905e251a5929222d093ff77/LICENSES/ACD-1.4.txt#L663-L667)

The automated recipient provision identifies who receives a permission. It does not establish authority to apply the instrument to a release. Treat a release log and a delegation record as different evidence.

**Trial 1.8**　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46) · [§1.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L48-L50) · [§10.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L551) · [§10.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L553-L555)

Compare an agent authorised only to upload an approved archive with one instructed to apply this specific version before upload. Section 10.2 makes the principal’s authority material. A valid upload credential by itself settles neither the scope of the mandate nor the rights held.

## 判定を分ける事実

公開ログ、リリースの内容、表示位置を固定して、委任範囲だけを替える。アップロードのみの指示では適用権限を未確認と記録する。

## 反対の読みと採否

権限の事後追認や表見の問題は残る。権限を示す資料の欠落を、権限が存在しなかったという事実には変えない。

---

基準の main から語が動いた参照条は §1.4、§10.2。 比較点は `c2acad3ff1` と `5684b8d57c`。末尾の照合値は条番号を含む各条の空白区切り語を半角空白一つで結んだ UTF-8 の SHA-256。

内部検討用。法的審査・採決・投稿文には当たらない。作成者 OpenAI Codex (ChatGPT) · AI-generated

<!-- source 1.4 1.4 fafd531a3d55e640050815bfd49c2d2f934b2a7b5002eb4d23ae256a46553825 -->
<!-- source 1.4 1.6 98e02679dad5cf94231ab80b2d464d8d1a151d5465758c3b2a91ee8077ae64e6 -->
<!-- source 1.4 16.3 7f6c10770fcc135f05ceaab241b5ad56c44fceefc631836d24c786d37fb3b61a -->
<!-- source 1.8 1.3 d1fb144a8f43e06b7d1b2879cc0fb5533d34c7feb00711e683da2c4705190933 -->
<!-- source 1.8 1.4 87754dce3b47dc6a4b837cab6dffc0b4662ec348929def6e8f59b99aac5435bd -->
<!-- source 1.8 10.2 cd80df941659ccdabece6b4f97800915de0229ca45cc018e96713627fb372f65 -->
<!-- source 1.8 10.3 6c91f849148825a0794207af372fbd73c5336e30caf00215ad76007c2bfc8ca8 -->
