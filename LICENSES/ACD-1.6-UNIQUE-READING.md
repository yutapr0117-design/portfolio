---
file: LICENSES/ACD-1.6-UNIQUE-READING.md
audience: 次のセッションの実装者（一次読者）/ 監査人 / 法律家
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt（読む本文）/ LICENSES/ACD-1.5-UNIQUE-READING.md（1.6 草案で動かしていない条の行）/ .github/scripts/measure_legal_uncertainty.py（section19 が行を数える）
---

# ACD-1.6 草案の法的解釈を一意に定める —— 動かした条の「最も強い別の読み」

1.6 草案は ACD-1.5（2026-12-04 に凍結）の本文から始まる。この冊には、1.6 草案が 1.5 から動かした条の行だけを書く。動かしていない条の行は `ACD-1.5-UNIQUE-READING.md` の §19 が持ち、その読みは 1.6 草案のその条にもそのまま当たる（写すと 2 冊が drift する・議題 73）。条を動かす PR は、同じ commit でこの冊に行を足す（Check 470 の作業版の読みの冊の枝）。

## 19. 法的解釈を一意に定める —— 1.6 草案で動かした条（2026-12-04〜）

**行の形**: 1.5 の冊の §19 と同じ（`- §x.y | 別の読み: … | 一意 / 試作 Tnn / 法の側 | 根拠: …`）。型も同じ（先行詞・修飾の掛かり先・量化・or・including・定義語の混用・時点・主語・否定の範囲）。

### 19.1 §2.3 と §7.2（束 1・議題 74・2026-12-04・本文 28）

- §2.3 末文（T175） | 別の読み: 寄与の一部だけが取り込まれた（cherry-pick・squash）とき、*"when the Contribution was first included in it"* が寄与の全体について満たされ、取り込まれなかった部分との組み合わせも取り込みの時の素材で測られる —— または逆に、寄与の全体が提出の時で測られる | 試作 T175 で入った | 根拠: §1.2 は Work にその分けられる各部分を含め、1.3 第 2 文で寄与の Dedicator の Work は寄与そのものなので、取り込まれた部分と取り込まれなかった部分は Work の別の部分として読み、取り込まれた部分は取り込みの時、取り込まれなかった部分は *"if the Contribution was never included in it"* の側（提出の時）で測る。逆側: 分けられない形で一部だけ取り込まれた寄与は割れが残る（ドシエの反例・逐条に書いた）
- §2.3 末文（T175） | 別の読み: *"first included in it"* の取り込みは、提出先の素材への取り込みでなく、作業中の branch への取り込みでも足りる | 一意 | 根拠: *"the material it was submitted for inclusion in"* は 1.11 が名指す提出先（Dedicator・repository・forum で、*"offers the Work, to the public or to those invited to contribute"*（T302 の前の語） もの（議題 87 で 1.11 の語が変わり、議題 97 の T254・議題 100 の T267 で通知の時と示す相手を足した））の素材で、取り込みはその素材への取り込みを言う。逆側: repository の既定の branch と公開した版がずれる運用では、どちらを「その素材」と読むかが割れうる
- §7.2(b)（T185） | 別の読み: *"is or becomes entitled to enforce it, or to recover for its infringement, against others"* の *it* が、Covered Right か Patent Claim でなく、排他的な許諾そのものを指す | 一意 | 根拠: 先行する名詞は *"a Covered Right, a claim that was a Patent Claim when it was transferred or licensed, or a right on which rested"*（T215 の前の語） の列で（議題 87 で 7.2(b) の語が変わった）、*enforce* と *infringement* の目的語になれるのは権利か請求項だけ（許諾は侵害されない）
  - **フィリピンの排他的許諾で訴求できる範囲。** RA 10372 §8による改正後の知的財産法180.4条は、排他的ライセンシーに許諾範囲内で許諾者が有した権利・救済を認める。特定媒体だけの排他的許諾を得た者が別媒体の侵害を訴える例では、§7.2(b)の行使資格を「排他的」という契約名だけで認めない。 [法源](https://lawphil.net/statutes/repacts/ra2013/ra_10372_2013.html)（PR 8473・別の AI の材料・本文が条の読みに当てて採った）
- §7.2(b)（T185） | 別の読み: 行使の資格を判定する時点 —— 許諾の時に行使できない者は、後から資格を得ても縛られない | 試作 T185 で入った | 根拠: *"is or becomes entitled"* が資格を得た時から縛る（ドシエの反例を閉じた語）。逆側: 資格を得る前の行為は約束違反にならない —— その間は受け手を訴える資格も無いので害は生じない
- §7.2(b)（T185） | 別の読み: 行使できるかは当事者適格の法で決まるので、同じ排他的ライセンシーが国によって縛られたり縛られなかったりする | 法の側 | 根拠: 採掘の材料（readings-8 §1.526・jurisdictions）—— 英国 CDPA s.101 は書面の排他的ライセンシーに訴える権利を与え、日本の著作権法 112 条 1 項は差止めの請求者に独占的ライセンシーを挙げない（賠償は判例の問い・確かめていない）。受け手の守りは、どの国でも「受け手を訴えられる者は縛られる」で揃う
  - **英国の排他的ライセンシーに対する既存の抗弁。** CDPA 101条は許諾後の侵害について排他的ライセンシーに訴権を認め、被告は権利者本人に対して使えた抗弁を同条の訴えでも使える。先に有効に成立した§2.2の許諾を被告が示す場面と、後のライセンシーに§5の約束を積極的に履行させる場面では、必要な根拠が違う。 [法源の抜粋と版情報](rounds/2026-12-04-cdpa-1988-s101-exclusive-licensee-snapshot.txt)（PR 8437・別の AI の材料・本文が条の読みに当てて採った）

### 19.2 §2.5(c)・§5.4(b)・§6.4（束 2・議題 79・2026-12-04・本文 28）

- §2.5(c)（T177） | 別の読み: 7.2(c) が 2.5(c) について縛る死後の行使者ほかは、自分が別に持つ人格権（共著者でもある相続人）まで *"any Moral Rights in the Work"* で縛られる | 法の側 | 根拠: 1.4 §12.2・§12.4 にも在った読み（ドシエ）。1.3 末文（承継しても Dedicator から得たのでないものについて Dedicator にならない）は逆の向きに働くが、7.2 は Dedication の全体で縛るので割れは残る。相続人を約束で縛れる範囲は法域が決める（jurisdictions）
  - **ニュージーランドの共同著作者による個別の同意。** 映画以外の共同著作物について、Copyright Act 1994 第108条2項は一人による第107条の同意・放棄が他の共同著作者の権利に影響しないと定める。相続人が共同著作者でもある場合、被相続人の地位と、本人が創作によって得た地位を分けて§7.2(c)を読む。 [法源](https://www.legislation.govt.nz/act/public/1994/143/en/latest/)（PR 8438・別の AI の材料・本文が条の読みに当てて採った）
- §2.5(c)（T177） | 別の読み: *"not to assert or exercise against You … any Moral Rights in the Work"* は、Dedicator が著作者の代理として行使する場面を外す | 一意 | 根拠: 2.5(c) は持ち主を限らないので、Dedicator が自分で行使するのが誰の人格権でも約束に当たる（1.4 §12.2 と同じ）。授権・助力しない肢は 2.5 の頭の語
  - **日本の死後の請求者を遺言で指定した例。** 著作権法116条は遺族の請求と、著作者・実演家が遺言で遺族に代わる者を指定する場合を規定する。§7.2(c)の対象を調べるには、著作権の相続証書に加え、この指定に基づく請求資格も確認する。生前の人格権が財産権として相続されたという説明は必要ない。 [法源の抜粋と版情報](rounds/2026-12-04-jp-minpo-548-2-chosakukenho-18-116-snapshot.txt)（PR 8476・別の AI の材料・本文が条の読みに当てて採った）
- §5.4(b)（T186） | 別の読み: 義務の肢の *"a false representation that Section 6.3 describes"* が、名を使わない義務や真実の帰属を述べる義務まで含む | 試作 T186 で入った | 根拠: 6.3 が述べるのは Dedicator が書いた・推した・承認した・後援した・関係すると装う虚偽の表示で、名の使用そのもの（6.2 の nominative reference）でも真実の帰属でもない —— *false* を残したので中身だけを受ける読みは立たない（機械層の測り）。逆側: 請求の肢は虚偽の言明一般（モデル出力の名誉毀損まで・1.5 の冊の §5.4(b) の行）を残し、義務の肢は 6.3 の型だけ —— 利用規約の「私たちについて虚偽を言うな」は 5.1 を破るが、名誉毀損の請求そのものは残る（ドシエ）
- §5.4(b)（T186） | 別の読み: 4.3 は Section 5 が禁じるものを課すことを許さないので、5.4(b) で外した義務も 4.3 の下では課せない | 一意 | 根拠: 5.4 の柱書が *"Sections 2.5(d) and 5.1 do not reach"* と言い、5.4(b) の義務は 5.1 が禁じるものの外にあるので、4.3 の下でも課せる
- §6.4 第 2 文（T173） | 別の読み: *"in the Dedicator's capacity as a Dedicator"* により、Dedicator が別の立場（親として）で同意を与えたことを、ACD の通知が示すと読む | 一意 | 根拠: 句は Dedicator としての立場で与えないことだけを言い、別の立場の同意を与えたとは言わない。第 1 文 *"grants no permission under the law of data protection"* と 4.2（通知は条件でない）が、通知を同意の根拠にする読みを閉じる（ドシエ）
  - **個人データの同意撤回後の再利用。** GDPR 7条3項では撤回前の同意に基づく処理の適法性は遡って失われない。撤回後に同じ画像を再利用するには、その時点の処理根拠を別に検討する。画像の§2.2の著作権許諾、写った本人の同意、別の適法根拠の有無を混同すると、過去と将来の両方の結論を誤る。 [法源の抜粋と版情報](rounds/2026-12-05-eu-gdpr-7-17-21-as-adopted-snapshot.txt)（PR 8439・別の AI の材料・本文が条の読みに当てて採った）

### 19.3 §2.1 第 3 文（束 3 第 1 部・議題 85・2026-12-04・本文 28）

- §2.1 第 3 文（T174） | 別の読み: *"whether it arose before or after this Dedication was applied"* が、法が事前の放棄を許さない報酬の権利（UrhG 63a 条・CDPA s.93B ほか）まで放棄すると主張する | 一意 | 根拠: 第 2 文 *"waives any Covered Right that the law permits to be waived"* と 2.7 の「法の許す限り」が放棄の範囲を法の許す所に限り、第 3 文はその放棄と放棄の中身（補償の権利）の時点を言うだけ。法が許さない報酬は放棄されない（束 L の台帳の「残る（語で閉じない）」の行）
  - **製作者へ貸与権を移した実演家の報酬。** 貸与権指令2006/115/EC第5条1・2項が扱うのは、映画又はレコードの製作者へ貸与権を譲渡した後も著作者・実演家に残る衡平な報酬である。通常のソフトウェア配布から当然に徴収権が生じるわけではなく、該当する録音を含む場合は誰がどの権利を移したかを見る。 [法源の抜粋と版情報](rounds/2026-12-10-eu-rental-directive-2006-115-art5-unwaivable-remuneration-snapshot.txt)（PR 8440・別の AI の材料・本文が条の読みに当てて採った）
- §2.1 第 3 文（T174） | 別の読み: 適用の前の使用について既に判決や合意で確定した請求まで消える | 法の側 | 根拠: 語は「生じた」権利を含むと言い、確定した債権（判決・和解）を一方的な放棄で手放せるかは法域が決める。献呈者が手放したくなければ、適用の前に処理するか、適用しない（一覧の 1.6-6 の逆側・jurisdictions）
  - **ドイツの機器補償で債務者を特定。** UrhG §54は一定の私的複製等が見込まれる機種の製造者等に関わる報酬制度で、個別のコピーをダウンロードした受領者から著作者が直接徴収する利用料とは構造が違う。§2.1の放棄と§2.5(a)の直接徴収を検討するとき、誰に対するどの債権かを先に特定する。 [法源の抜粋と版情報](rounds/2026-12-08-de-urhg-54-device-levy-snapshot.txt)（PR 8479・別の AI の材料・本文が条の読みに当てて採った）

### 19.4 §1.7・§2.6・§5.6・§6.1・§6.5（束 2 第 2 部・議題 86・2026-12-05・本文 28）

- §1.7 第 2 文（T187） | 別の読み: control の定義が 2.5 の約束を借り、2.5(d) がその control を使うので循環する | 一意 | 根拠: 1.7 の *"without breaching an obligation to, or incurring a payment to, another person"* —— 借りるのは「約束をする権利が在るか」で、それは他人への義務と対価という外の事実で決まる —— 値は 1 つに決まる（機械層）
- §1.7 第 2 文（T187） | 別の読み: 株式の支配だけで子会社の請求を左右できる親会社の Dedicator は、子会社の請求を control する | 一意 | 根拠: 1.7 の *"to make as to it the covenant in Section 2.5"* —— 定義は「義務に反さず対価も払わずに約束をする権利」で、株式の支配はその権利を与えない（子会社の取締役の義務）。外れるのは Apache-2.0 の licensable と同じ穴（一覧 1.6-7 の逆側）
- §2.6（T191・T171・T197） | 別の読み: 列挙（*including modification, translation, …*）の外の行為は同意の外 | 一意 | 根拠: 2.6 の *"every act or omission"* と *"including modification, translation"* —— *including* は例示で、同意は侵害しうる行為と不作為の全部。列挙は予見できる同意だけを認める法の読みで、予見されていた行為を示す
  - **デンマークで放棄の範囲を決める利用の種類と規模。** 著作権法3条3項は種類と範囲を限定した利用について人格権を放棄できる余地を残す。特定の展示における氏名省略についての合意と、将来あらゆる媒体で無記名の改変版を配る行為とを同じ放棄で処理しない。§2.6の列挙が広くても個別合意の対象は拡張されない。 [法源の抜粋と版情報](rounds/2026-12-06-dk-ophavsret-lbk1093-s3-s65-s55d-lov676-snapshot.txt)（PR 8441・別の AI の材料・本文が条の読みに当てて採った）
- §2.6（T191・T171・T197） | 別の読み: 同意は、名誉を害する利用（日 著作権法 113 条 11 項）にも及ぶ | 法の側 | 根拠: 同意の届く範囲は法の許す限り（2.7）。名誉・声望を害する利用への事前の包括の同意が有効かは法域が決める（jurisdictions・束 L の台帳の「残る（語で閉じない）」の行）。「意に沿う」の宣言は、この読みを強めるので採らなかった（議題 86）
  - **豪州判決が留保した個別の同意と禁反言。** McCallum v Projector Films [2026] FCA 173 の [689]–[692] では一般的放棄を退けた判断と、それ以外の放棄・禁反言や同意の範囲について判断を留保した部分を分ける。§2.6の包括的文言が効かないことから、具体的な改変への真正な同意まで無効と結論しない。 [法源の抜粋と版情報](rounds/2026-12-06-au-mccallum-2026-fca-173-s10-3-snapshot.txt)（PR 8442・別の AI の材料・本文が条の読みに当てて採った）
- §5.6（T205） | 別の読み: *"the terms or measures it names"* の *measures* が、5.5(b) の名指す手段でなく、第三者（配信の場）の技術的手段も含む | 一意 | 根拠: 5.6 の *"the terms or measures it names"* —— *it names* は 5.5 が名指すものに限り、5.5(b) は *"the terms or measures that the Dedicator applies"* なので献呈者が当てた手段だけ。第三者の手段は 5.2 の約束の外（ドシエの反例）
  - **EUで製品の解析と秘密保持契約を分ける。** 営業秘密指令3条1項(b)は、公衆に提供された製品、又は合法的に占有し情報取得を制限する法的に有効な義務を負わない者による観察・解析等を扱う。専有部を含む装置の貸出しに第三者の守秘義務がある場合、§5.6の献呈者の約束から、装置全体の秘密情報を自由に公表できるとはいえない。 [法源](https://eur-lex.europa.eu/eli/dir/2016/943/oj/eng/)・写しは rounds/ に無い（採掘）（PR 8480・別の AI の材料・本文が条の読みに当てて採った）
- §6.1 第 1 文（T176） | 別の読み: *does not displace … an exception or limitation that a statute places on that right* が、判例の黙示の許諾や禁反言も外さないと言う | 一意 | 根拠: 6.1 の *"an exception or limitation that a statute places on a right, or the exhaustion of a right"* —— 関係節は最初の項（例外・制限）の中に閉じ、消尽は判例で決まる国でも名指しの内（並びの順を機械層の scan_draft_integrity の指摘で入れ替えた）。名指すのは消尽と法令（statute）の例外・制限だけで、判例が献呈から導く許諾・禁反言は第 1 文の前半が閉じる（EPL-2.0 と同じ線）
  - **EUでソフトウェアのバックアップを契約で禁じた例。** ソフトウェア指令5条2項・8条は、使用権を持つ人による使用に必要なバックアップと、これに反する契約条項を扱う。権利者の§2.2の授権が争われても、使用資格と必要性を満たすバックアップの根拠を§6.1が排除したと読まない。第三者への一般配布には同じ例外を転用しない。 [法源](https://eur-lex.europa.eu/eli/dir/2009/24/oj/eng)・写し `rounds/2026-11-19-eu-software-directive-2009-24-art-5-6-8-snapshot.txt`（採掘が照らした）（PR 8484・別の AI の材料・本文が条の読みに当てて採った）
- §6.5（T202） | 別の読み: 9.1 で広く読んだ他の条の許しは「語が与えるもの」で、6.2・6.4 はそれを取り去れない | 一意 | 根拠: 6.5 の *"gives by its words"* と 6.1 の *"beyond what its words give"* —— 9.1 は語の許す最も広い読みを選ぶ規則で、語の外を与えない（6.1 と同じ尺度）。6.2・6.4 は語が与えないもの（商標・データ保護の許し）を言う

### 19.5 束 L 第 1 部（議題 87・2026-12-05・本文 28）

- §2.4（T195） | 別の読み: 許諾を渡した中間の配布者が、許諾者になる | 一意 | 根拠: 2.4 の *"holds these licences directly from the Dedicator, whoever supplied the Work"* —— 誰が供給したかを問わず献呈者から直接持つ（機械層が割った *from whomever* の形を避けた）
  - **南アフリカで契約による非独占許諾を識別。** Copyright Act 98 of 1978 第22条4項の収録本文は、行為から推認される非独占許諾を認め、契約による許諾の撤回には別の規律を置く。改変者が直接許諾を得るという§2.4の設計だけでは、元の権利者とその受け手の間に契約が成立したかは決まらない。 [法源](https://www.wipo.int/wipolex/en/legislation/details/4067)（PR 8443・別の AI の材料・本文が条の読みに当てて採った）
- §2.4（T195） | 別の読み: *"any of those things"* が許諾を指す | 一意 | 根拠: 2.4 の *"whether or not that person has yet received any of those things or acted"* —— *those things* は同じ文の *"the Work, anything derived from it, or a Result"* を受ける（許諾は *these licences*・採掘）
- §2.4（T195） | 別の読み: 適用の後に生まれた人や会社にも、適用の時に許諾が生じた | 法の側 | 根拠: 居なかった者に許諾が生じたと言えるかは法域が決め（特許法 99 条の「発生後に取得した者」の物差し）、その者を守るのは 7.5 の約束（7.4 の受益者として・議題 88 で 7.2 の末から分けた・ドシエ・jurisdictions）
- §7.4（T195） | 別の読み: 新しい 2.4 の *Everyone* が受益者になり、何も受け取っていない者も約束を援用できる | 一意 | 根拠: 7.4 の *"anyone who receives the Work, anything derived from it, or a Result"* —— 受益者は列で名指し、2.4 を指さない（機械層）。議題 89 で列に *"anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes"* を足した（T215 の項 B）—— これも列で、2.4 を指さない
  - **日本法で第三者の受益意思が債務者に届く場面。** 民法537条1・3項の第三者のためにする契約によるなら、第三者が債務者に利益を享受する意思を表示した時に権利が発生する。モデルを受け取ったという§7.4の事実と、特定の約束の履行を求める受益意思の表示は別の事実である。直接許諾にはこの手続を要求しない。 [法源](https://laws.e-gov.go.jp/law/129AC0000000089#Mp-At_537)・写し `rounds/2026-11-16-third-party-beneficiary-minpo-537-crtpa-1999-bgb-328-snapshot.txt`（採掘が照らした）（PR 8444・別の AI の材料・本文が条の読みに当てて採った）
- §8.2(c)（T195） | 別の読み: 7.5 の約束の違反の責任は、主張・行使でないので制限の内 | 一意 | 根拠: 8.2(c) の *"or for a transfer, exclusive licence, or security interest, in each case granted in breach of Section 7.5"*（*in each case* で 3 つ全部に掛ける —— 機械層）（機械層の L3）
- §1.11（T196） | 別の読み: 場の通知がこの献呈を名指すだけで、提出が献呈されると言わない場への提出も Contribution | 一意 | 根拠: 1.11 の *"that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence"*（議題 94 の T230 で明示に・議題 97 の T254 で *a notice* と *that states* の間に通知の時が入った）
- §10.2（T198） | 別の読み: 他人が置いた「All rights reserved」の表示も、何も他の条件に置かない | 一意 | 根拠: 10.2 の *"that the Dedicator placed"* —— 献呈者が置いた表示だけ（他人の表示は 6.1 の他人の権利の側・ドシエ）
- §1.3（T199） | 別の読み: 従業員の OSS 寄与を許す一般の方針が、特許を含む献呈の授権になる | 法の側 | 根拠: 1.3 の *"with that person's authority"* は授権の在る時だけで、授権の中身（特許に及ぶか）は事実と法の問い。表見代理は本文が決めない（ドシエ・jurisdictions）
  - **日本の職務発明で会社が最初から権利を得る条件。** 特許法35条1・3項では、職務発明について会社が通常実施権を持つ場合と、契約・勤務規則等の事前の定めにより特許を受ける権利が発生時から会社に帰属する場合がある。従業員がコードを寄与した事実だけで、会社の特許を第三者に許諾する権限までは示せない。 [法源の抜粋と版情報](rounds/2026-12-06-jp-tokkyoho-35-shokumu-hatsumei-e-gov-api-v2-snapshot.txt)（PR 8446・別の AI の材料・本文が条の読みに当てて採った）
- §10.2（T201） | 別の読み: 署名として採る文が、方式の法の求める書面を満たす | 法の側 | 根拠: 10.2 の *"to the extent the law permits"*（T170 の前の語） —— 満たすかは各法の方式が決める（E-SIGN 7006 条 (5) の *adopted* に揃えた語・民法 550 条は電磁的記録の同視を持たない・jurisdictions）
  - **米国で電子記録と署名意思を区別。** E-SIGN法15 USC §§7001(a), 7006(5) は電子形式だけを理由とする排斥を禁じ、記録との結び付きと署名意思を要求する。ボットが過去の署名付きコミットを複製した記録と、権利者が当該献呈を認証する意思で採用した記録では、同じ署名表示でも§10.2の立証価値が違う。 [法源の抜粋と版情報](rounds/2026-12-04-us-15-usc-7001-7006-esign-snapshot.txt)（PR 8448・別の AI の材料・本文が条の読みに当てて採った）
- §7.2(b)（T203） | 別の読み: 譲渡の後は 2.5(d) の届く請求でなくなるので、後の持ち主は縛られない | 一意 | 根拠: 7.2(b) の *"a right on which rested, when it was transferred or licensed, a claim that Section 2.5(d) reaches"* —— 譲渡・許諾の時に届いていたかで決める（機械層）
- §10.1 の例（T201） | 別の読み: 例の *[Name or pseudonym]* と *[date]* を埋めない通知は、10.1 の通知でない | 一意 | 根拠: 10.1 の *"for example"* —— 例は型で、要件は *"names this Dedication by name and version, or that bears the identifier"* だけ。名と日付は署名と書面の読みを支える任意の語
- §10.4（T196） | 別の読み: 別段の表示は、寄与の中か一緒に公開した記録の中でなければ効かないので、私信の表示は効かない | 一意 | 根拠: 10.4 の *"states, when it is submitted, in the Contribution or in a record published with it"*（議題 94 の T229 で時の句を前へ） —— 私信だけの表示は、受け手が寄与が外れたかを知れないので、この語で外した（法の隙の読み 1 回目 席 1 H3）

### 19.6 議題 87 の採用が残した食い違いの直し（議題 88・T219・2026-12-05・本文 28）

- §7.5（T219） | 別の読み: 7.4 の受益者が頼れる約束に 7.2 の (a)〜(d) が入り、献呈者が承継人の遵守を保証する | 一意 | 根拠: 7.4 の *"the covenants in Sections 2.5, 3.1, 5.1, 5.2, 5.3, 7.5, and 7.6"*（T308 の前の語）（議題 90 で 3.1 を足した） —— 約束の文は 7.5 に分け、7.2 は「縛る」だけの条（機械層の測りで割れを見つけて分けた）
  - **ニューヨーク州で譲受人が契約上の負担を引き受けたか。** 契約上の権利を譲り受けただけの者について、双務契約の負担を積極的に引き受けたかを問う州判例がある。原契約が承継人を挙げた事実、譲渡証書に引受条項がある事実、§7.5に違反した譲渡人への請求を、それぞれ異なる根拠として評価する。 [法源の抜粋と版情報](rounds/2026-12-01-us-ny-succession-assumption-snapshot.txt)（PR 8450・別の AI の材料・本文が条の読みに当てて採った）
- §7.5（T219） | 別の読み: 献呈に服させてのみ譲渡する約束が、作品と無関係な特許にも及ぶ | 一意 | 根拠: 7.5 の *"a Patent Claim that Section 2.5(b) reaches"*（束ごとの比べ読みの両席が独立に HIGH・議題 88 の語は 2.3 が届く請求項で、議題 89 の T215 ⑦ で 2.5(b) が届く請求項へ —— 因果の限りは 2.5(b) が持つので、無関係な特許に及ばないことは変わらない）
- §10.1 の例（T219） | 別の読み: 例の通知の提出の文は、寄与を受け付けない場にも Contribution の規則を課す | 一意 | 根拠: 10.1 の *"for example"* —— 例は型で、寄与が来なければ 1.11 と 10.4 は働かない
- §10.4（T219） | 別の読み: *"submitted for inclusion but is not a Contribution"* が、献呈者自身の物や献呈者が他所から取り込んだ物まで特定の約束に入れる | 一意 | 根拠: 10.4 の *"that was submitted for inclusion"* —— 他人が取り込みのために提出した物だけで、献呈者自身の物も、提出でなく取り込んだ物も入らない

### 19.7 特許の枝・存続期間・適用の時・10.2 の外形（議題 89・T215・T216・T220・T221・2026-12-05・本文 28）

- §2.3（T215） | 別の読み: 許諾の届く請求項を献呈者が支配するかを、受け手が行為をする時に測る | 一意 | 根拠: 2.3 の *"controls when this Dedication is applied or when the Dedicator later acquires it or at any later time controls it"*（議題 97 の T260 で取り戻しを）—— 時を名指す
  - **ドイツの従業者発明報酬と特許支配の判定。** ArbnErfG §9 の従業者の相当報酬請求は、使用者が職務発明を取得したことを契機とする。§1.7で問う第三者への支払が当該許諾により発生するかを判断する際、既発生の雇用上の報酬と、特定ライセンスを付与すると追加で生じる支払を区別する。 [法源の抜粋と版情報](rounds/2026-12-06-de-arbnerfg-9-employee-invention-compensation-snapshot.txt)（PR 8452・別の AI の材料・本文が条の読みに当てて採った）
- §2.5(b)（T215） | 別の読み: 2.3 の (a)(b) を借りると柱書の支配の限りまで運び、許諾できない請求項が約束からも外れる | 一意 | 根拠: 2.5(b) の *"whether or not the Dedicator controls it"*
- §2.5(b)（T215 の項 B） | 別の読み: 下流の取得者への約束が、その者の他の製品にまで及ぶ | 一意 | 根拠: 2.5(b) の *"in respect of that thing"*
  - **米国の消尽後に新品を製造する場合。** Quanta と Bowman が区別するのは、適法に販売された個体の使用・再販売と、新しい特許製品の製造である。購入した機器と同型の機器を新製する人は、最初の売買だけに依拠できず、§2.3の製造許諾または別の根拠が自らの行為に届くかを調べる。 [法源の抜粋と版情報](rounds/2026-12-04-us-quanta-bowman-specht-snapshot.txt)（PR 8454・別の AI の材料・本文が条の読みに当てて採った）
- §1.7（T215） | 別の読み: 手放した後も Patent Claim であることが、新しい行為への許諾や、7.2(b) を越えて譲受人への拘束を生む | 一意 | 根拠: 2.3 の許諾は *"controls when this Dedication is applied"* の時に生じ、譲受人を縛るのは 7.2(b) の *"a Patent Claim that Section 2.5(b) reaches"* だけ
- §5.4(a)（T215） | 別の読み: 5.4(a) の *"outside what Section 2.3 reaches"* が、2.3 の外で 2.5(b) の内の請求項（所有するが許諾できない）を約束から外す | 一意 | 根拠: 5.4 の柱書 *"Sections 2.5(d) and 5.1 do not reach"* —— 2.5(b) を名指さない
- §2.4（T216） | 別の読み: *"revival of that right or claim"* の先行詞が *"the full term"* | 一意 | 根拠: *"each Covered Right and Patent Claim they reach and any extension, restoration, or revival of that right or claim"* —— *that right or claim* は権利と請求項だけを受ける
- §10.2（T220） | 別の読み: 手元の file に通知を置いただけで適用になり、全ての者に許諾が生じる | 一意 | 根拠: 10.2 の *"only when that person, or another with that person's authority, makes the material available"* —— 必要条件
- §10.2（T220・T221） | 別の読み: 他人の通知つきの物を渡すだけで、第 1 文の字面を満たして適用になる | 一意 | 根拠: 第 1 文は *"only when"* の必要条件で、渡す場面は *"unless done in a way that a reasonable recipient would understand as applying it"* が決める
- §10.2（T221） | 別の読み: fork の root の通知を残して足した物まで献呈する | 一意 | 根拠: *"Leaving in place a notice that came with material received, even where one adds material of one's own beside it, is not, by itself, making anything available with such a notice."*（議題 95 の T228・議題 104 の T288 で第 1 文の要件に結んだ）
- §10.2（T220） | 別の読み: 公開のサイトに置いた時点でまだ誰も取得していなければ適用が無く、2.4 の許諾は最初の取得の時に生じる | 一意 | 根拠: 10.2 の *"to the public or to someone who receives it"* —— 公衆への提供で決まり、取得を待たない
- §10.2（T220） | 別の読み: 提出の肢の主語が、直前の受け取る人（*someone who*）に掛かる | 一意 | 根拠: 受け身の *"or when it is submitted as a Contribution"* —— 主語を持たない
- §10.2（T220） | 別の読み: 範囲の文の *applies* が「通知を置けば適用する」と読め、頭の文と 2 つの時が立つ | 一意 | 根拠: *"At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies"*（T321 の前の語）
- §10.2（T220） | 別の読み: 識別の無い通知（最も多い形）だけが、時の句を受け継がず「置いた時に適用」と読める | 一意 | 根拠: 1 つの文の *"and, if it identifies none, to the material it accompanies"* —— 頭の *"At the time Section 10.2 states"* が両方の目的語を支配する
- §10.2（T220） | 別の読み: 招待制の場への提出は「他の人への提供」でないので、10.4 の適用と食い違う | 一意 | 根拠: 10.2 の *"or when it is submitted as a Contribution, as Section 10.4 states"*

### 19.8 束 L 第 2 部（議題 90・T206〜T213・T223〜T226・2026-12-05・本文 28）

- §1.4・§7.4（T212） | 別の読み: You が全員になり、7.4 の受益者も全世界に広がる | 一意 | 根拠: 7.4 は *"Anyone who receives the Work, anything derived from it, or a Result, or who obtains"* —— You を使わず列で名指す
- §9.1（T212・T226） | 別の読み: 献呈者が 9.1 で自分の約束を狭く読ませる / 8 の免責が受け手に有利に狭く読まれる | 一意 | 根拠: *"Section 9.1 does not apply to Section 8, or operate in favour of a person in that person's capacity as a Dedicator"*
  - **中国の個別合意と定型条項の優先関係。** 民法典498条には通常の理解、複数の解釈がある場合の提供者に不利な解釈に加え、定型条項と個別条項が衝突する場合は個別条項に従う規律がある。上流から直接得た§2.2の許諾と、別当事者間で交渉された有償サービス条項の衝突を§9.1だけで処理しない。 [法源の抜粋と版情報](rounds/2026-12-07-cn-civil-code-498-standard-terms-contra-proferentem-snapshot.txt)（PR 8456・別の AI の材料・本文が条の読みに当てて採った）
- §8.2(c)（T207） | 別の読み: 法が強いる協力（証言・文書の提出）で上限の無い責任を負う | 一意 | 根拠: *"other than as the law requires"*
- §3.1（T209） | 別の読み: 約束の限り（Work を名指す）が撤回と信頼の否認にも掛かる | 一意 | 根拠: 限りは *"and will make none that identifies the Work"* の約束の句の中だけで、第 3 文は *"any Reservation in respect of the Work"* のまま
- §8.2(a)（T210） | 別の読み: *resulting from negligence* が *personal injury* だけに掛かり、*death* は原因を問わない | 一意 | 根拠: *"in either case resulting from negligence"*（T262 の前の語）
- §5.2（T223） | 別の読み: 他人が付けた権利管理情報の除去まで許す | 一意 | 根拠: *"in each case applied or attached, at any time, by or on behalf of the Dedicator"*
  - **日本の権利管理情報が形式変換で失われる場合。** 著作権法113条8項2号には故意の除去・改変のほか、記録・送信方式の変換に伴う技術上の制約その他のやむを得ない場合について除外がある。単にタグが消えたという出力だけで違反とせず、意図と変換時の制約を確認する。§5.2の授権範囲は別に判定する。 [法源の抜粋と版情報](rounds/2026-12-05-jp-chosakukenho-113-8-2-1-22-rights-management-information-snapshot.txt)（PR 8457・別の AI の材料・本文が条の読みに当てて採った）
- §10.4（T224） | 別の読み: 守秘の下の寄与が提出の時に献呈される | 一意 | 根拠: *"A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available"*
- §2.4（T225） | 別の読み: 行使しない許諾が法の既定で失効する | 一意 | 根拠: *"None of these licences lapses because it is not exercised."*
- §10.2（T213） | 別の読み: 適用の後に置いた狭い通知が、献呈済みの素材を外す | 一意 | 根拠: *"placed no later than the time Section 10.2 states, or, for a Contribution, its submission"*
- §4.1（T226） | 別の読み: 8 の責任の制限が、4.1 の禁じる受け手への制限に当たる | 一意 | 根拠: 4.1 の *"or as Section 8 states"*
- §8.1（T206） | 別の読み: 5.3・7.1 の信頼を足した文が、どの条も効くという保証になる | 一意 | 根拠: *"and neither of those Sections warrants that any Section is effective"*
- §9.2（T211） | 別の読み: 改訂を許さない法でも改訂を指示する | 一意 | 根拠: *"is to be reformed there, where the law permits,"* —— 許さない所では第 2 文の切り離し
  - **英国で切り離しが条項の書き直しになる境界。** Tillman [2019] UKSC 32 は雇用契約の競業制限を扱い、残りの語の追加・修正なしに削除できるかを問う。§9.2に基づき免責額や期間を書き足す提案は、数語を切り離す操作とは異なる。同判決だけでオープンライセンスの全面的な再形成権限を導かない。 [法源の抜粋と版情報](rounds/2026-12-04-uk-tillman-v-egon-zehnder-2019-uksc-32-severance-snapshot.txt)（PR 8460・別の AI の材料・本文が条の読みに当てて採った）

### 19.9 法の隙の読み 2 回目（議題 94・95・2026-12-06・本文 28）

- §10.2（T227） | 別の読み: *ACD-1.6 OR MIT* の file が Work から外れる | 一意 | 根拠: *"puts under other terms instead of this Dedication"*
- §10.2（T228） | 別の読み: fork の根の通知を残して足した物が献呈される | 一意 | 根拠: *"does not by itself apply this Dedication to anything"* —— **2026-12-09: この根拠の語は議題 104 の T288 で改まった（今の根拠は 19.13 の T288 の行）**
- §10.4（T229） | 別の読み: 「特許の許諾を除く」と書いた寄与者が、明示に反して特許まで献呈する | 一意 | 根拠: *"a statement withholding any part of what this Dedication gives withholds all of it for the person on whose behalf it is made"*（議題 97 の T253 で人ごとに）
- §2.5(b)（T232） | 別の読み: 献呈の前の契約が求める限り、献呈者が自分で訴えることも約束の外 | 一意 | 根拠: 限りは *"from assisting the owner of a claim of a patent … to assert or exercise it"* —— 助力だけ
- §6.1（T235） | 別の読み: Work の写しの無償の配布から法が黙示の許諾を生じさせる | 一意 | 根拠: *"from the Dedicator's own supply of anything other than the Work"* —— **2026-12-09: 議題 104 の T287 で語と効果が改まった（今の読みは 19.13 の T287 の行 —— 法が Work の供給から生む黙示の許諾は外さない）**
- §2.6（T237） | 別の読み: Work に含まれた旧版を外で使う行為にも放棄が及ぶ | 一意 | 根拠: *"except as to any part of it as contained in the Work"*
- §1.12（T241） | 別の読み: *use* が 2.2 の列の狭い意味で、2.5 の受け皿の約束が配布・改変に届かない | 一意 | 根拠: *""Use" of the Work or of a Result includes every act that Section 2.2 or 2.3 names"*
- §7.6（T248） | 別の読み: 仮名の献呈者に身元を公にさせる | 一意 | 根拠: *"does not require the Dedicator to make public an identity that the Dedicator has not made public"*

### 19.10 法の隙の読み 2 回目の残りと他の AI の提案（議題 97・2026-12-07・本文 28）

- §4.2（T258） | 別の読み: 献呈を知らずに使った者が承諾者になり、承諾者としての義務を負う | 一意 | 根拠: *"an act that this Dedication permits may accept it"* —— 承諾とみなさず、法に預ける
- §4.2（T258） | 別の読み: 2.5 の約束まで承諾を要する申込みになる | 一意 | 根拠: *"for a licence in Section 2.2 or 2.3 to arise"*（T315 の前の語） —— 許諾だけ
- §10.4（T253） | 別の読み: 共同の寄与で A の留保が B の献呈を外す | 一意 | 根拠: *"does not affect another person's application of this Dedication"*
  - **ドイツで共同寄与の部分を別々に利用できる場合。** UrhG §8(1) の共同著作の要件には、各人の寄与を別々に利用できないことが含まれる。一つのPRで同時に提出された独立した二ファイルと、分離利用できない共同制作物では、片方の著作者の留保後に残る許諾の実用上の範囲が違う。 [法源の抜粋と版情報](rounds/2026-12-06-de-urhg-8-fr-cpi-l113-3-coauthors-share-waiver-snapshot.txt)（PR 8461・別の AI の材料・本文が条の読みに当てて採った）
- §1.11（T254） | 別の読み: 提出の後に場が置いた通知で、先の提出が献呈になる | 一意 | 根拠: *"available to the person submitting the material before it is submitted"*（T267 の前の語）
- §1.7（T260） | 別の読み: *now* を読む時と取り、適用の時に支配した請求項が外れる | 一意 | 根拠: *"when the Dedicator applies this Dedication or at any later time"*

### 19.11 法の隙の読み 3 回目の A 節（議題 100・2026-12-08・本文 28）

- §2.5(b)（T261） | 別の読み: 行使できる請求項の約束が、Work と無関係な献呈者の全特許に及ぶ | 一意 | 根拠: 第 2 の肢にも *"as paragraph (a) or (b) of Section 2.3 states"*
- §8.2(a)（T262） | 別の読み: 詐欺・故意の例外が過失から生じた場合に限られる | 一意 | 根拠: *"liability for death or personal injury resulting from negligence, or for fraud, wilful misconduct, or gross negligence"* —— 限りの句は *death or personal injury* の直後で、詐欺の肢は後ろ —— 直前の語だけに掛ける読み（過失によらない死亡）は文の上で立つが、承認済み 6 本と UCTA 2 条 1 項の同じ並びは両方に掛けて読まれる
- §4.2（T265） | 別の読み: 献呈者の死亡・解散・譲渡の後に初めて行為する者には承諾する申込みが無い | 一意 | 根拠: *"does not lapse on the Dedicator's death, dissolution, or any transfer"*
- §7.6・§10.4（T266） | 別の読み: 8.2 の下で約束の救済が無い | 一意 | 根拠: *"which does not limit an order to perform it"*

### 19.12 法の隙の読み 3 回目の B 節（議題 101・102・2026-12-08・本文 28）

- §2.5(a)（T271） | 別の読み: 集管に任せたままの献呈者が 2.5 の「授権・助力しない」を破り続ける | 一意 | 根拠: *"Paragraph (a) does not require the Dedicator to withdraw a right from, or to act against, a collective management organisation"*
  - **管理委託後に残る非営利利用の個別許諾。** VGG §11および指令2014/26/EU第5条3項には、管理委託した権利でも非営利の利用について本人が許諾できる仕組みがある。この限定的な許諾余地を、§2.2で営利利用を含む全権利を本人が再許諾できる証拠として使えない。委託した権利・利用類型ごとに確認する。 [法源の抜粋と版情報](rounds/2026-12-05-de-urhg-31-vgg-11-crm-directive-5-exclusive-and-cmo-snapshot.txt)（PR 8467・別の AI の材料・本文が条の読みに当てて採った）
- §5.4(a)（T272） | 別の読み: fork が通知を保つことに献呈者の商標の請求が約束の外で立つ | 一意 | 根拠: *"other than a claim that rests only on retaining a notice that came with the Work"*
- §2.2（T273） | 別の読み: 目的の文が、名指していない利用の種類を許諾の外に置く（目的で範囲を量る法で狭く読む） | 一意 | 根拠: *"every type of use, known or unknown, be permitted as fully as if no Covered Right subsisted"*
- §1.12（T282） | 別の読み: 「献呈を当てた時」が後の版の適用の時 | 一意 | 根拠: *"the first time the Dedicator applied it to any part of the Work"* —— **2026-12-09: 議題 104 の T290 で素材ごとの時点へ改まった（今の根拠は 19.13 の T290 の行）**

### 19.13 法の隙の読み 4 回目（議題 104・2026-12-09・本文 28）

- §10.2（T289） | 別の読み: 寄与者の「ACD-1.6, non-commercial only」が、10.2 では全部の献呈、10.4 では何も献呈しない | 一意 | 根拠: *"Except as to a statement that Section 10.4 describes, a notice that adds terms … puts nothing under other terms"* —— 寄与者の文は 10.4 が決める
- §10.2（T288） | 別の読み: fork が自分の file を根の通知とともに提供すれば、第 1 文でその file が献呈される | 一意 | 根拠: *"is not, by itself, making anything available with such a notice"*
- §1.12（T290） | 別の読み: 後のリリースの素材の時点が最初の献呈まで遡る | 一意 | 根拠: *"as to any material, the time the Dedicator applied it to that material"*
- §6.1（T287） | 別の読み: 第 1 の句を特許に限ったので、著作権の側では献呈が語の外の許しを足す（目的に要る利用を法が補う働きを、献呈の語が広げる） | 一意 | 根拠: *"This Dedication gives no patent licence by implication beyond what its words give"* は語の外へ足さない対象を特許に限る文で、著作権の側の許しを足す文ではない —— 2.2 は *"every type of use, known or unknown"* を既に語で許し、法が補う働き（コスタリカ 16 条の型）を外さないだけ。逆の読み（法の黙示が Work の供給から生じる）は意図した効果で、*"excludes no licence that the law implies from the Dedicator's own supply of the Work or anything else"* が語で言う
- §1.11（T291） | 別の読み: agent が出した提出は、通知が提出に使う system に示されていれば寄与になる | 一意 | 根拠: 1.11 は通知が *"shown, where the material is submitted, to the person submitting it before it is submitted"* ことを求め、system の肢は消えた —— 人が通知を受けていなければ寄与にならない（逆側: 議題 100 の T267 が拾いたかった場面が外れる・ADOPTING の 1.6 の段の (4)）

### 19.14 法の隙の読み 4 回目の残り（議題 105・2026-12-09・本文 28）

- §2.5(a)（T293） | 別の読み: 放棄が団体を通した徴収まで及び、末文（団体に反して動かない）と張る | 一意 | 根拠: *"any right to collect royalties directly from You"* —— 直接の徴収だけ。献呈の後の新しい頼みは柱書の *"not to authorise or assist"* が閉じる。委ねた素材と権利を示す約束は、知っていれば示す義務の型が承認済み 3 本（MPL-1.1・SPL-1.0 の 3.4(a)・RPL-1.5 —— 寄与者の義務）に在り、許諾する側の約束としては 0（新しさの不利・採掘の照合 PR 8323）
- §5.4(a)（T296） | 別の読み: 2 つ目の *other than* がプライバシーの肢か商標の肢か | 一意 | 根拠: *"indication of origin (other than a right of privacy, publicity, or personality), other than a claim that rests only on"* —— プライバシーの肢を括弧で名詞句の直後に置いた
- §1.11（T298） | 別の読み: 寄与の契約を求める場が「他の条件に置く」になり寄与が生じない | 一意 | 根拠: *"a term that Section 5.4(d) describes does not by itself do so"*
- §2.3（T294） | 別の読み: 文書が教える方法を新しく書いた実装は「派生」でなく、特許の許諾の外 | 試作 T294 | 根拠: *"anything derived from it"* に定義を置かない（議題 105・政策・台帳 LH-95 は残る）—— 2.3(a) の因果で届く読みと、*practise … the Work* の外と論じる読みが割れる
- §4.1（T295） | 別の読み: *or as Section 8 states* の参照の先が定まらない | 一意 | 根拠: *"or as Section 8 states"* —— 8 の責任の制限を 4.1 の禁じる制限と読ませない（議題 90 の T226・逐条 4.1 の行・議題 105 で変えない）
- §7.2(b)（T297） | 別の読み: 献呈の前の譲受人も縛る | 一意 | 根拠: *"is, after this Dedication is applied, transferred"*
- §5.4(a)（T299） | 別の読み: fork の「X の library で作った」に、X の商標の請求が約束の外で立つ | 一意 | 根拠: *"or on nominative reference that Section 6.2 describes"*
  - **米国で真の依存関係の表示が推薦表示に変わる場合。** Lanham Act §43(a)(1)(A) は出所・関係・スポンサー等について混同を生じさせるおそれを問う。READMEの依存ライブラリ一覧に事実を記す場合と、製品広告の認証ロゴとして表示する場合は判断材料が異なる。§6.2が残す指名的言及だけで後者まで許諾されたとは読めない。 [法源の抜粋と版情報](rounds/2026-12-08-us-15-usc-1125-a1-lanham-43a-cornell-snapshot.txt)（PR 8470・別の AI の材料・本文が条の読みに当てて採った）
- §10.1（T300） | 別の読み: 例の通知が、データ保護まで 2.5(d) の約束が及ぶと読ませる | 一意 | 根拠: *"Section 2.5(d) covenants not to assert some claims of privacy, publicity, or personality"*

### 19.15 本文の種（議題 108・2026-12-10・本文 28）

- §10.4（T192） | 別の読み: 他人の ACD の物を通知ごと渡しただけの人が、10.4 で献呈者になる | 一意 | 根拠: *"other than to material that the person only passed on with another person's notice of this Dedication"*
- §2.3(b)（T193） | 別の読み: 処理されたことだけで学ばれたと「示される」—— 証拠の評価を本文が決める | 一意 | 根拠: *"A feature is not learned or extracted from the Work merely because the Work was processed"* —— 範囲の形
- §7.4（T170） | 別の読み: *so far as* と *to the fullest extent* が違う限りを言う | 一意 | 根拠: 同じ役の句は *"to the fullest extent the law permits"* の 1 つの形（9.2 *where the law permits* と 4.2 *So far as the law requires* は役が違う）
- §9.2（T301） | 別の読み: 無効の 1 語（*not*）だけを切り離す | 一意 | 根拠: *"any part of one that can stand alone"*
- §1.11（T302） | 別の読み: 献呈者の Work がまだ無い新しい repository への最初の寄与は Contribution でない | 一意 | 根拠: *"or in material offered with a notice of this Dedication"*
- §5.6（T303） | 別の読み: 2 条が献呈者の Result の別の権利まで許諾する／逆に 2.3 の特許の許諾を Result について外す | 一意 | 根拠: *"Section 2 grants, surrenders, or covenants nothing as to a right in such material other than a Covered Right or a Patent Claim"*（T311 の前の語） —— *or a Patent Claim* が 2.3・2.5(b) を残す（ドシエの条件）
- §5.6（T305） | 別の読み: 更新を続けるデータベースの権で、中身である Work の抽出を止める | 一意 | 根拠: *"The Dedicator will not assert a right in that material against the extraction or re-utilisation of what is the Work"* —— 逆側: 献呈者に重い（T308 で 7.4 と 8.2(c) の列に入り、違反の責任は制限されない）。ライセンサー自身の不主張・不行使の約束は承認済み 56 本に 2（CECILL-2.1・EUPL-1.2）で、責任の制限の外に名指す型は 0（採掘・PR 8389 の写し）
  - **EUで更新データベースに独自の保護期間が生じる要件。** データベース指令10条3項は、内容の実質的変更が質的又は量的に新たな実質的投資を表す場合に、結果としてできたデータベースに独自の期間を与える。日付の更新や誤植の訂正だけで自動更新されるとは扱わない。§5.6の不行使を検討する前に、新たな権利の対象と投資を特定する。 [法源](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:31996L0009)・写し `rounds/2026-12-04-unwaivable-remuneration-de-uk-fr-db-art10-snapshot.txt`（採掘が照らした）（PR 8475・別の AI の材料・本文が条の読みに当てて採った）
- §8.2(c)・§7.4（T308） | 別の読み: 5.6 の不主張の約束だけが責任の制限の内で、受益者が頼れない | 一意 | 根拠: *"in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6"*・*"Sections 2.5, 3.1, 5.1, 5.2, 5.3, 5.6, 7.5, and 7.6"*
- §10.7（T304） | 別の読み: 6.1 の「献呈者以外の者の権利に影響しない」が 10.3・10.5 の本文の作者の許しを空にする | 一意 | 根拠: *"Section 6.1 does not limit the permissions in Sections 10.3 and 10.5, which the authors of this text give"*
- §2.1（T306） | 別の読み: 放棄が移転と読まれ、移転の規律（書面・期限・対価）が当たる | 法の側 | 根拠: *"The surrender transfers no right to any person."* —— 承認済みに前例 0（CC0 にも無い・新しさの不利）・法が放棄を移転と扱うかは jurisdictions（メキシコ 30 条・33 条）
- §5.3（T170） | 別の読み: *so far as the law allows* と *to the fullest extent the law permits* で禁反言の及ぶ限りが違う | 一意 | 根拠: *"To the fullest extent the law permits, the Dedicator is estopped from doing so"* —— 同じ役の句は 1 つの形
- §2.6（T307） | 別の読み: *no other work of the Dedicator* の *work* が定義語の Work と読まれる | 一意 | 根拠: *"no other material of the Dedicator"*

### 19.16 法の隙の読み 5 回目の語で閉じる型（議題 111・2026-12-10・本文 28）

- §2.5(a)（T309） | 別の読み: 示す約束の違反に救済が無い／適用の時に既に Work に在った素材を拾わない | 一意 | 根拠: *"when it applies this Dedication to, or includes in the Work, that material, so that a person or an automated system can determine them. That undertaking is subject to Section 8.2, which does not limit an order to perform it"* —— 逆側: 損害は 8.2 の制限の内（10.4 と同じ扱い・政策）
- §7.4（T309） | 別の読み: 2.5(a) の示す約束が *the covenants in Sections 2.5* に入るか割れる | 一意 | 根拠: *"the undertakings in Sections 2.5(a) and 10.4"*
- §5.6（T311・T312） | 別の読み: 埋め込んだ写しの人格権・2.5(d) の請求が第 3 文で外れる／回避の禁止の法の力で Work の取り出しを止める | 一意 | 根拠: *"other than a right in the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(d) describes"*・*"to the extent the circumvention is effected by exercising, as to what is the Work, a permission this Dedication gives"* —— 逆側: 手段は事実として 1 回で破られる（放棄の範囲だけを限る・GPL-3.0 §3 と同じ交換）
- §1.11（T313） | 別の読み: 共著者の 1 人の印で寄与の全部が外れる | 一意 | 根拠: *"is excluded as to that person, and as to any person with whose authority that person marks it"*
- §10.4（T313・T316） | 別の読み: 出すだけの人が作った人を外す／守秘の寄与の時が 10.2 との輪になり、提出と公開の間の譲受人が縛られない | 一意 | 根拠: *"or another with that person's authority"*・*"first made available by anyone"*・*"Sections 7.2 and 7.5 then apply as from its submission"*
- §2.1（T314） | 別の読み: 共有者の全員が献呈しても、どの持分も放棄されない | 一意 | 根拠: *"until every other holder of that right has applied this Dedication to its share or is bound by it under Section 7.2"* —— 逆側: 条件付きの放棄を許さない法では 2.7 が受ける（法の層）
- §4.2（T315） | 別の読み: 約束・同意・放棄に承諾の道が無い | 一意 | 根拠: *"for any licence, consent, waiver, or covenant in this Dedication to arise or bind"* —— *surrender* は列に入れない（公有にする一方の行為を申込みと読ませない）
- §2.3（T317・T318） | 別の読み: (a) と (b) の両方を要する／所有するが支配しない請求項に許諾が届く | 一意 | 根拠: *"; or (b)"*・*"The licence reaches only a Patent Claim that the Dedicator controls"*
- §6.1（T319） | 別の読み: 支配だけの請求項の持ち主が 6.1 を盾にする | 一意 | 根拠: *"except as Sections 2.3, 2.5(d), and 7.2 state"* —— 2.5(b) は持ち主の権利に触れないので名指さない
- §1.6（T320） | 別の読み: 手放した後の権利は Covered Right でなく、2.5(a)・7.2(b) の外 | 一意 | 根拠: *"A right that is a Covered Right when the Dedicator applies this Dedication or at any later time remains one after the Dedicator ceases to hold it"* —— 2.1 の放棄は譲受人の手で新しく効かない（献呈者が持つ時に効く）
- §10.2（T321） | 別の読み: 代理人の置いた通知が範囲の規則の外 | 一意 | 根拠: *"placed by a Dedicator, or another with the Dedicator's authority"*
- §1.7（T322） | 別の読み: 適用の時に譲った請求項は「手放した後も Patent Claim」に入らない | 一意 | 根拠: *"when the Dedicator applies this Dedication or at any later time remains a Patent Claim"*
- §1.3（T323） | 別の読み: 承継人が承継した物について献呈者になる | 一意 | 根拠: *"makes no person a Dedicator; Section 7.2 states how such a person is bound"*
- §7.2(b)・§7.5（T325） | 別の読み: 5.6 の不主張の約束が、献呈者がデータベースを譲ると譲受人に届かない | 一意 | 根拠: *"or a right in material that Section 5.6 describes"*・*"to the extent that Section 5.6 states the Dedicator will not assert it"* —— 逆側: 献呈者に重い・データベースの権は EU・英国など限られた法域

