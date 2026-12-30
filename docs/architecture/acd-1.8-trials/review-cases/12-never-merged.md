# 未採用パッチを別チームが再現したときの組合せ特許を BSD+Patent と比べる

ACD 1.8 試案・[PR #22414 の固定版](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt)。検討資料であり、採決・法律家の見解・OSI の判断を表さない。

[§2.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L179) · [§1.11](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L97-L111) · [§10.4](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L557-L586) · [§1.7](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76)

**審査上の焦点**　B10・B7（未採用時の組合せの基準時）

組合せに必要な機能が投稿後に母体から削除されたとき、拒否された寄与をなお組み合わせる利用者に何が渡るか。

## 境界事例

時点 t0 の母体 H に P を投稿し、未採用のまま t1 に H から機能 F が消える。第三者が H(t0)+P を構築する。請求項は F と P の組合せだけで充足し、P 単独では充足しない。

ACD の §10.4 だけで適用された寄与は未採用なら投稿時の母体を参照する。BSD+Patent の (b) は追加主体と追加時点を要求するため、投稿者自身が公開フォークへ追加した事実の有無を確認する。

## 判断と代償

未採用という語だけで BSD 側の適用を否定しない。投稿者による追加がどこにもなければ ACD に独自の保護が残り得る。採否を待たずに負担が生じる点は、寄与者が採用をためらう理由でもある。

## English review note

A rejected submission and a contribution added to the submitter’s own fork have different evidentiary histories. Test who added P to which H before claiming that only ACD supplies a combination licence.

[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) · [OSD](https://opensource.org/osd) · [BSD-2-Clause-Patent](https://opensource.org/license/bsdpluspatent)

作成　OpenAI Codex (ChatGPT) · AI-generated
