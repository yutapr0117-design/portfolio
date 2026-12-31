# 共有者が別の財産についてだけ承継人になったときの持分放棄

[議題205〜220の作業枝](https://github.com/yutapr0117-design/portfolio/pull/22414) の1.8試案に対する検討材料。採決・法的レビューは未実施。

[§2.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L128-L138) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L152)

## 判断が分かれる場面

AとBはプログラムPの著作権を共有し、Aだけが献呈した。放棄すると持分がBに移ると仮定する。その後、BはAから別作品Qの権利だけを取得した。§7.2(a)でBがQに関して拘束される事実を、人単位で §2.1 に持ち込むと、Pについて何も引き受けていないBのために放棄の保留が解けかねない。

## §2.1 の候補

§2.1の共有持分例外の末尾 is bound under Section 7.2 に対象を明記する。§7.2(a)の限定を放棄の起点でも読み取れるようにする。

> is bound under Section 7.2 in respect of its share of that same right.

## 対照例

Qだけを承継した場合と、Pの持分自体について§7.2に拘束される場合を分ける。Pに第三の未適用共有者Cが残る場合は、なお every other co-owner を満たさない。保留中の§2.2の許諾も独立に判定する。

**費用と代案**　持分の由来の確認が必要になる。文言を増やさない場合は、審査用説明にPとQの権利関係を並べ、他の財産の承継だけで例外が終わると断定しない。

## 照合する字句

- 1.8 §2.1 `until every other co-owner of that right has applied this Dedication to its share or is bound under Section 7.2`
- 1.8 §7.2 `as to what they acquire from the Dedicator`
- 1.8 §2.2 `a licence to exercise all Covered Rights`

OpenAI Codex (ChatGPT) · AI-generated
