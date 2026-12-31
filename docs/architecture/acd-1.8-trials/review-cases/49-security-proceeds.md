# 担保権者が受け取る回収金の相手方を区別する

[議題205〜220の作業枝](https://github.com/yutapr0117-design/portfolio/pull/22414) の1.8試案に対する検討材料。採決・法的レビューは未実施。

[§7.2](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L406-L424) ・ [§7.5](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L441) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L267-L272)

## 判断が分かれる場面

担保契約で、債務者Dが受け取った侵害賠償金の一部を銀行Bに送金する。Bに侵害者へ請求できる権限はない。別の契約ではBが侵害者から直接回収できる。どちらもBに金銭が届くため、recover for its infringement against others の基準を入金経路と読むと二つを分けにくい。

## §7.2(b) の候補

§7.2(b)の後段に回収権の消極的な例を加える。担保設定の時点で献呈者が負う§7.5の約束と、権限に応じて担保権者が拘束される時点を分ける。

> For paragraph (b), an entitlement solely to receive proceeds from the party granting the security interest, after that party has recovered them, is not itself an entitlement to recover against others for infringement.

## 対照例

Dからの分配しか受けられないBをその事実だけでは含めない。Bが自ら侵害者に回収を求められる場合と、後に債務不履行を契機にその権限を取得する場合を拾う。単なる送金先であっても別途行使権があればそちらを検討する。

**費用と代案**　回収の相手を契約で確認する負担が増す。追記を見送る場合は、分配のみ・直接回収・後発の行使権を分けた例を回答に置く。担保設定者の義務まで外れるとの説明は避ける。

## 照合する字句

- 1.8 §7.2 `is or becomes entitled to enforce it or recover for its infringement against others`
- 1.8 §7.5 `grant a security interest in a Covered Right`
- 1.8 §4.1 `so far as Section 7.2 binds You`

OpenAI Codex (ChatGPT) · AI-generated
