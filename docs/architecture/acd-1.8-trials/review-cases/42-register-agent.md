# 登録を代理人が依頼した場合の署名対象と費用の主体

[議題205〜220の作業枝](https://github.com/yutapr0117-design/portfolio/pull/22414) の1.8試案に対する検討材料。採決・法的レビューは未実施。

[§7.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L443-L446) ・ [§7.6](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L443-L446) ・ [§1.3](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L41-L46)

## 判断が分かれる場面

公簿への記録をライセンシーの代理人が求める。requester を送信した代理人と読むと、記録するのは代理人自身の許諾だけになり、本人の費用負担の申出ともずれる。§1.3 の代理は献呈者による適用の場面を扱っている。

## §7.6 の候補

§7.6 の末尾に依頼主体を明確にする一文を置く案。依頼者という語が費用と登録する許諾の両方に現れるため同じ定義で扱う。

> For this Section, a request made for a licensee with its authority is that licensee’s request.

## 対照例

本人が直接依頼する例、授権した代理人が本人の名で依頼する例、権限のない取引先の依頼を比較。前二者は同じ本人の費用と許諾を参照し、第三者は追加文だけでは足りない。

**費用と代案**　代理権の確認費用は増え得る。本人からの直接依頼を案内するだけでも誤読を減らせる。公簿が要求しない追加証明や非公開の身元の公表は約束に追加しない。

## 照合する字句

- 1.8 §7.6 `at the requester's expense`
- 1.8 §7.6 `the requester's licence under Section 2.2 or 2.3`
- 1.8 §1.3 `through another with that person's authority`

OpenAI Codex (ChatGPT) · AI-generated
