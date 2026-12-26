# QUOTE17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `491088bca6602471…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 最初に確認する10組

### QUOTE17-0002　13件の読みの分岐でOSDに関する結論と適用上の重要性を別々に判定する

第16項と第19項を別の問いにし、上流の直接許諾がないときも同じと断定しない。第19項の本文と要約を同時に確認する。

PR案 ・ Git差分

### QUOTE17-0003　寄稿受付の別条件に該当しない例を第12項に残す

出所申告だけの例と、別ライセンスで全寄稿を受ける例を分離し、事前表示など他の要件を維持する。

PR案 ・ Git差分

### QUOTE17-0007　第50項の冒頭で死後の行使者に及ぶ二規定を限定する

死後の行使資格だけを持つ者と、同時に(a)の承継人でもある者を分ける。前者について§7.6の署名を導かない。

PR案 ・ Git差分

### QUOTE17-0012　独立実装について特許だけが争点だとの断言を絞る

特許を持たず別規約だけを課す提供者を想定し、§5.1の射程を検討しなくてよいという結論を残さない。

PR案 ・ Git差分

### QUOTE17-0013　上流条件が全ての受領者に直接及ぶという前提を外す

上流の直接許諾がある場合とない場合の両方で、§2.2末文が新たな権限を作らないことを確認する。関連する第2部19の修正と併読する。

PR案 ・ Git差分

### QUOTE17-0014　第2部19で直接許諾を確認できない部品を扱う

再許諾のみの例で「許諾なし」と「条件付き許諾」の差を残す。全員への直接の申込みがあれば別経路として記録する。

PR案 ・ Git差分

### QUOTE17-0017　条件付き再許諾を他人の直接付与から分離する

上流条件をACDの受領者に新設せず、権限が後で増えた場合と上流から直に得る場合を残す。

PR案 ・ Git差分

### QUOTE17-0023　秘密保持下の実提出日と擬制日を一文ずつに分ける

5日までに置いた狭い通知と、1日に必要な本人の不適用表明を分ける。未収録なら擬制の起点を作らない。

PR案 ・ Git差分

### QUOTE17-0079　変更一覧の参照先が存在しても主題が違う場合を検出する

この基準版で1件と4件を区別して検出し、T458の参照を63・66に変更して短縮4群の誤参照を除いた対照では0件とする。

PR案 ・ Git差分

### QUOTE17-0080　同じ配布例を承認済み5件に当て、必要性の主張を撤回する条件を決める

比較先で足りる場合と、ACD側でも要件を満たせない場合を一つずつ残し、仮説を採用実績に数えない。

PR案 ・ Git差分

## 既存文書の修正15件

### QUOTE17-0001　既知の限界の索引で台帳番号のない3項を識別する

**対象**　§9.1　｜　新規4

全項にLH番号があると読めるが、第2部21は解決済みの保存行、24と25は番号が見えない。番号だけの取込では漏れる。

元の箇所

> This list gives every gap in the ACD-1.7 draft that the drafters know of and have left as it is, with the ledger row (LH id) where each is recorded.

変更案

> This list describes known limits of the ACD-1.7 draft. Use the part and item number to locate each entry. Part 2 item 21 records a closed issue (LH-139) for continuity. Items 24 and 25 of that part are identified here by subject rather than by an LH number.

英文の説明だけを修正する。

**確認**　第2部の全25項を部と番号で一意に呼べること。24・25に未確認の台帳番号を採番しない。

[既知の限界 L11–11](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7.known-limits.md?plain=1#L11) ・ [1.7 §9.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L511-L517)

### QUOTE17-0002　13件の読みの分岐でOSDに関する結論と適用上の重要性を別々に判定する

**対象**　§2.2　｜　新規3

13件のうちどの自由も失われないという結論は、新規基準3が扱う適用上の重大な曖昧さにも答えたように読める。上流の直接許諾が確認できない場合で検証したい。

元の箇所

> So, in our reading, none of the thirteen splits takes away a freedom the criteria ask for on either reading. Item 16 is the one a reviewer has most reason to open.

変更案

> For these thirteen readings, distinguish a restriction imposed by this draft from a permission the Dedicator may lack power to grant. Item 16 tests the former. In item 19, test a component available only through a conditional sublicense. If one reading passes no permission and another passes a conditional one, the difference may be material to application even if neither adds a restriction of our own. We leave that question open for review under OSI’s third standard for new licenses.

英文の説明だけを修正する。 一括で読む場合は0002・0013・0014を照合する。

**確認**　第16項と第19項を別の問いにし、上流の直接許諾がないときも同じと断定しない。第19項の本文と要約を同時に確認する。

[既知の限界 L48–48](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7.known-limits.md?plain=1#L48) ・ [1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L165-L178) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L294-L298) ・ [1.7 §9.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L511-L517) ・ [新規ライセンス基準](https://opensource.org/licenses/review-process)

### QUOTE17-0003　寄稿受付の別条件に該当しない例を第12項に残す

**対象**　§1.11　｜　OSD9

寄稿の出所だけを申告する合意があると、提出を全て別条件扱いにしたと誤読し得る。

元の箇所

> Material sent to a place that puts submissions under other terms is not a Contribution.

変更案

> Submissions governed by other terms instead are excluded. A term of the kind described in Section 5.4(d) alone does not trigger this exclusion.

英文の説明だけを修正する。

**確認**　出所申告だけの例と、別ライセンスで全寄稿を受ける例を分離し、事前表示など他の要件を維持する。

[1.0比較 L78–83](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt?plain=1#L78-L83) ・ [1.7 §1.11](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L121-L135) ・ [1.7 §5.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L351-L370)

### QUOTE17-0004　第9.2条の効果不変という整理に切り離す単位を添える

**対象**　§9.2　｜　新規5

1.0の§15.4はprovisionを単位にする。草案では一条の独立して成立する一部も対象で、修正による許諾の縮小に限界がある。

元の箇所

> 10.7 [10.5, 16.6].

変更案

> 10.7 [10.5, 16.6].  For Section 9.2, compare the unit of repair. Section 15.4 of ACD-1.0 referred to a provision. The draft also names a part that can stand alone and expressly limits any narrowing of permissions to what that jurisdiction requires. The classification above assumes a provision could already be that small.

英文の説明だけを修正する。

**確認**　一条中の独立した一文だけが無効な例で、旧語の読み方次第であることを明示。新旧で同じ結果と断定しない。

[1.0比較 L537–540](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt?plain=1#L537-L540) ・ [1.7 §9.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L519-L524) ・ [1.0 §15.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.0.txt?plain=1#L526-L530)

### QUOTE17-0005　第28項で適用前に置かれた留保の撤回も比較する

**対象**　§3.1　｜　新規3

旧§6.3は適用の前後を明記している。変更一覧では後発の留保しか説明せず、適用前の信号を新規の保護と誤認し得る。

元の箇所

> withdrew any made later so far as the Dedicator was able

変更案

> withdrew Reservations made before or after application to the extent it could and disclaimed reliance to that extent

英文の説明だけを修正する。

**確認**　適用前のヘッダ、適用後の追記、撤回できない第三者表示の三例で、撤回と将来の不設定を別々に追えること。

[1.0比較 L216–222](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt?plain=1#L216-L222) ・ [1.7 §3.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L276-L283) ・ [1.0 §6.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.0.txt?plain=1#L275-L278)

### QUOTE17-0006　第25項で管理団体を特定する時点と形式を復元する

**対象**　§2.5　｜　新規6

委託が適用後に始まった場合まで、過去の委託を扱う識別文から同じ届出を導くおそれがある。

元の箇所

> A Dedicator who assigned or entrusted a right to a collective management organisation must identify the organisation, the material, and the right, in a form that accompanies the Work, when it applies the Dedication to that material or includes it in the Work.

変更案

> For rights assigned or entrusted to a collective management organisation before application, the Dedicator must identify the organisation, material and rights when applying the Dedication to that material or including it in the Work. The information must accompany the Work so that a person or an automated system can determine those particulars.

英文の説明だけを修正する。

**確認**　適用前委託と適用後の新規委託を分け、人又は自動システムが対象を判別できることと専用形式の義務を混同しない。

[1.0比較 L196–200](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt?plain=1#L196-L200) ・ [1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L216-L255)

### QUOTE17-0007　第50項の冒頭で死後の行使者に及ぶ二規定を限定する

**対象**　§7.2　｜　新規2

独立した死後の権利行使者が(c)にしか当たらない場合にも、全ての約束がその人を拘束するように読める。

元の箇所

> The whole Dedication binds those named; ACD-1.0 bound them to its Sections 3, 4, 6, and 8 and to the covenants of its Sections 5.1, 5.2, and 12.2.

変更案

> The draft binds each group as Section 7.2 specifies, to the extent the law permits. For a person covered solely by Section 7.2(c), only Sections 2.5(c) and 2.6 apply on that basis. ACD-1.0 dealt separately with successors and transferees (Section 2.8), reliance and succession under Section 5.3, and the moral rights covenant under Section 12.4.

英文の説明だけを修正する。

**確認**　死後の行使資格だけを持つ者と、同時に(a)の承継人でもある者を分ける。前者について§7.6の署名を導かない。

[1.0比較 L366–378](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt?plain=1#L366-L378) ・ [1.7 §7.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L433-L452) ・ [1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L216-L255) ・ [1.7 §2.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L257-L265)

### QUOTE17-0008　第54項の担保設定を列挙された権利に結び付ける

**対象**　§7.5　｜　新規3

本文で言及された全ての権利を移転制限の対象と読める。別素材の権利は§5.6が制限する範囲に限られる。

元の箇所

> The Dedicator promises to transfer, license exclusively, or charge a right, claim, or application that the Dedication reaches only subject to the Dedication.

変更案

> The Dedicator promises to make a transfer, exclusive licence or grant of a security interest in the interests listed in Section 7.5 only subject to this Dedication. For rights in other material the list reaches only as far as Section 5.6 limits those rights.

英文の説明だけを修正する。

**確認**　別教材全体を担保とする例で、含まれるWorkの抽出を守る部分だけを区別する。譲受人の拘束は§7.2を別途確認する。

[1.0比較 L402–408](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt?plain=1#L402-L408) ・ [1.7 §7.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L463-L470) ・ [1.7 §5.6](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L382-L393)

### QUOTE17-0009　第46項でファイル内に残った旧表示も例に含める

**対象**　§6.3　｜　OSD4

配布時の同封書類だけを念頭に読むと、ソースの中に残った旧表示を見落とす。

元の箇所

> keeping a notice that came with the Work

変更案

> keeping a notice that accompanied the Work or was contained in it

英文の説明だけを修正する。

**確認**　同梱の紙とソース内のヘッダを両方扱い、後から追記した架空の推薦を同じ扱いにしない。

[1.0比較 L336–340](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt?plain=1#L336-L340) ・ [1.7 §6.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L410-L414)

### QUOTE17-0010　第24項で提供者を経ない第三者の請求を約束の外に置く

**対象**　§2.5　｜　新規3

一般的な個人情報の請求を全て行使しないとの説明にすると、無関係な本人の請求まで処理済みに見える。

元の箇所

> including claims of privacy, publicity, or personality.

変更案

> including claims of privacy, publicity, or personality. Paragraph (d) covers only claims the Dedicator holds or controls or another person holds through it. Section 6.4 distinguishes that promise from permission.

英文の説明だけを修正する。

**確認**　本人が直接持つ請求と提供者を経て保有する請求を分け、請求を控えることと同意を得ることを区別する。

[1.0比較 L179–195](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt?plain=1#L179-L195) ・ [1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L216-L255) ・ [1.7 §6.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L416-L421)

### QUOTE17-0011　1.7-43で法定の制限と供給対象を明記する

**対象**　§6.1　｜　新規3

法定例外だけの列挙では、法定の制限が草案で落ちたように見える。供給対象もWorkだけに限定されない。

元の箇所

> Exhaustion, statutory exceptions, and a licence the law implies from the Dedicator's own supply are expressly left as they are

変更案

> Exhaustion, statutory exceptions and statutory limitations on rights are preserved, as is any licence the law implies from the Dedicator's own supply of the Work or anything else

英文の説明だけを修正する。

**確認**　§6.1の最初の二文に戻り、文章から生じる黙示の特許許諾と別物の供給を理由とする黙示を分離する。

[1.4比較 L341–346](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L341-L346) ・ [1.7 §6.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L397-L403)

### QUOTE17-0012　独立実装について特許だけが争点だとの断言を絞る

**対象**　§1.13　｜　新規3

第15項はderivedが§5.1にも現れるとしながら、直後で特許しか問題にならないとする。独立実装に利用条件を課す場面が残る。

元の箇所

> The Dedicator has no Covered Right in that, so only the patent licence of Section 2.3 is at stake, and it still reaches the Work, as Apache-2.0 §3 reaches the Work.

変更案

> Assume a clean implementation, no copied material, no Result and no Covered Right of the Dedicator in the new code. The boundary can still matter to Section 2.3(a) and to the promise against collateral restrictions in Section 5.1. It may also affect Sections 4.1 and 9.1 through Section 1.13. Test those effects separately from permission to modify the original.

英文の説明だけを修正する。

**確認**　特許を持たず別規約だけを課す提供者を想定し、§5.1の射程を検討しなくてよいという結論を残さない。

[既知の限界 L36–36](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7.known-limits.md?plain=1#L36) ・ [1.7 §1.13](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L147-L148) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L180-L205) ・ [1.7 §5.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L327-L331) ・ [1.7 §9.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L511-L517)

### QUOTE17-0013　上流条件が全ての受領者に直接及ぶという前提を外す

**対象**　§2.2　｜　OSD7

直接の許諾が確認できない部品を再配布する例では、第三者の権利が残ることとその契約が受領者に及ぶことは別の確認事項になる。

元の箇所

> Whether those conditions meet the Definition is a question about the upstream licence.

変更案

> Ask separately whether the recipient has a grant directly from the upstream owner and what conditions apply to that grant. Preserving the owner's rights alone does not answer those questions. Assess the upstream terms on their own.

英文の説明だけを修正する。 一括で読む場合は0002・0013・0014を照合する。

**確認**　上流の直接許諾がある場合とない場合の両方で、§2.2末文が新たな権限を作らないことを確認する。関連する第2部19の修正と併読する。

[既知の限界 L37–37](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7.known-limits.md?plain=1#L37) ・ [1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L165-L178) ・ [1.7 §6.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L397-L403)

### QUOTE17-0014　第2部19で直接許諾を確認できない部品を扱う

**対象**　§2.2　｜　OSD7

第2部19は上流の条件が直接適用されると書く。権利者が一社にだけ条件付き再許諾を認めた場合、全員に向けた申込みは確認できない。

元の箇所

> A recipient's position towards the owner is the same on either reading, because the owner's conditions apply directly (Section 6.1)

変更案

> Section 6.1 generally preserves the owner's rights, subject to its stated exceptions. If the owner has made a separate offer to recipients, examine its terms. Without such an offer, the two readings may differ over what permission the recipient receives through the Dedicator

英文の説明だけを修正する。 一括で読む場合は0002・0013・0014を照合する。

**確認**　再許諾のみの例で「許諾なし」と「条件付き許諾」の差を残す。全員への直接の申込みがあれば別経路として記録する。

[既知の限界 L115–115](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7.known-limits.md?plain=1#L115) ・ [1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L165-L178) ・ [1.7 §6.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L397-L403)

### QUOTE17-0015　第24・25項に広い解釈でも補えない事実を一つずつ添える

**対象**　§7.2　｜　新規3

番号のある項目と番号のない項目を同じ仕方で参照すると、誰の特許が出発点か、どの通知を見たかの二点を同じ理由で処理しがちになる。

元の箇所

> Items 1, 3, 4, 5, 9, 10, 12, 14, 24 and 25 do not describe a split in reading

変更案

> Item 24 turns on what a successor acquired. Item 25 turns on what a submitter was shown before submitting. Neither missing title nor a missing notice can be supplied by Section 9.1. Items 1, 3, 4, 5, 9, 10, 12, 14, 24 and 25 do not describe a split in reading

英文の説明だけを修正する。

**確認**　承継会社の既存特許と投稿前の表示欠落に、§9.1を当てただけで不足を埋めていないこと。

[既知の限界 L23–23](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7.known-limits.md?plain=1#L23) ・ [1.7 §7.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L433-L452) ・ [1.7 §1.11](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L121-L135)

## 文言の試案8件

### QUOTE17-0016　事前告知を独立文にして二種類の除外の前に置く

**対象**　§1.11　｜　新規4

投稿フォームでは特許の記載がなく、送信確認メールだけに記載がある。別の提出経路には事前表示がある。

**英語試案**　単独で -2 語。提案箇所の空白区切りで算出。

元の句

> with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence.

置換候補

> subject to the following notice requirement. Before submission, the submitter must be shown, at the place of submission, a notice stating that material submitted for inclusion is dedicated under this Dedication, including its patent licence.

**見送り条件**　mustを受領者の新しい義務と読む人がいれば採らない。定義における成立要件に限る。

**確認**　同じプロジェクトでも経路別に判定し、投稿後の連絡では足りないと読めること。 mustを受領者の新しい義務と読む人がいれば採らない。定義における成立要件に限る。

[1.7 §1.11](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L121-L135)

### QUOTE17-0017　条件付き再許諾を他人の直接付与から分離する

**対象**　§2.2　｜　新規3

一社だけが上流の許諾を受け、表示を残す条件でしか再許諾できない。

**英語試案**　単独で +15 語。提案箇所の空白区切りで算出。

元の句

> the licence in Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

置換候補

> Section 2.2 grants only what the Dedicator can grant on the terms of this Dedication without breaching an obligation to, or incurring a payment to, another person, when this Section first reaches that right or at any later time. A separate grant by that other person stands on its own terms.

**見送り条件**　条件付きで届くという広い読みを狭め得る。権利の縮小として明示し、利用者への影響を裁定できなければ不採用。

**確認**　上流条件をACDの受領者に新設せず、権限が後で増えた場合と上流から直に得る場合を残す。 条件付きで届くという広い読みを狭め得る。権利の縮小として明示し、利用者への影響を裁定できなければ不採用。

[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L165-L178)

### QUOTE17-0018　他人が保有する請求と現在の援助を区別する

**対象**　§2.5　｜　新規6

以前の独占許諾が存続しているだけの事例と、適用後に訴訟参加を支援した事例を比べる。

**英語試案**　単独で +20 語。提案箇所の空白区切りで算出。

元の句

> Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator.

置換候補

> Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator. For paragraph (d), the continued existence of an authorisation given before application does not alone constitute fresh authorisation or assistance.

**見送り条件**　継続的な授権を禁じる読みを狭め得る。役務提供の継続まで免れるなら採らない。§2.5(b)の特許例外には及ぼさない。

**確認**　更新・新規の援助には例外を作らない。既存の許諾が存続するだけの例と対にして判断する。 継続的な授権を禁じる読みを狭め得る。役務提供の継続まで免れるなら採らない。§2.5(b)の特許例外には及ぼさない。

[1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L216-L255)

### QUOTE17-0019　寄稿についての別合意の対象を二文で限定する

**対象**　§5.4　｜　OSD9

出所確認に加え、同梱ソフトの利用状況を求める合意を提示した。

**英語試案**　単独で +3 語。提案箇所の空白区切りで算出。

元の句

> a term, asked of the person submitting a Contribution, about that Contribution, other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result.

置換候補

> a term requested of the submitter about that Contribution. This exception does not cover a term restricting use of the Work or of any Result or imposing an obligation in respect of such use.

**見送り条件**　submitterが一人に限られる読みや、複合条件の一部だけを切り離す効果が変わるなら戻す。

**確認**　後段が(d)だけに掛かり、他ソフトに独自の条件を掛ける根拠を作らない。§1.11の参照も再点検する。 submitterが一人に限られる読みや、複合条件の一部だけを切り離す効果が変わるなら戻す。

[1.7 §5.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L351-L370)

### QUOTE17-0020　黙示許諾の出所を二文の主語で区別する

**対象**　§6.1　｜　新規3

文章しか受け取っていない人と、提供者自身から機器を受け取った人を比べる。

**英語試案**　単独で -4 語。提案箇所の空白区切りで算出。

元の句

> This Dedication gives no patent licence by implication beyond what its words give, and leaves exhaustion of rights, statutory exceptions and statutory limitations on rights intact. It nevertheless excludes no licence that the law implies from the Dedicator's own supply of the Work or anything else.

置換候補

> No additional patent licence arises by implication from this text alone. Nothing here excludes a licence implied by law from the Dedicator's own supply of the Work or anything else. Exhaustion of rights, statutory exceptions and statutory limitations on rights remain intact.

**見送り条件**　text aloneが契約交渉一般からの黙示許諾を新設すると読まれるなら採らない。他の法源を閉じるかも別途確認する。

**確認**　第1文は文書の効果、第2文は供給行為から法が導く効果と読めること。供給による成立自体は約束しない。 text aloneが契約交渉一般からの黙示許諾を新設すると読まれるなら採らない。他の法源を閉じるかも別途確認する。

[1.7 §6.1](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L397-L403)

### QUOTE17-0021　死後の保護を実演家にも及ぼす案を効果差として扱う

**対象**　§7.2　｜　新規2

本人の死後に人格権とは別の保護を行使できる親族を想定し、著作者の遺族と実演家の遺族を比べる。

**英語試案**　単独で +2 語。提案箇所の空白区切りで算出。

元の句

> any protection of the Dedicator's personal interests as an author

置換候補

> any protection of the Dedicator's personal interests as an author or performer

**見送り条件**　新たな第三者への負担になる。法的根拠と本人が約束できる範囲を確認できなければ現行の開示を維持する。

**確認**　§1.5の定義だけでは届かない別の保護に絞り、§§2.5(c)・2.6だけの拘束と法の限界を保つ。 新たな第三者への負担になる。法的根拠と本人が約束できる範囲を確認できなければ現行の開示を維持する。

[1.7 §7.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L433-L452)

### QUOTE17-0022　最小修正の対象を独立して成立する部分まで明記する

**対象**　§9.2　｜　新規4

一つの条に有効な許諾と無効な免責がある。免責だけを処理できる場合とできない場合を分ける。

**英語試案**　単独で +11 語。提案箇所の空白区切りで算出。

元の句

> A Section, or any part of one that can stand alone, held invalid or unenforceable in a jurisdiction is, where lawful, reformed there as little as necessary for validity and enforceability while preserving its purpose.

置換候補

> If a Section or a part of it that can stand alone is held invalid or unenforceable in a jurisdiction, that Section or part is reformed there where lawful. The change must be the least needed to make it valid and enforceable while preserving its purpose.

**見送り条件**　The changeが後続文のitの先行詞に読めるなら不採用。読者にitが何を指すか尋ねる。

**確認**　修正の最小性、法域、目的の維持を残し、次文のYour permissionsと切離しの順番を変えない。 The changeが後続文のitの先行詞に読めるなら不採用。読者にitが何を指すか尋ねる。

[1.7 §9.2](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L519-L524)

### QUOTE17-0023　秘密保持下の実提出日と擬制日を一文ずつに分ける

**対象**　§10.4　｜　新規3

1日に提出、3日に権利移転、5日に収録して初めて提供。移転前の権利をどの日で読むか。

**英語試案**　単独で -2 語。提案箇所の空白区切りで算出。

元の句

> A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states; the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission.

置換候補

> For Section 10.2 only, a Contribution submitted under an obligation of confidence counts as submitted when anyone first makes the material for which it was submitted available as Section 10.2 states, with that Contribution included. The Dedication so applied reaches every right the person held at actual submission. Sections 7.2 and 7.5 then apply as from actual submission.

**見送り条件**　actual submissionへの固定が現行の広い読みを狭める場合、変更一覧の方向と中間取得者の扱いを先に決める。

**確認**　5日までに置いた狭い通知と、1日に必要な本人の不適用表明を分ける。未収録なら擬制の起点を作らない。 actual submissionへの固定が現行の広い読みを狭める場合、変更一覧の方向と中間取得者の扱いを先に決める。

[1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/6dc0ed8020bc9023bf00d5d5e27214cb46991338/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L584-L612)

## 申請前に一件のソフトウェア配布で試す

**現時点の判断は保留。** 1.7草案を適用していないプロジェクトでの仮説。外部採用、専門家の確認、審査通過の証拠には数えない。下記は提出者が自分で検討する論点。

### 仮説と反証

ソフトウェア部品を、短いスクリプトやバイナリへ組み込んで頒布する企業を想定する。コードと評価用データを一緒に渡す。貢献元がその実装に関する特許を保有し、受領者は表示を引き継ぐ工程を持たない。さらに、処理結果がソフトのコピーを含まない場合の権利関係も説明したい。

1. 頒布時の表示を省く必要の根拠を、実際の形式と配布経路で記録する。添付資料や別ファイルで満たせるなら、その事実も残す。
2. 特許の明示が必要な具体的行為を一件示す。誰が支配し、何がその行為に由来するか。請求項番号など機密事項を公開する必要はない。単に入力を処理しただけでは§2.3(b)の条件を満たす根拠にならない。
3. 権利者が必要な権限を持たない、機能の由来を示せない、又は既存の条件を受け入れられる場合は、新ライセンスが必要だという主張をいったん取り下げる。

| 比較対象 | 何が既にできるか | この仮説で追加確認する点 |
| --- | --- | --- |
| [0BSD](https://opensource.org/license/0bsd) / [MIT-0](https://opensource.org/license/mit-0) | 配布時の表示を条件としない短い許諾 | 明示的な特許条項が必要か。条項がないことから黙示の有無を結論しない |
| [UPL-1.0](https://opensource.org/license/UPL-1.0) | データと特許を扱い、指定した大きな作品にも対応する | 表示と許諾文又は参照を保てるか。組込み先を列記する方法が使えるか |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | ソースとバイナリの頒布、寄稿及び指定された組合せの特許許諾 | 表示の保持が可能で、必要な侵害範囲がこの形で尽くせるなら有力 |
| [Apache-2.0](https://opensource.org/license/apache-2.0) §§3–4 | 寄稿・組合せの明示的特許許諾と整備された再頒布規定 | 表示等の負担と特定の特許訴訟時の終了を許容できるか |
| 1.7草案 §§1.8, 2.2–2.5, 4.1–4.3, 6.1 | 受領者の表示負担を原則置かず、処理・結果を名指しする | 権利者の支配、因果、他者の権利、§7.2の拘束、寄稿表示の有無を別途調べる。評価だけでは根拠が不足し得る |

表は選択した5件の比較。既存ライセンス全体に同じ解がないことは未立証。既存ライセンスと別個の特許許諾でも解決できるか、維持費用と権利者ごとの管理を含めて比較する。

### 読者に渡す最短の論点

> Can a distributor ship a modified executable and its corresponding preferred source on the original terms? Test a component licensed to the distributor on conditions, with no separate offer from its owner. Identify which permissions come from the original owner, which can pass under Section 2.2 and what, if anything, Section 4.3 adds. Repeat with the distributor's own code. Record any change in the answer.

- **OSD 3**　同じ条件での派生物配布について§2.2の目的語と§4.3を突き合わせる。§9.1を足さずに答えられるかも記録する。
- **OSD 5・6**　利用者の属性、競合事業、機械学習の有無だけを変えても権利が減らないか、§§1.4・2.2・4.2で確認する。特許の因果要件と利用分野の制約を分ける。
- **OSD 9**　同一媒体に載せただけの別ソフトについて、§1.11や§10.4による寄稿、§5.4(d)による寄稿者との合意を推定しない。実際に送ったものも別記する。
- **新規基準3・5・7**　適用上の重大な差、通知の各変種、既存ライセンスで残る不足を別々に記録する。13件の解釈差へのOSDの答えだけでは、この三点の判断は終わらない。

### 証拠が入るまで残す欄

| 確認物 | 現在の扱い | 保留を解く資料 |
| --- | --- | --- |
| 独立したプロジェクトと具体的な採用理由 | この提案では未確認 | 責任者が公開を許した利用記録と版 |
| 法律家の起草又は確認 | 草案の前置きは法的レビューなしと記す | 実際の確認の対象と留保。なければその事実を明示 |
| 前提の異なる二つの読み | 解釈未確定 | 読みごとの成立条件と、配布判断が分かれる例 |
| 提出対象の切替 | 1.7は内部審査前 | リポジトリの決定と適用版とは別の提出対象の確認 |

申請時には自然人が提出者となり、添付するプレーンテキスト、名称・版、使用実績、連絡先、既存の識別子、該当するタグ、法的確認の経緯、既存の承認済みライセンスとの比較を確認する。OSD全体と特に3・5・6・9について、自ら肯定できる根拠を用意する。審査中の版を変える場合はOSIの取下げと再提出の手順を確認する。ここにある優先順位や実例の確認方法は内部提案である。

[OSI の審査手続と新規基準](https://opensource.org/licenses/review-process) · [Open Source Definition](https://opensource.org/osd)
