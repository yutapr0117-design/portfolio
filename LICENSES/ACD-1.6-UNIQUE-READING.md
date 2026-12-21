---
file: LICENSES/ACD-1.6-UNIQUE-READING.md
audience: 次のセッションの実装者（一次読者）/ 監査人 / 法律家
last-updated: 2026-12-18
canonical-ref: LICENSES/ACD-1.6-DRAFT.txt（読む本文）/ LICENSES/ACD-1.5-UNIQUE-READING.md（1.6 草案で動かしていない条の行）/ .github/scripts/measure_legal_uncertainty.py（section19 が行を数える）
---

# ACD-1.6 草案の法的解釈を一意に定める —— 動かした条の「最も強い別の読み」

1.6 草案は ACD-1.5（2026-12-04 に凍結）の本文から始まる。この冊には、1.6 草案が 1.5 から動かした条の行だけを書く。動かしていない条の行は `ACD-1.5-UNIQUE-READING.md` の §19 が持ち、その読みは 1.6 草案のその条にもそのまま当たる（写すと 2 冊が drift する・議題 73）。条を動かす PR は、同じ commit でこの冊に行を足す（Check 470 の作業版の読みの冊の枝）。

## 19. 法的解釈を一意に定める —— 1.6 草案で動かした条（2026-12-04〜）

**行の形**: 1.5 の冊の §19 と同じ（`- §x.y | 別の読み: … | 一意 / 試作 Tnn / 法の側 | 根拠: …`）。型も同じ（先行詞・修飾の掛かり先・量化・or・including・定義語の混用・時点・主語・否定の範囲）。

### 19.1 §2.3 と §7.2（束 1・議題 74・2026-12-04・本文 28）

- §2.3 末文（T175） | 別の読み: 寄与の一部だけが取り込まれた（cherry-pick・squash）とき、*"when the Contribution was first included in it"*（T386 の前の語 —— 今は *that Contribution*） が寄与の全体について満たされ、取り込まれなかった部分との組み合わせも取り込みの時の素材で測られる —— または逆に、寄与の全体が提出の時で測られる | 試作 T175 で入った | 根拠: §1.2 は Work にその分けられる各部分を含め、1.3 第 2 文で寄与の Dedicator の Work は寄与そのものなので、取り込まれた部分と取り込まれなかった部分は Work の別の部分として読み、取り込まれた部分は取り込みの時、取り込まれなかった部分は *"if the Contribution was never included in it"*（T386 の前の語） の側（提出の時）で測る。逆側: 分けられない形で一部だけ取り込まれた寄与は割れが残る（ドシエの反例・逐条に書いた）
- §2.3 末文（T175） | 別の読み: *"first included in it"* の取り込みは、提出先の素材への取り込みでなく、作業中の branch への取り込みでも足りる | 一意 | 根拠: *"the material it was submitted for inclusion in"* は 1.11 が名指す提出先（Dedicator・repository・forum で、*"offers the Work, to the public or to those invited to contribute"*（T302 の前の語） もの（議題 87 で 1.11 の語が変わり、議題 97 の T254・議題 100 の T267 で通知の時と示す相手を足した））の素材で、取り込みはその素材への取り込みを言う。逆側: repository の既定の branch と公開した版がずれる運用では、どちらを「その素材」と読むかが割れうる
- §7.2(b)（T185） | 別の読み: *"is or becomes entitled to enforce it, or to recover for its infringement, against others"* の *it* が、Covered Right か Patent Claim でなく、排他的な許諾そのものを指す | 一意 | 根拠: 先行する名詞は *"a Covered Right, a claim that was a Patent Claim when it was transferred or licensed, or a right on which rested"*（T215 の前の語） の列で（議題 87 で 7.2(b) の語が変わった）、*enforce* と *infringement* の目的語になれるのは権利か請求項だけ（許諾は侵害されない）
- §4.2 | 別の読み: 日本商法の下で、法人（商人）の献呈者が公開した ACD の申込みは、承諾期間の定めがないため相当期間経過後に商法 508 条 1 項で一律に失効する（あるいは逆に §4.2 の通知不要表示だけで商法 508 条の適用が確実に外れる） | 法の側 | 根拠: 日本商法 508 条 1・2 項（写し `rounds/2026-12-11-jp-shoho-508-e-gov-api-v2-snapshot.txt`・e-Gov 法令 API v2 取得・行き先: jurisdictions の日本の段）は、商人である隔地者間において承諾期間を定めずに契約の申込みを受けた者が相当期間内に承諾の通知を発しなかったときは申込みがその効力を失うと定める（2 項で民法 524 条準用）。有利な側: §4.2 は承諾の通知を不要と明示して民法 527 条の枠組みを採り、さらに §2.1 の公有放棄および §2.2・§2.3 の許諾は法が許す限り双務契約の成立に依存しない構造となっている。逆側: 商法 508 条 1 項が「承諾の通知を発しなかったとき」を要件としているため、通知を要しない申込み（民法 527 条）や公衆宛ての公開献呈に 508 条の失効が及ぶか否かは条文からは一意に決まらず、商人間で後から利用を開始する受け手に対する申込みの存続は日本法の解釈に委ねられる（同写しは WebFetch 経由の 2 片であり全文のバイトコピーではない・2026-12-21 追記・Gemini）
- §7.2(b)（T185） | 別の読み: 行使の資格を判定する時点 —— 許諾の時に行使できない者は、後から資格を得ても縛られない | 試作 T185 で入った | 根拠: *"is or becomes entitled"* が資格を得た時から縛る（ドシエの反例を閉じた語）。逆側: 資格を得る前の行為は約束違反にならない —— その間は受け手を訴える資格も無いので害は生じない
- §7.2(b)（T185） | 別の読み: 行使できるかは当事者適格の法で決まるので、同じ排他的ライセンシーが国によって縛られたり縛られなかったりする | 法の側 | 根拠: 採掘の材料（readings-8 §1.526・jurisdictions）—— 英国 CDPA s.101 は書面の排他的ライセンシーに訴える権利を与え、日本の著作権法 112 条 1 項は差止めの請求者に独占的ライセンシーを挙げない（賠償は判例の問い・確かめていない）。受け手の守りは、どの国でも「受け手を訴えられる者は縛られる」で揃う

### 19.2 §2.5(c)・§5.4(b)・§6.4（束 2・議題 79・2026-12-04・本文 28）

- §2.5(c)（T177） | 別の読み: 7.2(c) が 2.5(c) について縛る死後の行使者ほかは、自分が別に持つ人格権（共著者でもある相続人）まで *"any Moral Rights in the Work"* で縛られる | 法の側 | 根拠: 1.4 §12.2・§12.4 にも在った読み（ドシエ）。1.3 末文（承継しても Dedicator から得たのでないものについて Dedicator にならない）は逆の向きに働くが、7.2 は Dedication の全体で縛るので割れは残る。相続人を約束で縛れる範囲は法域が決める（jurisdictions）
- §2.5(c)（T177） | 別の読み: *"not to assert or exercise against You … any Moral Rights in the Work"* は、Dedicator が著作者の代理として行使する場面を外す | 一意 | 根拠: 2.5(c) は持ち主を限らないので、Dedicator が自分で行使するのが誰の人格権でも約束に当たる（1.4 §12.2 と同じ）。授権・助力しない肢は 2.5 の頭の語
- §5.4(b)（T186） | 別の読み: 義務の肢の *"a false representation that Section 6.3 describes"* が、名を使わない義務や真実の帰属を述べる義務まで含む | 試作 T186 で入った | 根拠: 6.3 が述べるのは Dedicator が書いた・推した・承認した・後援した・関係すると装う虚偽の表示で、名の使用そのもの（6.2 の nominative reference）でも真実の帰属でもない —— *false* を残したので中身だけを受ける読みは立たない（機械層の測り）。逆側: 請求の肢は虚偽の言明一般（モデル出力の名誉毀損まで・1.5 の冊の §5.4(b) の行）を残し、義務の肢は 6.3 の型だけ —— 利用規約の「私たちについて虚偽を言うな」は 5.1 を破るが、名誉毀損の請求そのものは残る（ドシエ）
- §5.4(b)（T186） | 別の読み: 4.3 は Section 5 が禁じるものを課すことを許さないので、5.4(b) で外した義務も 4.3 の下では課せない | 一意 | 根拠: 5.4 の柱書が *"Sections 2.5(d) and 5.1 do not reach"* と言い、5.4(b) の義務は 5.1 が禁じるものの外にあるので、4.3 の下でも課せる
- §6.4 第 2 文（T173） | 別の読み: *"in the Dedicator's capacity as a Dedicator"* により、Dedicator が別の立場（親として）で同意を与えたことを、ACD の通知が示すと読む | 一意 | 根拠: 句は Dedicator としての立場で与えないことだけを言い、別の立場の同意を与えたとは言わない。第 1 文 *"grants no permission under the law of data protection"* と 4.2（通知は条件でない）が、通知を同意の根拠にする読みを閉じる（ドシエ）

### 19.3 §2.1 第 3 文（束 3 第 1 部・議題 85・2026-12-04・本文 28）

- §2.1 第 3 文（T174） | 別の読み: *"whether it arose before or after this Dedication was applied"* が、法が事前の放棄を許さない報酬の権利（UrhG 63a 条・CDPA s.93B ほか）まで放棄すると主張する | 一意 | 根拠: 第 2 文 *"waives any Covered Right that the law permits to be waived"* と 2.7 の「法の許す限り」が放棄の範囲を法の許す所に限り、第 3 文はその放棄と放棄の中身（補償の権利）の時点を言うだけ。法が許さない報酬は放棄されない（束 L の台帳の「残る（語で閉じない）」の行）。独著作権法 32a 条（いわゆる Linux-Klausel・2026-12-20 補記・Gemini）: 同 32a 条 3 項 3 文は著作者が誰にでも無償で単純な利用権を付与することを明文で許容しており（有利・写し `rounds/2026-12-13-de-urhg-32a-2-3-bgb-111-snapshot.txt`・LH-18）、ACD の無償献呈自体は同条に反しない。逆側（法の層）: 同 32a 条 2 項・3 項 1 文はライセンス連鎖の下流における著しい不均衡に対する追加報酬請求権の事前放棄を禁じており、3 項 3 文が無償許諾の下流の商業利用に対する 2 項請求まで消滅させるかは条文上明示されない（同写しは WebFetch の逐語片であり全文のバイトコピーではない）
- §2.1 第 3 文（T174） | 別の読み: 適用の前の使用について既に判決や合意で確定した請求まで消える | 法の側 | 根拠: 語は「生じた」権利を含むと言い、確定した債権（判決・和解）を一方的な放棄で手放せるかは法域が決める。献呈者が手放したくなければ、適用の前に処理するか、適用しない（一覧の 1.6-6 の逆側・jurisdictions）

### 19.4 §1.7・§2.6・§5.6・§6.1・§6.5（束 2 第 2 部・議題 86・2026-12-05・本文 28）

- §1.7 第 2 文（T187） | 別の読み: control の定義が 2.5 の約束を借り、2.5(d) がその control を使うので循環する | 一意 | 根拠: 1.7 の *"without breaching an obligation to, or incurring a payment to, another person"* —— 借りるのは「約束をする権利が在るか」で、それは他人への義務と対価という外の事実で決まる —— 値は 1 つに決まる（機械層）
- §1.7 第 2 文（T187） | 別の読み: 株式の支配だけで子会社の請求を左右できる親会社の Dedicator は、子会社の請求を control する | 一意 | 根拠: 1.7 の *"to make as to it the covenant in Section 2.5"* —— 定義は「義務に反さず対価も払わずに約束をする権利」で、株式の支配はその権利を与えない（子会社の取締役の義務）。外れるのは Apache-2.0 の licensable と同じ穴（一覧 1.6-7 の逆側）
- §2.6（T191・T171・T197） | 別の読み: 列挙（*including modification, translation, …*）の外の行為は同意の外 | 一意 | 根拠: 2.6 の *"every act or omission"* と *"including modification, translation"*（T251 の前の語 —— 今の列は 19.20 の T251 の行） —— *including* は例示で、同意は侵害しうる行為と不作為の全部。列挙は予見できる同意だけを認める法の読みで、予見されていた行為を示す
- §2.6（T191・T171・T197） | 別の読み: 同意は、名誉を害する利用（日 著作権法 113 条 11 項）にも及ぶ | 法の側 | 根拠: 同意の届く範囲は法の許す限り（2.7）。名誉・声望を害する利用への事前の包括の同意が有効かは法域が決める（jurisdictions・束 L の台帳の「残る（語で閉じない）」の行）。「意に沿う」の宣言は、この読みを強めるので採らなかった（議題 86）
- §5.6（T205） | 別の読み: *"the terms or measures it names"* の *measures* が、5.5(b) の名指す手段でなく、第三者（配信の場）の技術的手段も含む | 一意 | 根拠: 5.6 の *"the terms or measures it names"* —— *it names* は 5.5 が名指すものに限り、5.5(b) は *"the terms or measures that the Dedicator applies"* なので献呈者が当てた手段だけ。第三者の手段は 5.2 の約束の外（ドシエの反例）
- §6.1 第 1 文（T176） | 別の読み: *does not displace … an exception or limitation that a statute places on that right* が、判例の黙示の許諾や禁反言も外さないと言う | 一意 | 根拠: 6.1 の *"an exception or limitation that a statute places on a right, or the exhaustion of a right"* —— 関係節は最初の項（例外・制限）の中に閉じ、消尽は判例で決まる国でも名指しの内（並びの順を機械層の scan_draft_integrity の指摘で入れ替えた）。名指すのは消尽と法令（statute）の例外・制限だけで、判例が献呈から導く許諾・禁反言は第 1 文の前半が閉じる（EPL-2.0 と同じ線）
- §6.5（T202） | 別の読み: 9.1 で広く読んだ他の条の許しは「語が与えるもの」で、6.2・6.4 はそれを取り去れない | 一意 | 根拠: 6.5 の *"gives by its words"* と 6.1 の *"beyond what its words give"* —— 9.1 は語の許す最も広い読みを選ぶ規則で、語の外を与えない（6.1 と同じ尺度）。6.2・6.4 は語が与えないもの（商標・データ保護の許し）を言う

### 19.5 束 L 第 1 部（議題 87・2026-12-05・本文 28）

- §2.4（T195） | 別の読み: 許諾を渡した中間の配布者が、許諾者になる | 一意 | 根拠: 2.4 の *"holds these licences directly from the Dedicator, whoever supplied the Work"*（T376 の前の語） —— 誰が供給したかを問わず献呈者から直接持つ（機械層が割った *from whomever* の形を避けた）
- §2.1・§2.4 | 別の読み: §2.1・§2.4 の「取消不能（irrevocable）」および §4.1 の「終了しない」という文言だけで、米国著作権法 17 U.S.C. 203 条の法定終了権を完全に排除できる | 法の側 | 根拠: 米 17 U.S.C. 203 条 (a)(3)・(a)(4)(A)–(B)（写し `rounds/2026-12-11-us-17-usc-203-a3-a4-notice-recordation-snapshot.txt`・台帳 LH-7・行き先: jurisdictions の米国の段）は、権利付与の実行から 35 年後（出版権を含む場合は出版から 35 年または実行から 40 年のいずれか早い方）に始まる 5 年間において、終了効力発生日の 2〜10 年前までに譲受人・承継人へ書面通知を送達し、効力発生日前に著作権局へ登録することを条件として法定終了権の行使を認める。有利な側: §2.1 の公有放棄が有効に成立すれば 203 条の「grant」ではなく放棄として扱われうるほか、203 条 (a)(4) の厳格な通知送達・著作権局登録要件（および職務著作の適用除外）により、不特定多数の受け手に対する一括終了には実務上の高い障壁がある。逆側: §2.2 のフォールバック許諾が 203 条の非排他的ライセンス付与に当たると解される場合、§2.4・§4.1 の取消不能文言があっても 203 条の強行的な法定終了権は契約で放棄できない（同写しは WebFetch の逐語片であり全文のバイトコピーではない・2026-12-20 追記・Gemini）
- §2.4（T195） | 別の読み: *"any of those things"* が許諾を指す | 一意 | 根拠: 2.4 の *"whether or not that person has yet received any of those things or acted"*（T376 の前の語） —— *those things* は同じ文の *"the Work, anything derived from it, or a Result"*（T376 の前の語） を受ける（許諾は *these licences*・採掘）
- §2.4（T195） | 別の読み: 適用の後に生まれた人や会社にも、適用の時に許諾が生じた | 法の側 | 根拠: 居なかった者に許諾が生じたと言えるかは法域が決め（特許法 99 条の「発生後に取得した者」の物差し）、その者を守るのは 7.5 の約束（7.4 の受益者として・議題 88 で 7.2 の末から分けた・ドシエ・jurisdictions）
- §7.4（T195） | 別の読み: 新しい 2.4 の *Everyone* が受益者になり、何も受け取っていない者も約束を援用できる | 一意 | 根拠: 7.4 の *"anyone who receives the Work, anything derived from it, or a Result"*（T376 の前の語） —— 受益者は列で名指し、2.4 を指さない（機械層）。議題 89 で列に *"anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes"* を足した（T215 の項 B）—— これも列で、2.4 を指さない
- §8.2(c)（T195） | 別の読み: 7.5 の約束の違反の責任は、主張・行使でないので制限の内 | 一意 | 根拠: 8.2(c) の *"or for a transfer, exclusive licence, or security interest, in each case granted in breach of Section 7.5"*（T368 の前の語）（*in each case* で 3 つ全部に掛ける —— 機械層）（機械層の L3）
- §7.3・§7.5・§7.6 | 別の読み: 英国倒産法 1986 年 178 条により清算人が不採算契約を放棄すると、既に付与された許諾まで消滅する／あるいは逆に §7.5・§7.6 の将来義務まで倒産後も残存する | 法の側 | 根拠: 英国倒産法 1986 年（Insolvency Act 1986）178 条 1〜4 項（写し `rounds/2026-12-08-uk-insolvency-act-1986-s178-disclaimer-snapshot.txt`・台帳 LH-56・行き先: jurisdictions の英国の段）は、イングランドおよびウェールズの清算手続において清算人が不採算契約（*unprofitable contract*）や金銭支払・負担行為の責任を生じ得る負担財産（*onerous property*）を通知で放棄できると定めつつ（2・3 項）、放棄は会社を責任から免れさせるに必要な範囲を除き第三者の権利・責任に影響しないとする（4 項 (b)）。有利な側: 178 条 4 項 (b) により清算人の放棄は第三者が既に取得した許諾・権利を消滅させないため、§7.3 の倒産時存続および §2.1・§2.2 の付与と整合する。逆側: §7.5（承継人拘束の積極義務）や §7.6（証拠提供・協力義務）のように献呈者の将来行為を要する約束は 178 条 3 項 (a) の不採算契約または負担行為として清算人に放棄され得、約束の側は法人清算によって終了し得る（同写しは legislation.gov.uk の WebFetch 8 片であり全文のバイトコピーではない・2026-12-21 追記・Gemini）
- §1.11（T196） | 別の読み: 場の通知がこの献呈を名指すだけで、提出が献呈されると言わない場への提出も Contribution | 一意 | 根拠: 1.11 の *"that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence"*（議題 94 の T230 で明示に・議題 97 の T254 で *a notice* と *that states* の間に通知の時が入った）
- §10.2（T198） | 別の読み: 他人が置いた「All rights reserved」の表示も、何も他の条件に置かない | 一意 | 根拠: 10.2 の *"that the Dedicator placed"* —— 献呈者が置いた表示だけ（他人の表示は 6.1 の他人の権利の側・ドシエ）
- §1.3（T199） | 別の読み: 従業員の OSS 寄与を許す一般の方針が、特許を含む献呈の授権になる | 法の側 | 根拠: 1.3 の *"with that person's authority"* は授権の在る時だけで、授権の中身（特許に及ぶか）は事実と法の問い。表見代理は本文が決めない（ドシエ・jurisdictions）。未成年者の行為能力（独民法 BGB 107・108・111 条・2026-12-20 補記・Gemini）: 未成年者が単に法律上の利益を得るにとどまらない意思表示（権利を放棄・許諾する献呈や §10.4 寄与）には法定代理人の事前同意を要し（BGB 107 条）、無同意の契約は追認まで効力が浮動する（108 条・写し `rounds/2026-12-13-de-bgb-107-108-minor-consent-snapshot.txt`）。さらに献呈が単独行為と性質決定される場合は、事前同意を欠く単独行為は無効となる（BGB 111 条・写し `rounds/2026-12-13-de-urhg-32a-2-3-bgb-111-snapshot.txt`）。有利な側: 受け手として ACD 作品を無償利用する側は単に法律上の利益を得るにとどまるため 107 条の同意を要しない読みが立つ。逆側（法の層）: 未成年の献呈者・寄与者の行為が契約（108 条・追認可）か単独行為（111 条・無効）か、および行為能力の欠缺の効果は各法域の民法が決める（両写しは WebFetch の逐語片であり全文のバイトコピーではない）
- §10.2（T201） | 別の読み: 署名として採る文が、方式の法の求める書面を満たす | 法の側 | 根拠: 10.2 の *"to the extent the law permits"*（T170 の前の語） —— 満たすかは各法の方式が決める（E-SIGN 7006 条 (5) の *adopted* に揃えた語・民法 550 条は電磁的記録の同視を持たない・jurisdictions）
- §7.2(b)（T203） | 別の読み: 譲渡の後は 2.5(d) の届く請求でなくなるので、後の持ち主は縛られない | 一意 | 根拠: 7.2(b) の *"a right on which rested, when it was transferred or licensed, a claim that Section 2.5(d) reaches"*（T363 の前の語） —— 譲渡・許諾の時に届いていたかで決める（機械層）
- §10.1 の例（T201） | 別の読み: 例の *[Name or pseudonym]* と *[date]* を埋めない通知は、10.1 の通知でない | 一意 | 根拠: 10.1 の *"for example"* —— 例は型で、要件は *"names this Dedication by name and version, or that bears the identifier"* だけ。名と日付は署名と書面の読みを支える任意の語
- §10.4（T196） | 別の読み: 別段の表示は、寄与の中か一緒に公開した記録の中でなければ効かないので、私信の表示は効かない | 一意 | 根拠: 10.4 の *"states, when it is submitted, in the Contribution or in a record published with it"*（議題 94 の T229 で時の句を前へ） —— 私信だけの表示は、受け手が寄与が外れたかを知れないので、この語で外した（法の隙の読み 1 回目 席 1 H3）

### 19.6 議題 87 の採用が残した食い違いの直し（議題 88・T219・2026-12-05・本文 28）

- §7.5（T219） | 別の読み: 7.4 の受益者が頼れる約束に 7.2 の (a)〜(d) が入り、献呈者が承継人の遵守を保証する | 一意 | 根拠: 7.4 の *"the covenants in Sections 2.5, 3.1, 5.1, 5.2, 5.3, 7.5, and 7.6"*（T308 の前の語）（議題 90 で 3.1 を足した） —— 約束の文は 7.5 に分け、7.2 は「縛る」だけの条（機械層の測りで割れを見つけて分けた）
- §7.5（T219） | 別の読み: 献呈に服させてのみ譲渡する約束が、作品と無関係な特許にも及ぶ | 一意 | 根拠: 7.5 の *"a Patent Claim that Section 2.5(b) reaches"*（T339 の前の語）（束ごとの比べ読みの両席が独立に HIGH・議題 88 の語は 2.3 が届く請求項で、議題 89 の T215 ⑦ で 2.5(b) が届く請求項へ —— 因果の限りは 2.5(b) が持つので、無関係な特許に及ばないことは変わらない）
- §10.1 の例（T219） | 別の読み: 例の通知の提出の文は、寄与を受け付けない場にも Contribution の規則を課す | 一意 | 根拠: 10.1 の *"for example"* —— 例は型で、寄与が来なければ 1.11 と 10.4 は働かない
- §1.6・§2.1・§6.1 | 別の読み: 日本法で「著作権の全部譲渡」を受けた献呈者なら常に翻訳・翻案権（27・28 条）も献呈できる／あるいは共有者の 1 人が献呈すれば他共有者の差止請求も止まる | 法の側 | 根拠: 日本著作権法 61 条 2 項および 117 条 1・2 項（写し `rounds/2026-12-11-jp-chosakukenho-61-117-e-gov-api-v2-snapshot.txt`・e-Gov 法令 API v2 取得・行き先: jurisdictions の日本の段）は、著作権譲渡契約で 27・28 条の権利を特掲しない限り譲渡人に留保されたものと推定し（61 条 2 項）、共同著作物・共有著作権（著作隣接権を含む）の各共有者が他共有者の同意なく単独で 112 条差止請求および自己持分の損害賠償・不当利得返還請求を行使できると定める（117 条 1・2 項・65 条は 11-29 の写しに在る）。有利な側: §1.6 は献呈者が現に保有・支配する権利に限り、§2.1 は共有持分の例外を明記し、§6.1 も第三者の権利を害さないとするため、条文自体は 61 条 2 項・117 条と矛盾しない。逆側: 特掲を欠く譲受人による献呈では 27・28 条の権利が §1.6 の外に残るため受け手の翻案・二次的著作物利用が侵害になり得、また共有者の 1 人のみが献呈した場合も非献呈共有者は 117 条により単独で差止め・持分損害賠償を求め得る（同写しは WebFetch 経由の 4 片であり全文のバイトコピーではない・2026-12-21 追記・Gemini）
- §10.4（T219） | 別の読み: *"submitted for inclusion but is not a Contribution"* が、献呈者自身の物や献呈者が他所から取り込んだ物まで特定の約束に入れる | 一意 | 根拠: 10.4 の *"that was submitted for inclusion"* —— 他人が取り込みのために提出した物だけで、献呈者自身の物も、提出でなく取り込んだ物も入らない

### 19.7 特許の枝・存続期間・適用の時・10.2 の外形（議題 89・T215・T216・T220・T221・2026-12-05・本文 28）

- §2.3（T215） | 別の読み: 許諾の届く請求項を献呈者が支配するかを、受け手が行為をする時に測る | 一意 | 根拠: 2.3 の *"controls when this Dedication is applied or when the Dedicator later acquires it or at any later time controls it"*（T358 の前の語）（議題 97 の T260 で取り戻しを）—— 時を名指す。出願公開後の仮保護の権利（米 35 U.S.C. 154 条 (d)・2026-12-20 補記・Gemini）: 同条 (d)(1)–(2) は、特許出願の公開（122 条 (b)）から特許発行までの間に、公開出願の実際の通知を受けて実質的に同一の請求項を実施した者に対する合理的なロイヤルティ請求権を認める（写し `rounds/2026-12-13-us-35-usc-154-d-provisional-rights-snapshot.txt`）。有利な側: §2.3 は献呈後に取得・支配する特許請求項も含み、§2.5(b) の不主張約束と相まって発行後の権利行使を広く遮断する。逆側（法の層）: 出願公開後・特許発行前に献呈が適用された場合、発行前の実施行為に対する 154 条 (d) の仮保護請求権まで §2.3 の「特許の請求項（Patent Claim）」に含まれるかは、発行前の出願請求項を同語が包摂するかの解釈で割れうる（日本特許法 65 条の補償金請求権は写し未取得・同写しは WebFetch の 6 片であり全文のバイトコピーではない）
- §2.5(b)（T215） | 別の読み: 2.3 の (a)(b) を借りると柱書の支配の限りまで運び、許諾できない請求項が約束からも外れる | 一意 | 根拠: 2.5(b) の *"whether or not the Dedicator controls it"*
- §2.5(b)（T215 の項 B） | 別の読み: 下流の取得者への約束が、その者の他の製品にまで及ぶ | 一意 | 根拠: 2.5(b) の *"in respect of that thing"*
- §1.7（T215） | 別の読み: 手放した後も Patent Claim であることが、新しい行為への許諾や、7.2(b) を越えて譲受人への拘束を生む | 一意 | 根拠: 2.3 の許諾は *"controls when this Dedication is applied"* の時に生じ、譲受人を縛るのは 7.2(b) の *"a Patent Claim that Section 2.5(b) reaches"*（T339 の前の語） だけ
- §5.4(a)（T215） | 別の読み: 5.4(a) の *"outside what Section 2.3 reaches"*（T345 の前の語） が、2.3 の外で 2.5(b) の内の請求項（所有するが許諾できない）を約束から外す | 一意 | 根拠: 5.4 の柱書 *"Sections 2.5(d) and 5.1 do not reach"* —— 2.5(b) を名指さない
- §2.4（T216） | 別の読み: *"revival of that right or claim"* の先行詞が *"the full term"* | 一意 | 根拠: *"each Covered Right and Patent Claim they reach, including any extension, restoration or revival of that right or claim"*（議題 123 で詰めた語・効果は同じ） —— *that right or claim* は権利と請求項だけを受ける
- §10.2（T220） | 別の読み: 手元の file に通知を置いただけで適用になり、全ての者に許諾が生じる | 一意 | 根拠: 10.2 の *"only when that person, or another with that person's authority, makes the material available"* —— 必要条件
- §10.2（T220・T221） | 別の読み: 他人の通知つきの物を渡すだけで、第 1 文の字面を満たして適用になる | 一意 | 根拠: 第 1 文は *"only when"* の必要条件で、渡す場面は *"unless done in a way that a reasonable recipient would understand as applying it"* が決める
- §10.2（T221） | 別の読み: fork の root の通知を残して足した物まで献呈する | 一意 | 根拠: *"Leaving in place a notice that came with material received, even where one adds material of one's own beside it, is not, by itself, making anything available with such a notice."*（議題 95 の T228・議題 104 の T288 で第 1 文の要件に結んだ）
- §10.2（T220） | 別の読み: 公開のサイトに置いた時点でまだ誰も取得していなければ適用が無く、2.4 の許諾は最初の取得の時に生じる | 一意 | 根拠: 10.2 の *"to the public or to someone who receives it"* —— 公衆への提供で決まり、取得を待たない
- §4.2 | 別の読み: 日本民法の下で、承諾期間の定めのない申込みは常に無期限に撤回不能となり、または承諾通知不要の定めだけで無認識の利用行為でも常に契約が成立する | 法の側 | 根拠: 日本民法 525 条 1〜3 項および 527 条（写し `rounds/2026-12-11-jp-minpo-525-527-e-gov-api-v2-snapshot.txt`・e-Gov 法令 API v2 取得・行き先: jurisdictions の日本の段）は、承諾期間の定めのない申込みについて相当期間経過前の撤回禁止（525 条 1 項・撤回権留保を除く）と対話者間の失効（同 3 項・ただし継続表示を除く）を定め、申込者の意思表示等により承諾通知を要しない場合には「承諾の意思表示と認めるべき事実があった時」に契約が成立すると定める（527 条）。有利な側: §4.2 の *not revocable* は撤回権を留保しない表示であり、承諾通知不要を明示することで 527 条による利用行為時の契約成立の受け皿を提供する。逆側: 民法 525 条 1 項が法定する撤回不可は「相当な期間」に限られ、商人間で商法 508 条 1 項（隔地者間の相当期間経過による失効）が 527 条の通知不要申込みにも及ぶか、および献呈の存在を知らない利用行為が 527 条の「承諾の意思表示と認めるべき事実」に当たるかは条文からは一意に決まらず日本法の解釈に委ねられる（同写しは WebFetch 経由の 4 片であり全文のバイトコピーではない・2026-12-21 追記・Gemini）
- §10.2（T220） | 別の読み: 提出の肢の主語が、直前の受け取る人（*someone who*）に掛かる | 一意 | 根拠: 受け身の *"or when it is submitted as a Contribution"* —— 主語を持たない
- §10.2（T220） | 別の読み: 範囲の文の *applies* が「通知を置けば適用する」と読め、頭の文と 2 つの時が立つ | 一意 | 根拠: *"At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies"*（T321 の前の語）
- §10.2（T220） | 別の読み: 識別の無い通知（最も多い形）だけが、時の句を受け継がず「置いた時に適用」と読める | 一意 | 根拠: 1 つの文の *"and, if it identifies none, to the material it accompanies"* —— 頭の *"At the time Section 10.2 states"* が両方の目的語を支配する
- §10.2（T220） | 別の読み: 招待制の場への提出は「他の人への提供」でないので、10.4 の適用と食い違う | 一意 | 根拠: 10.2 の *"or when it is submitted as a Contribution, as Section 10.4 states"*

### 19.8 束 L 第 2 部（議題 90・T206〜T213・T223〜T226・2026-12-05・本文 28）

- §1.4・§7.4（T212） | 別の読み: You が全員になり、7.4 の受益者も全世界に広がる | 一意 | 根拠: 7.4 は *"Anyone who receives the Work, anything derived from it, or a Result, or who obtains"*（T376 の前の語） —— You を使わず列で名指す
- §9.1（T212・T226） | 別の読み: 献呈者が 9.1 で自分の約束を狭く読ませる / 8 の免責が受け手に有利に狭く読まれる | 一意 | 根拠: *"Section 9.1 does not apply to Section 8, or operate in favour of a person in that person's capacity as a Dedicator"* —— 条文上の解釈規則としては一意に §8 を除外する（献呈者に有利）。逆側（法の層・2026-12-20 補記・Gemini）: 英国消費者権利法 2015（Consumer Rights Act 2015）69 条 1 項（消費者契約・消費者向け通知で複数の意味が立ちうるとき消費者に最も有利な意味が優先する・写し `rounds/2026-12-13-uk-consumer-rights-act-2015-s69-1-contra-proferentem-snapshot.txt`）や独 BGB 305c 条 2 項（写し `rounds/2026-11-19-bgb-305c-directive-93-13-art5-berne-5-2-snapshot.txt`）の強行的な作成者不利原則の下では、§8.2(c) に複数の解釈が立つ場合に §9.1 の除外にかかわらず受け手（消費者）に有利な広い責任解釈が選ばれうる。もっとも無償の献呈が同法 2 条・61 条の消費者契約に該当するかは確立していない（同写しは WebFetch の 2 片であり全文のバイトコピーではない）
- §8.2(c)（T207） | 別の読み: 法が強いる協力（証言・文書の提出）で上限の無い責任を負う | 一意 | 根拠: *"other than as the law requires"*
- §3.1（T209） | 別の読み: 約束の限り（Work を名指す）が撤回と信頼の否認にも掛かる | 一意 | 根拠: 限りは *"and will make none that identifies the Work"*（T371 の前の語） の約束の句の中だけで、第 3 文は *"any Reservation in respect of the Work"* のまま
- §8.2(a)（T210） | 別の読み: *resulting from negligence* が *personal injury* だけに掛かり、*death* は原因を問わない | 一意 | 根拠: *"in either case resulting from negligence"*（T262 の前の語）
- §5.2（T223） | 別の読み: 他人が付けた権利管理情報の除去まで許す | 一意 | 根拠: *"in each case applied or attached, at any time, by or on behalf of the Dedicator"*
- §10.4（T224） | 別の読み: 守秘の下の寄与が提出の時に献呈される | 一意 | 根拠: *"A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available"*
- §2.4（T225） | 別の読み: 行使しない許諾が法の既定で失効する | 一意 | 根拠: *"None of these licences lapses because it is not exercised."*
- §2.1・§2.2・§7.3 | 別の読み: フランス商法 L632-1 条の下で、支払停止日（*cessation des paiements*）以後になされた ACD 献呈であっても §7.3 により倒産否認を免れる | 法の側 | 根拠: フランス商法（Code de commerce）L632-1 条 I 1°・2°（写し `rounds/2026-12-08-fr-code-de-commerce-l632-1-periode-suspecte-snapshot.txt`・台帳 LH-56・行き先: jurisdictions のフランスの段）は、支払停止日以後（危殆期・*période suspecte*）に行われた動産・不動産の所有権を移転するすべての無償行為（1°）および債務者の義務が相手方を著しく上回る双務契約（2°）を当然に無効（*sont nuls*）と定める。有利な側: §2.2・§2.3 の非排他的許諾は所有権移転（*translatifs de propriété*）に当たらないため 1° の対象外と読む余地があり、支払停止日より前に完了した献呈は危殆期無効の射程外である。逆側: 支払停止日以後に行われた §2.1 の公有放棄が「無償の処分行為」として L632-1 条 I 1°（日本破産法 160 条 3 項・独 InsO 134 条と同型）により当然無効とされるリスクは契約文言である §7.3 では排除できない（同写しは Légifrance の WebFetch 3 片であり全文のバイトコピーではない・2026-12-21 追記・Gemini）
- §10.2（T213） | 別の読み: 適用の後に置いた狭い通知が、献呈済みの素材を外す | 一意 | 根拠: *"placed no later than the time Section 10.2 states, or, for a Contribution, its submission"*
- §4.1（T226） | 別の読み: 8 の責任の制限が、4.1 の禁じる受け手への制限に当たる | 一意 | 根拠: 4.1 の *"or as Section 8 states"*
- §8.1（T206） | 別の読み: 5.3・7.1 の信頼を足した文が、どの条も効くという保証になる | 一意 | 根拠: *"and neither of those Sections warrants that any Section is effective"*
- §7.3・§8.1・§8.2 | 別の読み: ドイツ法の下で §7.3 の倒産存続条項だけで倒産管財人の選択権（InsO 103 条）を事前排除できる／あるいは §8.1 の無保証条項により贈与者の悪意の権利瑕疵担保責任（BGB 523 条）まで免除される | 法の側 | 根拠: 独倒産法（InsO）119 条および独民法（BGB）523 条 1・2 項（写し `rounds/2026-12-11-de-inso-119-bgb-523-snapshot.txt`・行き先: jurisdictions のドイツの段）は、InsO 103〜118 条の適用を事前に排除・制限する合意を無効とし（InsO 119 条）、贈与者が権利の瑕疵を悪意で隠蔽した場合（BGB 523 条 1 項）および未取得物の贈与約束で取得時に悪意・重過失があった場合（同 2 項）の損害賠償責任を定める。有利な側: §8.2(a) が詐欺・詐欺的不実表示を責任制限から明示除外している点は BGB 523 条 1 項（悪意隠蔽）の方向と整合し、また無償の献呈が InsO 103 条の双方未履行双務契約に当たるかは別途の先決問題となる。逆側: §7.3 が InsO 103〜118 条の事前排除合意と解されれば InsO 119 条により無効となり（無償給付否認の InsO 134 条も別個に残る）、BGB 523 条 2 項の重過失類型を含めドイツ贈与法・倒産法の強行規定は本文の無保証・存続文言で覆せない（同写しは WebFetch の 3 片であり全文のバイトコピーではない・2026-12-20 追記・Gemini）
- §9.2（T211） | 別の読み: 改訂を許さない法でも改訂を指示する | 一意 | 根拠: *"is, where lawful, reformed there"*（議題 123 で詰めた語・効果は同じ） —— 許さない所では第 2 文の切り離し

### 19.9 法の隙の読み 2 回目（議題 94・95・2026-12-06・本文 28）

- §10.2（T227） | 別の読み: *ACD-1.6 OR MIT* の file が Work から外れる | 一意 | 根拠: *"puts under other terms instead of this Dedication"*
- §10.2（T228） | 別の読み: fork の根の通知を残して足した物が献呈される | 一意 | 根拠: *"does not by itself apply this Dedication to anything"* —— **2026-12-09: この根拠の語は議題 104 の T288 で改まった（今の根拠は 19.13 の T288 の行）**
- §10.4（T229） | 別の読み: 「特許の許諾を除く」と書いた寄与者が、明示に反して特許まで献呈する | 一意 | 根拠: *"a statement withholding any part of what this Dedication gives withholds all of it for the person on whose behalf it is made"*（議題 97 の T253 で人ごとに）
- §2.5(b)（T232） | 別の読み: 献呈の前の契約が求める限り、献呈者が自分で訴えることも約束の外 | 一意 | 根拠: 限りは *"from assisting the owner of a claim of a patent … to assert or exercise it"* —— 助力だけ
- §6.1（T235） | 別の読み: Work の写しの無償の配布から法が黙示の許諾を生じさせる | 一意 | 根拠: *"from the Dedicator's own supply of anything other than the Work"* —— **2026-12-09: 議題 104 の T287 で語と効果が改まった（今の読みは 19.13 の T287 の行 —— 法が Work の供給から生む黙示の許諾は外さない）**
- §2.6（T237） | 別の読み: Work に含まれた旧版を外で使う行為にも放棄が及ぶ | 一意 | 根拠: *"except as to any part of it as contained in the Work"*
- §1.12（T241） | 別の読み: *use* が 2.2 の列の狭い意味で、2.5 の受け皿の約束が配布・改変に届かない | 一意 | 根拠: *""Use" of the Work or of a Result includes every act that Section 2.2 or 2.3 names"*（T263 の前の語 —— 今の根拠は 19.20 の T263 の行）
- §7.6（T248） | 別の読み: 仮名の献呈者に身元を公にさせる | 一意 | 根拠: *"The Dedicator need not thereby make public an identity that the Dedicator has not already made public"*（議題 123 で詰めた語・効果は同じ）
- §2.5(d)・§6.4 | 別の読み: EU GDPR の下で §2.5(d) の不主張約束がデータ主体の監督機関への苦情申立権（77 条）や司法救済権（79 条）まで放棄・遮断する | 法の側 | 根拠: EU 一般データ保護規則（Regulation (EU) 2016/679）77 条・79 条（写し `rounds/2026-12-11-eu-gdpr-77-79-complaint-and-judicial-remedy-as-adopted-snapshot.txt`・行き先: jurisdictions の EU の段）は、他の行政・司法救済を妨げることなく監督機関へ苦情を申し立てる権利（77 条）と、77 条を含む行政・非司法救済を妨げることなく管理者・処理者に対し実効的な司法救済を求める権利（79 条）を別個に定める。有利な側: §6.4 は *any right of data protection* を許諾対象から明示除外しており、§2.5(d) もデータ保護法上の許諾を与えず EU 公法上の監督権限を覆すものではない。逆側: 77 条の行政苦情申立ては 79 条の司法救済とは別個の手続であるため、§2.5(d) の不主張約束が私法上の請求・訴訟を指すと読まれれば監督機関への苦情申立てには及ばず、また 77・79 条はいずれもデータ主体が苦情権を事前放棄できるかを規定していない（承認済み 56 本に personal data / supervisory complaint 語の前例は 0・同写しは WebFetch の逐語片と要約注であり全文のバイトコピーではない・2026-12-20 追記・Gemini）

### 19.10 法の隙の読み 2 回目の残りと他の AI の提案（議題 97・2026-12-07・本文 28）

- §4.2（T258） | 別の読み: 献呈を知らずに使った者が承諾者になり、承諾者としての義務を負う | 一意 | 根拠: *"An act this Dedication permits may accept the offer"*（議題 123 で詰めた語・効果は同じ） —— 承諾とみなさず、法に預ける
- §4.2（T258） | 別の読み: 2.5 の約束まで承諾を要する申込みになる | 一意 | 根拠: *"for a licence in Section 2.2 or 2.3 to arise"*（T315 の前の語） —— 許諾だけ
- §10.4（T253） | 別の読み: 共同の寄与で A の留保が B の献呈を外す | 一意 | 根拠: *"does not affect another person's application of this Dedication"*
- §1.11（T254） | 別の読み: 提出の後に場が置いた通知で、先の提出が献呈になる | 一意 | 根拠: *"available to the person submitting the material before it is submitted"*（T267 の前の語）
- §1.7（T260） | 別の読み: *now* を読む時と取り、適用の時に支配した請求項が外れる | 一意 | 根拠: *"when the Dedicator applies this Dedication or at any later time"*

### 19.11 法の隙の読み 3 回目の A 節（議題 100・2026-12-08・本文 28）

- §2.5(b)（T261） | 別の読み: 行使できる請求項の約束が、Work と無関係な献呈者の全特許に及ぶ | 一意 | 根拠: 第 2 の肢にも *"as paragraph (a) or (b) of Section 2.3 states"*
- §8.2(a)（T262） | 別の読み: 詐欺・故意の例外が過失から生じた場合に限られる | 一意 | 根拠: *"liability for death or personal injury resulting from negligence, or for fraud, wilful misconduct, or gross negligence"* —— 限りの句は *death or personal injury* の直後で、詐欺の肢は後ろ —— 直前の語だけに掛ける読み（過失によらない死亡）は文の上で立つが、承認済み 6 本と UCTA 2 条 1 項の同じ並びは両方に掛けて読まれる。米国判例法上の解釈準則（2026-12-20 補記・Gemini）: *Facebook, Inc. v. Duguid*（2021・列全体修飾準則）は末尾の修飾語が列全体に掛かる推定を示し、*Lockhart v. United States*, 577 U.S. 347 (2016)（直前先行詞準則）も文脈次第で覆りうる推定にとどまる（写し `rounds/2026-12-13-us-scotus-lockhart-2016-duguid-2021-modifier-canons-snapshot.txt`）。逆側: 両準則はいずれも絶対則ではなく、制定法解釈判例の契約条項への当てはめは裁判所の文脈判断に委ねられる（同写しは WebFetch の短い逐語片であり判決全文のバイトコピーではない）
- §4.2（T265） | 別の読み: 献呈者の死亡・解散・譲渡の後に初めて行為する者には承諾する申込みが無い | 一意 | 根拠: *"It survives the Dedicator's death or dissolution or any transfer"*（議題 123 で詰めた語・効果は同じ）
- §7.6・§10.4（T266） | 別の読み: 8.2 の下で約束の救済が無い | 一意 | 根拠: *"which does not limit an order to perform it"*（T378 の前の語）

### 19.12 法の隙の読み 3 回目の B 節（議題 101・102・2026-12-08・本文 28）

- §2.5(a)（T271） | 別の読み: 集管に任せたままの献呈者が 2.5 の「授権・助力しない」を破り続ける | 一意 | 根拠: *"Paragraph (a) does not require the Dedicator to withdraw a right from, or to act against, a collective management organisation"*
- §5.4(a)（T272） | 別の読み: fork が通知を保つことに献呈者の商標の請求が約束の外で立つ | 一意 | 根拠: *"other than a claim that rests only on retaining a notice that came with the Work"*
- §2.2（T273） | 別の読み: 目的の文が、名指していない利用の種類を許諾の外に置く（目的で範囲を量る法で狭く読む） | 一意 | 根拠: *"to permit every use, known or unknown, as fully as if no Covered Right subsisted"*（議題 123 で詰めた語・効果は同じ）
- §1.12（T282） | 別の読み: 「献呈を当てた時」が後の版の適用の時 | 一意 | 根拠: *"the first time the Dedicator applied it to any part of the Work"* —— **2026-12-09: 議題 104 の T290 で素材ごとの時点へ改まった（今の根拠は 19.13 の T290 の行）**

### 19.13 法の隙の読み 4 回目（議題 104・2026-12-09・本文 28）

- §10.2（T289） | 別の読み: 寄与者の「ACD-1.6, non-commercial only」が、10.2 では全部の献呈、10.4 では何も献呈しない | 一意 | 根拠: *"Except as to a statement that Section 10.4 describes, a notice that adds terms … puts nothing under other terms"* —— 寄与者の文は 10.4 が決める
- §10.2（T288） | 別の読み: fork が自分の file を根の通知とともに提供すれば、第 1 文でその file が献呈される | 一意 | 根拠: *"is not, by itself, making anything available with such a notice"*
- §1.12（T290） | 別の読み: 後のリリースの素材の時点が最初の献呈まで遡る | 一意 | 根拠: *"as to any material, the time the Dedicator applied it to that material"*
- §6.1・§6.4 | 別の読み: アイルランドで写真・映画の被写体に第三者が写っていなければ、撮影者（献呈者）の献呈によりプライバシー権侵害の余地はなくなる | 法の側 | 根拠: アイルランド著作権および関連権法（CRRA 2000）114 条 1〜3 項（写し `rounds/2026-12-13-ie-crra-2000-s114-privacy-photographs-films-snapshot.txt`・行き先: jurisdictions のアイルランドの段）は、私的・家庭的目的で写真・映画を依頼した者に、自らが被写体として写っていなくても、依頼者の権限なく公衆へ提供されない法定のプライバシー権を認める（52・71・72・76・88 条の例外を除く）。有利な側: §6.4 第 1 文は *any right of privacy* を非許諾対象に明記しており（第 2 文の personal data・likeness・voice・performance の例示に限らない）、§6.1 も献呈者以外の者の権利に影響しないとするため、撮影者の献呈は依頼者の 114 条の権利を覆さない。逆側: 受け手が画面上の肖像や個人データの有無だけで適法性を判断すると、被写体でない依頼者の 114 条プライバシー権を見落とすおそれがあり、ACD はこの第三者法定権を処理できない（同写しは WebFetch の 4 片と要約注であり全文のバイトコピーではない・2026-12-20 追記・Gemini）
- §6.1（T287） | 別の読み: 第 1 の句を特許に限ったので、著作権の側では献呈が語の外の許しを足す（目的に要る利用を法が補う働きを、献呈の語が広げる） | 一意 | 根拠: *"This Dedication gives no patent licence by implication beyond what its words give"* は語の外へ足さない対象を特許に限る文で、著作権の側の許しを足す文ではない —— 2.2 は *"every use, known or unknown"*（議題 123 で詰めた語・効果は同じ） を既に語で許し、法が補う働き（コスタリカ 16 条の型）を外さないだけ。逆の読み（法の黙示が Work の供給から生じる）は意図した効果で、*"excludes no licence that the law implies from the Dedicator's own supply of the Work or anything else"* が語で言う
- §1.11（T291） | 別の読み: agent が出した提出は、通知が提出に使う system に示されていれば寄与になる | 一意 | 根拠: 1.11 は通知が *"shown, where the material is submitted, to the person submitting it before it is submitted"* ことを求め、system の肢は消えた —— 人が通知を受けていなければ寄与にならない（逆側: 議題 100 の T267 が拾いたかった場面が外れる・ADOPTING の 1.6 の段の (4)）

### 19.14 法の隙の読み 4 回目の残り（議題 105・2026-12-09・本文 28）

- §2.5(a)（T293） | 別の読み: 放棄が団体を通した徴収まで及び、末文（団体に反して動かない）と張る | 一意 | 根拠: *"any right to collect royalties directly from You"* —— 直接の徴収だけ。献呈の後の新しい頼みは柱書の *"not to authorise or assist"* が閉じる。委ねた素材と権利を示す約束は、知っていれば示す義務の型が承認済み 3 本（MPL-1.1・SPL-1.0 の 3.4(a)・RPL-1.5 —— 寄与者の義務）に在り、許諾する側の約束としては 0（新しさの不利・採掘の照合 PR 8323）
- §5.4(a)（T296） | 別の読み: 2 つ目の *other than* がプライバシーの肢か商標の肢か | 一意 | 根拠: *"indication of origin (other than a right of privacy, publicity, or personality), other than a claim that rests only on"* —— プライバシーの肢を括弧で名詞句の直後に置いた
- §1.11（T298） | 別の読み: 寄与の契約を求める場が「他の条件に置く」になり寄与が生じない | 一意 | 根拠: *"a term that Section 5.4(d) describes does not by itself do so"*
- §2.3（T294） | 別の読み: 文書が教える方法を新しく書いた実装は「派生」でなく、特許の許諾の外 | 試作 T294 を退けた（議題 105・5 / 0 / 0・変えない・3 冊目 §120） | 根拠: *"anything derived from it"* に定義を置かない（議題 105・政策・台帳 LH-95 は残る）—— 2.3(a) の因果で届く読みと、*practise … the Work*（T376 の前の語 —— 今は *practise or transfer Covered Material*。1.13 の Covered Material は *anything derived from it* を含み、2.3(a) も *as to the Work or anything derived from it* を持つので、割れの中身は同じ）の外と論じる読みが割れる〔2026-12-19 補い（本文・ドシエの照らし）: 3 列目は議題 105（2026-12-09）の後も「試作 T294」のままで、道具（measure_legal_uncertainty の §19・list_open_items）は開いている試作に数えていた。決定の記録（3 冊目 §120「変えない」）に合わせた。閉じても割れは消えない —— 台帳 LH-95 は「残る」のまま〕
- §4.1（T295） | 別の読み: *or as Section 8 states* の参照の先が定まらない | 一意 | 根拠: *"or as Section 8 states"* —— 8 の責任の制限を 4.1 の禁じる制限と読ませない（議題 90 の T226・逐条 4.1 の行・議題 105 で変えない）
- §7.2(b)（T297） | 別の読み: 献呈の前の譲受人も縛る | 一意 | 根拠: *"is, after this Dedication is applied, transferred"*
- §5.4(a)（T299） | 別の読み: fork の「X の library で作った」に、X の商標の請求が約束の外で立つ | 一意 | 根拠: *"or on nominative reference that Section 6.2 describes"* —— EU 商標規則 2017/1001 第 14 条 1 項 (c)（商標権者の商品・役務を指し示すための指名的使用は止められない・写し `rounds/2026-12-13-eu-eutmr-2017-1001-art14-as-adopted-snapshot.txt`）と同じ方向で、§6.2 の指名的言及を商標除外から外し約束の内へ戻している（有利）。逆側（法の層・2026-12-20 補記・Gemini）: 同 14 条 2 項は工業上・商業上の公正な慣行（*honest practices in industrial or commercial matters*）に適合することを要件としており、個別のフォーク表示が真実の指名的言及にとどまるか出所混同・不正競争に当たるかは各法域の商標法が決める（EU 司法裁判所 *Gillette* C-228/03 は写し未取得・同写しは WebFetch の 3 片と要約注であり全文のバイトコピーではない）
- §10.1（T300） | 別の読み: 例の通知が、データ保護まで 2.5(d) の約束が及ぶと読ませる | 一意 | 根拠: *"Section 2.5(d) covenants not to assert some claims of privacy, publicity, or personality"*

### 19.15 本文の種（議題 108・2026-12-10・本文 28）

- §10.4（T192） | 別の読み: 他人の ACD の物を通知ごと渡しただけの人が、10.4 で献呈者になる | 一意 | 根拠: *"other than to material that the person only passed on with another person's notice of this Dedication"*
- §2.3(b)（T193） | 別の読み: 処理されたことだけで学ばれたと「示される」—— 証拠の評価を本文が決める | 一意 | 根拠: *"A feature is not learned or extracted from the Work merely because the Work was processed"* —— 範囲の形
- §7.4（T170・T204） | 別の読み: *so far as* と *to the fullest extent* が違う限りを言う（7.4 だけが違う語で同じ限りを言うと、違う限りと読ませる —— 語形の揺れの試作 T204 の 7.4 の分を T170 (ii) に含めて採った・逐条の冊の 7.4 の行と同じ） | 一意 | 根拠: 同じ役の句は *"to the fullest extent the law permits"* の 1 つの形（9.2 *where the law permits*（T416 の前の語 —— 今は *where lawful*） と 4.2 *So far as the law requires* は役が違う）
- §9.2（T301） | 別の読み: 無効の 1 語（*not*）だけを切り離す | 一意 | 根拠: *"any part of one that can stand alone"*
- §1.11（T302） | 別の読み: 献呈者の Work がまだ無い新しい repository への最初の寄与は Contribution でない | 一意 | 根拠: *"or in material offered with a notice of this Dedication"*
- §5.6（T303） | 別の読み: 2 条が献呈者の Result の別の権利まで許諾する／逆に 2.3 の特許の許諾を Result について外す | 一意 | 根拠: *"Section 2 grants, surrenders, or covenants nothing as to a right in such material other than a Covered Right or a Patent Claim"*（T311 の前の語） —— *or a Patent Claim* が 2.3・2.5(b) を残す（ドシエの条件）
- §5.6（T305） | 別の読み: 更新を続けるデータベースの権で、中身である Work の抽出を止める | 一意 | 根拠: *"The Dedicator will not assert a right in that material against the extraction or re-utilisation of what is the Work"*（T371 の前の語） —— 逆側: 献呈者に重い（T308 で 7.4 と 8.2(c) の列に入り、違反の責任は制限されない）。ライセンサー自身の不主張・不行使の約束は承認済み 56 本に 2（CECILL-2.1・EUPL-1.2）で、責任の制限の外に名指す型は 0（採掘・PR 8389 の写し）
- §8.2(c)・§7.4（T308） | 別の読み: 5.6 の不主張の約束だけが責任の制限の内で、受益者が頼れない | 一意 | 根拠: *"in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6"*・*"Sections 2.5, 3.1, 5.1, 5.2, 5.3, 5.6, 7.5, and 7.6"*（T379 の前の語）
- §10.7（T304） | 別の読み: 6.1 の「献呈者以外の者の権利に影響しない」が 10.3・10.5 の本文の作者の許しを空にする | 一意 | 根拠: *"Section 6.1 does not limit the permissions in Sections 10.3 and 10.5, which the authors of this text give"*
- §2.1（T306） | 別の読み: 放棄が移転と読まれ、移転の規律（書面・期限・対価）が当たる | 法の側 | 根拠: *"Surrender transfers no rights."*（議題 123 で詰めた語・効果は同じ） —— 承認済みに前例 0（CC0 にも無い・新しさの不利）・法が放棄を移転と扱うかは jurisdictions（メキシコ 30 条・33 条）
- §5.3（T170） | 別の読み: *so far as the law allows* と *to the fullest extent the law permits* で禁反言の及ぶ限りが違う | 一意 | 根拠: *"To the fullest extent the law permits, the Dedicator is estopped from doing so"* —— 同じ役の句は 1 つの形
- §2.6（T307） | 別の読み: *no other work of the Dedicator* の *work* が定義語の Work と読まれる | 一意 | 根拠: *"exclude the Dedicator's other material"*（議題 123 で詰めた語・効果は同じ）
- §1.7・§7.2(b)・§7.5 | 別の読み: 欧州特許出願の譲渡・実施許諾は単一の欧州法で対抗要件が統一され、ACD の §7.2(b) 承継人拘束が全指定国で一律に働く（あるいは逆に特許付与前の出願移転には §7.5 が届かない） | 法の側 | 根拠: 欧州特許条約（EPC 17 版・2020 年 11 月）71〜74 条（写し `rounds/2026-12-13-epc-71-74-application-transfer-licence-law-applicable-snapshot.txt`・公式 PDF から `pdf_text.py` で抽出・行き先: jurisdictions の EU・欧州特許の段）は、欧州特許出願を指定締約国の一部または全部について譲渡・権利設定でき（71 条）、書面および当事者の署名を要する譲渡（72 条）と契約上の実施許諾（73 条）を認めつつ、財産権としての規律は各指定国の国内特許出願法に委ねる（74 条）。有利な側: §7.5 は譲渡・排他的許諾・担保設定の際の負担承継確保を献呈者に義務付け、§7.2(b) は承継人拘束を明示するため、EPC 71・73 条の指定国別譲渡・許諾の場面でも約束違反責任（§8.2(c)）の根拠が残る。逆側: EPC 74 条により出願段階のライセンス対抗要件や善意譲受人保護は指定国ごとの国内法に分散し、EPC 72 条の書面・署名要件や特許付与前の出願が §1.7 の「Patent Claim」に当たるかの解釈も各国内法・裁判所の判断に委ねられる（同写しは PDF テキスト層抽出であり規則 Rules 22〜24・85 は未収載・2026-12-20 追記・Gemini）

### 19.16 法の隙の読み 5 回目の語で閉じる型（議題 111・2026-12-10・本文 28）

- §2.5(a)（T309） | 別の読み: 示す約束の違反に救済が無い／適用の時に既に Work に在った素材を拾わない | 一意 | 根拠: *"when it applies this Dedication to, or includes in the Work, that material, so that a person or an automated system can determine them. That undertaking is subject to Section 8.2, which does not limit an order to perform it"*（T378 の前の語） —— 逆側: 損害は 8.2 の制限の内（10.4 と同じ扱い・政策）
- §7.4（T309） | 別の読み: 2.5(a) の示す約束が *the covenants in Sections 2.5* に入るか割れる | 一意 | 根拠: *"the undertakings in Sections 2.5(a) and 10.4"*（T379 の前の語）
- §5.6（T311・T312） | 別の読み: 埋め込んだ写しの人格権・2.5(d) の請求が第 3 文で外れる／回避の禁止の法の力で Work の取り出しを止める | 一意 | 根拠: *"other than a right in the Work, a Covered Right, a Patent Claim, or a claim that Section 2.5(d) describes"*（T328 の前の語）・*"to the extent the circumvention is effected by exercising, as to what is the Work, a permission this Dedication gives"*（T344 の前の語） —— 逆側: 手段は事実として 1 回で破られる（放棄の範囲だけを限る・GPL-3.0 §3 と同じ交換）
- §1.11（T313） | 別の読み: 共著者の 1 人の印で寄与の全部が外れる | 一意 | 根拠: *"is excluded as to that person, and as to any person with whose authority that person marks it"*
- §10.4（T313・T316） | 別の読み: 出すだけの人が作った人を外す／守秘の寄与の時が 10.2 との輪になり、提出と公開の間の譲受人が縛られない | 一意 | 根拠: *"or another with that person's authority"*・*"first made available by anyone"*・*"Sections 7.2 and 7.5 then apply as from its submission"*
- §2.1（T314） | 別の読み: 共有者の全員が献呈しても、どの持分も放棄されない | 一意 | 根拠: *"until every other holder of that right has applied this Dedication to its share or is bound by it under Section 7.2"* —— 逆側: 条件付きの放棄を許さない法では 2.7 が受ける（法の層）
- §4.2（T315） | 別の読み: 約束・同意・放棄に承諾の道が無い | 一意 | 根拠: *"any licence, consent, waiver or covenant here to arise or bind"*（議題 123 で詰めた語・効果は同じ） —— *surrender* は列に入れない（公有にする一方の行為を申込みと読ませない）
- §2.3（T317・T318） | 別の読み: (a) と (b) の両方を要する／所有するが支配しない請求項に許諾が届く | 一意 | 根拠: *"; or (b)"*・*"The licence reaches only a Patent Claim that the Dedicator controls"*
- §6.1（T319） | 別の読み: 支配だけの請求項の持ち主が 6.1 を盾にする | 一意 | 根拠: *"except as Sections 2.3, 2.5(d), and 7.2 state"* —— 2.5(b) は持ち主の権利に触れないので名指さない
- §1.6（T320） | 別の読み: 手放した後の権利は Covered Right でなく、2.5(a)・7.2(b) の外 | 一意 | 根拠: *"A right that is a Covered Right when the Dedicator applies this Dedication or at any later time remains one after the Dedicator ceases to hold it"* —— 2.1 の放棄は譲受人の手で新しく効かない（献呈者が持つ時に効く）。逆側（法の層・2026-12-19 補記・Gemini）: 上流の許諾に基づく権利が終了した後の再許諾の存続や、追認前の処分・強制執行・倒産管財人の行為の効力（独 BGB 184 条 2 項・UrhG 35 条 1 項、写し `rounds/2026-12-18-de-bgb-184-urhg-35-consent-retroactivity-snapshot.txt`・LH-136）は §6.1 の通り各法の層に委ねられ、本文の語は上流の所有者を縛らない（同写しは WebFetch の逐語の片でありバイトコピーではない）
- §10.2（T321） | 別の読み: 代理人の置いた通知が範囲の規則の外 | 一意 | 根拠: *"placed by a Dedicator, or another with the Dedicator's authority"*（T365 の前の語）
- §1.7（T322） | 別の読み: 適用の時に譲った請求項は「手放した後も Patent Claim」に入らない | 一意 | 根拠: *"when the Dedicator applies this Dedication or at any later time remains a Patent Claim"*
- §1.3（T323） | 別の読み: 承継人が承継した物について献呈者になる | 一意 | 根拠: *"makes no person a Dedicator; Section 7.2 states how such a person is bound"*
- §7.2(b)・§7.5（T325） | 別の読み: 5.6 の不主張の約束が、献呈者がデータベースを譲ると譲受人に届かない | 一意 | 根拠: *"or a right in material that Section 5.6 describes"*（T329 の前の語）・*"to the extent that Section 5.6 states the Dedicator will not assert it"*（T329 の前の語） —— 逆側: 献呈者に重い・データベースの権は EU・英国など限られた法域

### 19.17 外の読みの材料（`acd16-review/` の PR・2026-12-11・本文 28）

別の AI が出した 25 本の注（UNIQUE-READING を触る PR）を、統合の読む係の下ごしらえ（`acd-compact/acd16-review-triage/unique-reading-25.md`）に当てて判断した。13 本を行の形に書き直して採り、12 本（PR 8438・8439・8440・8441・8443・8446・8448・8456・8460・8475・8479・8480）は既存の行か台帳の行（LH-13・15・18・46・92 ほか）が既に持つ論点なので採らなかった。

- §7.2(b) | 別の読み: 英国で、7.2(b) に縛られない排他的ライセンシー（CDPA 101 条）の訴えに、受け手は 2.2 の許諾を抗弁として使えない | 法の側 | 根拠: CDPA 101 条 (3) は、排他的ライセンシーの訴えで被告が権利者本人に対して使えた抗弁を使えると定める —— 適用の前に成立した 2.2 の許諾は抗弁として届く。後のライセンシーに 2.5・5 の約束を積極的に履行させるのは 7.2(b) の縛りの問い（写し `rounds/2026-12-04-cdpa-1988-s101-exclusive-licensee-snapshot.txt`・行き先: jurisdictions の英国の段）（PR 8437・別の AI の材料・本文が行の形に書き直して採った）
- §2.6 | 別の読み: 豪州で 2.6 の包括の同意が効かないとされると、具体的な改変への同意まで無効になる | 法の側 | 根拠: McCallum v Projector Films [2026] FCA 173 は一般的な放棄を退け、それ以外の同意・禁反言の範囲は判断を留保した（段落の引用は写しに在る所だけ —— 係: [691] は写しに無い）。2.6 の列挙（*omitting the author's name, modification*）は具体の行為への同意として読まれる余地を残し、効かない所は 2.7 が受ける（写し `rounds/2026-12-06-au-mccallum-2026-fca-173-s10-3-snapshot.txt`・行き先: jurisdictions の豪州の段）（PR 8442・別の AI の材料・本文が行の形に書き直して採った）
- §7.4 | 別の読み: 日本で、受益者は受益の意思表示（民法 537 条 3 項）をするまで 7.4 の約束の履行を求められない | 法の側 | 根拠: 537 条 3 項は第三者の権利が受益の意思表示の時に生じると定める —— 7.4 を第三者のためにする契約と読む法では意思表示が要り、物を受け取った事実だけでは足りない。2.2 の直接の許諾はこの手続きを要しない（写し `rounds/2026-11-16-third-party-beneficiary-minpo-537-crtpa-1999-bgb-328-snapshot.txt`・行き先: jurisdictions の日本の段）（PR 8444・別の AI の材料・本文が行の形に書き直して採った）
- §7.2・§7.5 | 別の読み: 米ニューヨーク州で、譲受人は契約上の負担を引き受けない限り 7.2 に縛られない | 法の側 | 根拠: 契約上の権利の譲受人が双務契約の負担を引き受けたかを問う州判例がある —— 7.2 の名指し、譲渡証書の引受の条項、7.5 に反した譲渡人への請求は別々の根拠で、どれが効くかは州法が決める（写し `rounds/2026-12-01-us-ny-succession-assumption-snapshot.txt`・行き先: jurisdictions の米国の段）（PR 8450・別の AI の材料・本文が行の形に書き直して採った）
- §1.7 | 別の読み: ドイツで従業者発明の報酬（ArbnErfG 9 条）があると、献呈者は請求項を支配しない | 法の側 | 根拠: 9 条の報酬は使用者が職務発明を取得したことで生じ、特定の許諾で新たに生じる支払いではない —— 1.7 の *without breaching an obligation to, or incurring a payment to, another person* は許諾で生じる支払いを問うので、既に生じた雇用上の報酬では支配は外れない読み（台帳 LH-67 (c)・写し `rounds/2026-12-06-de-arbnerfg-9-employee-invention-compensation-snapshot.txt`・行き先: jurisdictions のドイツの段）（PR 8452・別の AI の材料・本文が行の形に書き直して採った）
- §2.5(b) | 別の読み: 米国で、消尽（Quanta）に頼るだけで、購入した機器と同じ型の機器を新しく作れる | 法の側 | 根拠: Quanta と Bowman は、適法に売られた個体の使用・再販売と、新しい特許製品の製造を分ける —— 新しく作る者は消尽でなく、2.3 の許諾か 2.5(b) の約束が自分の行為に届くかで受ける（写し `rounds/2026-12-04-us-quanta-bowman-specht-snapshot.txt`・行き先: jurisdictions の米国の段）（PR 8454・別の AI の材料・本文が行の形に書き直して採った）
- §5.2・§6.1 | 別の読み: カナダで電子的な権利管理情報（RMI）を削除・改変すると、§5.2 の授権があっても著作権法 41.22 条の禁止・救済対象となる／逆に §5.2 が第三者の RMI の除去まで適法化する | 法の側 | 根拠: カナダ著作権法（R.S.C. 1985, c. C-42）41.22 条 1〜3 項（写し `rounds/2026-12-13-ca-copyright-act-s41-22-rmi-justice-xml-snapshot.txt`・Justice Canada `laws-lois-xml` からスクリプト抽出・行き先: jurisdictions のカナダの段）は、著作権者の同意なく故意に電子的 RMI を削除・改変し侵害の助長・隠蔽または 19 条報酬権への悪影響を知りまたは知るべきであった場合に差止・損害賠償等の救済を認める。有利な側: 献呈者自身の RMI については §5.2 が明示的に除去・改変を授権し（かつ §2.1・§2.2 が献呈者の著作権を放棄・許諾するため）、41.22 条 1 項の「著作権者の同意なく」に当たらない。逆側: Work に含まれる第三者（上流著作権者・実演家・レコード製作者、§6.1 で影響を受けない）が付した RMI については献呈者の同意が効かず、§5.2（T223）も献呈者またはその代理人による付与分に限定しているため、第三者の RMI の除去は依然として 41.22 条 2・3 項の救済対象となりうる（同写しは XML からの抽出であり制定法全文のバイトコピーではない・2026-12-20 追記・Gemini）
- §5.2 | 別の読み: 日本で、形式の変換で権利管理情報が落ちると、それだけで 113 条 8 項の違反になる | 法の側 | 根拠: 113 条 8 項 2 号は記録・送信の方式の変換に伴う技術上の制約によるやむを得ない場合を除く —— 故意と変換の制約を確かめる。5.2 の授権の範囲（献呈者が付けた情報）は別に決まる（台帳 LH-65・写し `rounds/2026-12-05-jp-chosakukenho-113-8-2-1-22-rights-management-information-snapshot.txt`・行き先: jurisdictions の日本の段）（PR 8457・別の AI の材料・本文が行の形に書き直して採った）
- §10.4 | 別の読み: 1 つの提出に含まれた独立の 2 file も、共同著作物として 1 人の留保が全体に響く | 法の側 | 根拠: ドイツ著作権法 8 条 1 項の共同著作は各人の寄与を別々に利用できないことを要する —— 別々に利用できる寄与は共同著作物でなく、10.4 の「その人の分だけ」の留保がそのまま働く（写し `rounds/2026-12-06-de-urhg-8-fr-cpi-l113-3-coauthors-share-waiver-snapshot.txt`・行き先: jurisdictions のドイツの段）（PR 8461・別の AI の材料・本文が行の形に書き直して採った）
- §2.2・§2.5(a) | 別の読み: 管理団体に委ねた権利でも、献呈者は 2.2 で営利の利用まで許諾できる | 法の側 | 根拠: VGG 11 条と指令 2014/26 の 5 条 3 項が残すのは非営利の利用の許諾だけ —— 委ねた権利の営利の利用は団体の管理のまま（2.5(a) の限りの文が受ける）。委ねた権利と利用の類型ごとに確かめる（台帳 LH-92・写し `rounds/2026-12-05-de-urhg-31-vgg-11-crm-directive-5-exclusive-and-cmo-snapshot.txt`・行き先: jurisdictions のドイツの段）（PR 8467・別の AI の材料・本文が行の形に書き直して採った）
- §5.4(a) | 別の読み: 6.2 が指名的な言及を制限しないので、製品広告に認証のロゴとして出す表示まで許される | 法の側 | 根拠: Lanham Act 43 条 (a)(1)(A) は出所・関係・後援の混同のおそれを問う —— README の依存の一覧に事実を書くことと、製品の広告に認証のロゴとして出すことは別の事実。6.2 は指名的な言及を「制限しない」と言うだけで、混同を生む表示を許諾しない（出所の表示の権は 5.4(a) で約束の外）（写し `rounds/2026-12-08-us-15-usc-1125-a1-lanham-43a-cornell-snapshot.txt`・行き先: jurisdictions の米国の段）（PR 8470・別の AI の材料・本文が行の形に書き直して採った）
- §7.2(b) | 別の読み: フィリピンで「排他的」と名の付く許諾を受けた者は、許諾の外の媒体の侵害も訴えられ、7.2(b) に縛られる | 法の側 | 根拠: RA 10372 による改正後の知的財産法 180.4 条は、排他的ライセンシーに許諾の範囲内で許諾者の権利と救済を認める —— 7.2(b) の *entitled to enforce it* は許諾の範囲で測る（写しは rounds/ に無い〔2026-12-19 補い（本文・ドシエの照らし・時刻は main に入った時）: この行が main に入った 2026-12-12 01:42 JST（d1a10584・PR 8491）の 37 分後、02:19 JST（ffe3e697・PR 8547）に写し `rounds/2026-12-11-ph-ra-10372-s8-ipc-180-snapshot.txt` が入った。その 18 行目が 180.4 条を持つ（道具が逐語の片で返した形で、byte の写しではない）〕 —— 採掘が取る・行き先: jurisdictions）（PR 8473・別の AI の材料・本文が行の形に書き直して採った）
- §7.2(c) | 別の読み: 日本で、7.2(c) が縛る死後の人格的利益の保護の持ち主は遺族だけ | 法の側 | 根拠: 著作権法 116 条 3 項は、著作者・実演家が遺言で遺族に代わる者を指定できると定める —— 7.2(c) の *however that entitlement arose* はその指定の者にも届く（台帳 LH-6・写し `rounds/2026-12-04-jp-minpo-548-2-chosakukenho-18-116-snapshot.txt`・行き先: jurisdictions の日本の段）（PR 8476・別の AI の材料・本文が行の形に書き直して採った）
- §2.5(c)・§2.6・§7.2(c) | 別の読み: 台湾では人格権は著作者に一身専属で譲渡も相続もできず（著作権法 21 条）、著作者の死亡または法人消滅後も生存・存続時と同様に保護されるため（18 条本文）、§2.6 の放棄や §7.2(c) の承継人拘束が機能しない | 法の側 | 根拠: 21 条「著作人格權專屬於著作人本身，不得讓與或繼承。」および 18 条本文「著作人死亡或消滅者，關於其著作人格權之保護，視同生存或存續，任何人不得侵害。」（写し `rounds/2026-12-18-tw-copyright-act-15-16-18-21-chinese-text-snapshot.txt`・英訳 `rounds/2026-12-18-tw-copyright-act-17-18-21-moral-rights-snapshot.txt`、台帳 LH-6・行き先: 問い 3 / jurisdictions）は自然人の死亡と法人の消滅の双方に及ぶ（不利・§7.2(c) の *death or dissolution* と同型）。有利な側: 18 条但書「但依利用行為之性質及程度、社會之變動或其他情事可認為不違反該著作人之意思者，不構成侵害。」は、著作者の意思に反しないと認められる利用を侵害としないため、§2.6 の生前・死後を通じた明示的同意（*at any time, even after the Dedicator's death*）が意思の証拠として働く余地を支える（日本著作権法 60 条但書と同型）。逆側: 予見できない改変を含む包括的事前同意が 18 条但書や 17 条（同一性保持権）を満たすかは台湾の裁判所が決める事項であり、両写しは WebFetch の逐語片であって公布正文のバイトコピーではない（2026-12-20 追記・Gemini）
- §6.1 | 別の読み: 6.1 の「語の外に黙示で与えない」が、EU のソフトウェアのバックアップの法定の例外まで外す | 一意 | 根拠: 6.1 *"does not displace an exception or limitation that a statute places on a right"* —— ソフトウェア指令 5 条 2 項（使用に必要なバックアップ）と 8 条（それに反する契約の条項は無効）を実施する国内法の例外は外れない（写し `rounds/2026-11-19-eu-software-directive-2009-24-art-5-6-8-snapshot.txt`）（PR 8484・別の AI の材料・本文が行の形に書き直して採った）

### 19.18 外の読みの材料・2 回目（`acd16-review/` の PR・2026-12-12・本文 28）

2 回目の 23 本（UNIQUE-READING を触る PR）を、統合の読む係の下ごしらえ（`acd-compact/acd16-review-triage/wave2-unique-reading-23.md`）に当てて判断した。6 本を行の形に書き直して採り、17 本（PR 8500・8503・8504・8506・8508・8510・8513・8515・8517・8520・8523・8524・8527・8530・8532・8533・8538）は台帳の行か冊の既存の行が既に持つ論点なので採らなかった。

- §1.11 | 別の読み: 中国で、提出の前に場の通知が在るだけで、寄与の献呈の条件が契約の内容になる | 法の側 | 根拠: 民法典 496 条は、定型条項のうち相手方に重大な利害のある事項について合理的な注意の喚起と、求めに応じた説明を求め、それを欠いて相手方が注意しなかったか理解しなかったときは、その条項が契約の内容にならないと主張できる。497 条の無効とは段が違う —— 1.11 の *"to the person submitting it before it is submitted"* は注意の喚起の事実の一つで、説明の求めへの応答までは言わない（台帳 LH-9・写し `rounds/2026-12-05-cn-civil-code-496-497-992-standard-terms-personality-snapshot.txt`・行き先: jurisdictions の中国の段）（PR 8497・別の AI の材料・本文が行の形に書き直して採った）
- §1.12 | 別の読み: メキシコで、1.12 の素材ごとの適用の時は、将来の作品の包括の移転（LFDA 34 条で無効）に当たる | 一意 | 根拠: 1.12 *"as to any material, the time the Dedicator applied it to that material"* —— 適用は素材ごとの行為で、作者が今後作る作品をまとめて囲い込まない。後に作った別の作品には別の適用が要る（写し `rounds/2026-12-07-mx-lfda-30-35-transmision-licencias-escrito-snapshot.txt`）（PR 8499・別の AI の材料・本文が行の形に書き直して採った）
- §2.5・§1.12 | 別の読み: 英国著作権法では *authorise* が「行為をする権利の付与・装い」に限定され単なる助力・可能化に及ばないため、§2.5 の不行使約束が第三者による権利行使への助力を捕捉しない／逆に §1.12 へ一般の授権帰属文を置くと §2.2 の許諾行為まで献呈者の行為と読まれうる | 法の側 | 根拠: *Twentieth Century Fox Film Corp v Newzbin Ltd* [2010] EWHC 608 (Ch) 89–90 段（*CBS Songs v Amstrad* [1988] AC 1013 を引用・写し `rounds/2026-12-14-uk-newzbin-2010-ewhc-608-ch-authorise-snapshot.txt`、行き先: jurisdictions §7）は *“authorise” means the grant or purported grant of the right to do the act complained of. It does not extend to mere enablement, assistance or even encouragement.* と判示する。有利な側: §2.5 は *"not to authorise or assist"* と *assist* を並置しているため、英国法の狭い *authorise* の隙を語で塞いでおり、§1.12 には一般の授権帰属文（T377）を入れず §1.3・§10.2・§10.4 へ限定することで §2.2 の許諾行為が献呈者の §5.1・§3.1 違反に跳ねる逆方向の危険も回避している。逆側: *Newzbin* は第一審（高等法院衡平法部）判決であり（89 段の *Amstrad* は貴族院）、*assist* が消極的な便宜供与や資金提供まで含むかは各法域の契約解釈に委ねられる（同写しは WebFetch の短い逐語片であり判決全文のバイトコピーではない・2026-12-20 追記・Gemini）
- §2.5(a) | 別の読み: 作曲者が 2.5(a) で直接の徴収を放棄すると、歌手（実演家）の放送の報酬の請求（アルゼンチン 11.723 号法 56 条）も消える | 一意 | 根拠: 6.1 *"This Dedication affects no right held by a person other than the Dedicator"* —— 献呈者でない実演家の請求には届かない。権利者と行為を分けて記録する（写し `rounds/2026-12-08-ar-ley-11723-51-53-56-snapshot.txt`）（PR 8501・別の AI の材料・本文が行の形に書き直して採った）
- §2.4 | 別の読み: ケニアで、期間を特定しない許諾は 3 年で終わる（著作権法 33 条 7 項）ので、2.4 の許諾も 3 年で終わる | 一意 | 根拠: 2.4 *"irrevocable for the full term of each Covered Right and Patent Claim they reach"* —— 期間を特定している（写しは rounds/ に無い〔2026-12-19 訂正（本文・ドシエの照らし・時刻は main に入った時）: この行が main に入った 2026-12-12 02:34 JST（a1ea8c58・PR 8622）には、写しは在った —— その 15 分前の 02:19 JST（ffe3e697・PR 8547）に入った `rounds/2026-12-11-ke-copyright-act-s31-s33-3-rev-2022-snapshot.txt` の 23 行目が、33 条 (7) を逐語で持つ（版は Revised Edition 2022 で、KE045 と同じ文かは照らしていない）〕 —— 採掘が取る・ケニアの条は `ACD-1.0.jurisdictions-sources-2.md` §9p が WIPO Lex KE045 で読んだ）（PR 8507・別の AI の材料・本文が行の形に書き直して採った）
- §10.7 | 別の読み: 10.5 が本文の写しと配布を許すと、第三者が独自に作った翻訳の文案の権利（ベルヌ条約 2 条 3 項）まで許したことになる | 一意 | 根拠: 10.7 *"Section 6.1 does not limit the permissions in Sections 10.3 and 10.5, which the authors of this text give"* —— 許すのは本文の作者で、第三者の翻訳者の権利は 6.1 の他人の権利のまま（写しは rounds/ に無い —— WIPO の条約の本文）（PR 8511・別の AI の材料・本文が行の形に書き直して採った）
- §2.4 | 別の読み: EU の不利用による撤回権（DSM 指令 22 条）で、長く使わなかった受け手への 2.4 の許諾を撤回できる | 一意 | 根拠: 22 条 1 項は排他的に許諾・移転した権利の不利用を扱い、2.4 の許諾は全ての者へのもので排他的でない（*"irrevocable for the full term of each Covered Right and Patent Claim they reach"*）。別に交わした排他的な契約があれば、その契約に当てる（写し `rounds/2026-12-03-eu-dsm-2019-790-art-18-23-recitals-72-82-snapshot.txt`）（PR 8519・別の AI の材料・本文が行の形に書き直して採った）

### 19.19 法の隙の読み 6 回目と外の材料（議題 112・本文 28）

- §4.2（T326） | 別の読み: 承諾の期間を定めない申込みが相当の期間で失効する（商法 508 条 1 項の型） | 法の側 | 根拠: *"can be accepted for the full term of each right it concerns, including a right on which rests a claim it concerns"* —— 承諾の期間を関わる権利と請求の載る権利ごとの存続期間として定める。508 条を当事者が外せるかは条から決まらない（法の層・行き先: jurisdictions §2 の商法 508 条の段）
- §1.11（T327） | 別の読み: 私信で「寄与でない」と伝えれば、10.4 の公開の記録の限りを迂回して外せる | 一意 | 根拠: *"in the material or in a record published with it"* —— 10.4 と同じ置き場所
- §5.6（T328） | 別の読み: 5.6 の第 3 文が 5.5(a) で外した献呈者自身の Result の請求を戻す | 一意 | 根拠: *"or a claim that Section 2.5(d) reaches"* —— 7.2(b)・7.5 と同じ語で、5.5 が限った後の範囲
- §7.2(b)・§7.5（T329） | 別の読み: 7.5 の限りに回避の力の放棄が入らず、7.2(b) は限りなく縛る | 一意 | 根拠: *"or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes"* —— 両方に同じ句を最後の項の中に置き、Covered Right と Patent Claim の項に限りが掛からない（ドシエの反例）。*limits* は 5.6 の不主張と回避の力の放棄の両方を受ける
- §2.5(a)（T331） | 別の読み: 受け手が使用料の請求の相手を知れない | 一意 | 根拠: *"the organisation, the material, and the rights it so assigned or entrusted"*
- §5.2（T332） | 別の読み: 権利管理情報を表す番号・符号だけを外すことは授権の外 | 一意 | 根拠: *"including a number or code representing that information"*
- §10.4（T333） | 別の読み: 一部の人だけが外した素材で、誰の分が外れたかを受け手が判別できない | 一意 | 根拠: *"where it is excluded only as to some persons, those persons"* —— 身元は *"does not require the Dedicator to make public an identity that those persons have not made public"*（7.6 と同じ型）。公にしていない身元の分は、提出の時の名・仮名・識別子で示せる（*"The Dedicator may identify those persons by the name, pseudonym, or other identifier under which they submitted the material"* —— ドシエの反例）。職務著作との対応（2026-12-20 補記・Gemini）: 米 17 U.S.C. 201 条 (b) は職務著作につき書面の別段の合意がない限り使用者を著作者・全著作権者とする（写し `rounds/2026-12-13-us-17-usc-201-b-work-made-for-hire-snapshot.txt`・被用者の範囲は *Reid* の `rounds/2026-12-12-us-scotus-reid-1989-dastar-2003-tasini-2001-snapshot.txt`・日本著作権法 15 条は `rounds/2026-11-19-jp-chosakukenho-15-urhg-43-69b-employee-works-snapshot.txt`）。有利な側: §1.11（T313）は権限を与えた者にも除外を及ぼし、§10.4（T333・T354）は除外対象の者および未特定者の有無の明示を求めるため、使用者由来の除外がある旨の警告経路を備える。逆側（法の層）: 従業員が個人のハンドルのみで提出・除外表示し使用者を開示しない場合、提出時の識別子だけでは実際の権利者（使用者）が判明せず、使用者の授権の有無も本文の語では確定しない（同写しは WebFetch の 3 片であり全文のバイトコピーではない）

### 19.20 議題 94〜102 の採用で行の無かった条（2026-12-13・ドシエの照合）

`CHANGES-ACD-1.6-FROM-1.5.txt` が名指す試作 124 件のうち、この冊に行の無い 25 件を数えて足した（議題 112 の採用の branch 31a821bd に当てた・根拠の語は今の草案に在ることを照らした）。別の読みは各試作の節の見出し（`ACD-1.6-SECOND-CLARITY-TRIAL.md`・`ACD-1.6-THIRD-CLARITY-TRIAL.md`）から取った —— 本文の確かめを待つ。

- §7.4（T208） | 別の読み: 10.4 の示す約束を怠られた受け手が、約束の相手でないので献呈者に何も求められない | 一意 | 根拠: *"and the undertakings in Sections 2.5(a) and 10.4, as intended beneficiaries"*（T379 の前の語） —— 受け手は受益者として依拠する（救済は 8.2 に服し、履行の命令は 19.11 の T266 の行）
- §5.4(d)（T231） | 別の読み: *asked of the person submitting it* が条件でなく Contribution に掛かり、提出者に求めない条件まで除外に入る | 一意 | 根拠: *"(d) a term, asked of the person submitting a Contribution, about that Contribution"* —— 掛かりの句を例外の前に置いた
- §2.1（T233・T280） | 別の読み: 共有の持分の放棄が他の共有者の持分を強める（民法 255 条の型）／持分を除いて放棄しつつ Work の全体を公有に置くと言う | 一意 | 根拠: *"except a share in a co-owned right whose surrender would pass to another holder"*（T335 の前の語） と *"and, subject to that exception, places the Work in the public domain"*（T335 の前の語） —— 持分の終わりは 19.16 の T314 の行
- §10.4（T234） | 別の読み: 寄与者の提出は書面と署名を欠き、方式を求める法の下で献呈が効かない | 法の側 | 根拠: *"A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature"* —— 満たすかは各法の方式が決める（10.2 の T201 の行と同じ型・jurisdictions）
- §8.1（T236） | 別の読み: 限りの無い否認が、消費者の法（英 CRA・豪 ACL）の下で条ごと効かない | 法の側 | 根拠: *"TO THE FULLEST EXTENT THE LAW PERMITS, THE WORK IS PROVIDED"* —— 否認は法の許す範囲で効き、その外は 9.2 が受ける（消費者の法で否認がどこまで効くかは QUESTIONS の問い 9）
- §8.1・§8.2(b) | 別の読み: 豪州消費者法（ACL）の下で、§8.1・§8.2 の全面否認だけで消費者保証違反の責任を排除でき、または §8.2(b) により ACL 64A 条の代替制限（交換・修理・再提供等）も自動的に働く | 法の側 | 根拠: 豪州競争・消費者法 2010 年（Cth）別表 2（Australian Consumer Law）29 条 (1)(m)・64 条 (1)・64A 条（写し `rounds/2026-12-10-au-acl-sch2-s29-1-m-s64-1-s64a-docx-snapshot.txt`・公報 `.docx` からの直接抽出・台帳 LH-12・行き先: jurisdictions の豪州の段）は、消費者保証や責任を排除・制限・変更する契約条項を無効とし（64 条 (1)）、取引・商業上の虚偽または誤認を招く保証排除表示を禁じ（29 条 (1)(m)）、非家庭用財・役務については交換・修理・再提供またはその費用負担に責任を「制限」する条項に限り公正・合理性の下で有効とする（64A 条 (1)〜(4)）。有利な側: §8.1 の *"TO THE FULLEST EXTENT THE LAW PERMITS"* および §8.2(b) の法定留保は絶対排除の虚偽表示を避ける（29 条 (1)(m) リスクの緩和）ほか、無償の公有献呈がそもそも「取引・商業上の供給（*supply in trade or commerce*）」に当たるか自体が先決問題である。逆側: §8.2(b) は 64A 条型の代替上限（交換・修理・再提供または費用負担）を持たないため、事業者による献呈が非家庭用財・役務の供給に当たると解された場合、64 条 (1) により全面排除が無効となる一方、64A 条が許容する責任制限の受け皿も取り逃す設計になっている（2026-12-21 追記・Gemini）
- §5.4(b)（T238） | 別の読み: 除外が 6.3 の外の虚偽の言明の請求まで外す | 一意 | 根拠: *"(b) a claim for a false statement or representation that Section 6.3 describes"*
- §7.2(a)（T239・T269） | 別の読み: 承継人が献呈者から得ていない自分の物まで、また献呈の前に得た物まで縛られる | 一意 | 根拠: *"as to what they acquire from the Dedicator after this Dedication is applied"*
- §10.1（T240・T270） | 別の読み: 例の通知の要約（何も留保しない・その権利は与えない）が全文と食い違い、要約が勝つ | 一意 | 根拠: *"This notice summarises; the full text governs."* と *"(Section 6, though Section 2.5(d) covenants not to assert some claims of privacy, publicity, or personality)"*
- §2.1・§10.2 | 別の読み: 米国法では著作権の放棄（abandonment）が一切認められない／あるいは ACD の通知を付さず放置するだけで当然に放棄が成立する | 法の側 | 根拠: 米第 9 巡回区控訴裁判所 *Hampton v. Paramount Pictures Corp.*, 279 F.2d 100 (9th Cir. 1960) 第 20・21 段落（写し `rounds/2026-12-11-us-hampton-v-paramount-1960-9th-cir-abandonment-snapshot.txt`・行き先: jurisdictions の米国の段）は、著作権法上の権利は放棄しうるが、権利を放棄して公衆に複製を許す意図を示す明白な外部的行為（*some overt act indicative of a purpose to surrender the rights and allow the public to copy*）が必要であり、単なる不作為では足りないとする。有利な側: §2.1 の明示的・取消不能な放棄文言を §10.1・§10.2 の通知で公衆に示す行為は、まさにこの overt act の立証根拠となる。逆側: *Hampton* は 1909 年著作権法下の第 9 巡回区判例（連邦最高裁判例ではない）であり、真の権利者による明白な行為の立証が欠ける場合や他巡回区・他法域で放棄が否定される場合に備えて §2.2 のフォールバック許諾および §2.5 の不主張約束が不可欠となる（同写しは WebFetch の 6 段落抜粋であり判決全文のバイトコピーではない・2026-12-20 追記・Gemini）
- §9.1（T242） | 別の読み: 受け手に有利な読みが Work と Result にだけ当たり、派生物に当たらない | 一意 | 根拠: *"As to the Work, anything derived from it, or any Result"*（T376 の前の語）
- §5.4(a)（T243） | 別の読み: 名の権利の除外が、個人の氏名権（人格の側）まで外す | 一意 | 根拠: *"a trademark or a name used as an indication of origin"* —— 出所を示す名に限る
- §7.2(c)（T244・T277） | 別の読み: 法人の献呈者は死なないので当たらない／死後の人格的利益の保護（人格権でない形）を持つ者が縛られない | 一意 | 根拠: *"or any protection of the Dedicator's personal interests as an author, after the Dedicator's death or dissolution"*
- §8.2(c)（T249） | 別の読み: 8.2(c) の語（条件を課す）と 5.1 の語（義務）がずれ、5.1 に反して義務を課した責任が制限の内に入る | 一意 | 根拠: *"for imposing an obligation in breach of Section 5.1"*（T342 の前の語）
- §2.6（T251） | 別の読み: 同意の列に名を示さないことが無く、氏名表示権への同意が列の外 | 一意 | 根拠: *"Examples include omitting the author's name, modification, translation"*（議題 123 で詰めた語・効果は同じ） —— *misstating* は入れない（6.3・5.4(b) の虚偽の表示の除外と張る）
- §7.5（T255） | 別の読み: 約束の目的に 2.5(d) の請求が載る権利が無く、その権利を譲ると約束が切れる | 一意 | 根拠: *"or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches"* —— 時点は譲る時
- §10.2（T256） | 別の読み: 献呈者の授権を受けた者が置いた狭い通知は、献呈者の通知に数えない | 一意 | 根拠: *"a narrower notice that the Dedicator, or another with the Dedicator's authority, placed"*（T365 の前の語）
- §2.5 末文（T259） | 別の読み: 助力の限りの契約を、献呈の後に改めた形で量る（後の改訂で約束を狭められる） | 一意 | 根拠: *"as that contract stood when the Dedicator applied this Dedication"*
- §1.12（T263） | 別の読み: 引用符つきの *"Use"* は定義語で、2.5 の小文字の *use* は別の狭い意味 | 一意 | 根拠: *"In this Dedication, use of the Work or of a Result includes every act that Section 2.2 or 2.3 names."* —— 引用符を外して 1 つの語にした
- §2.3(a)（T274） | 別の読み: 他の装置やソフトとの組み合わせで初めて侵害する請求項が、許諾の外 | 一意 | 根拠: *"alone or combined with material with which it is designed, documented, or reasonably expected to be used"*
- §6.1（T278） | 別の読み: 「献呈者以外の者の権利に影響しない」が、2.5(d) の献呈者を通して持つ者の請求の約束を打ち消す | 一意 | 根拠: *"except as Sections 2.3, 2.5(d), and 7.2 state"*（今の語）
- §9.2（T281） | 別の読み: 最小の改訂が許しを狭め、4.1 の「どの理由でも狭まらない」と張る | 一意 | 根拠: *"but no reformation narrows a permission given to You beyond what that jurisdiction requires"*（T335 の前の語）
- §7.2(b)（T284） | 別の読み: 担保権者が担保を実行して権利を得ても縛られない（7.5 は担保の設定を名指す） | 一意 | 根拠: *"or in whose favour a security interest in it is granted, if that person becomes entitled to enforce it"*
- §2.5・§8.2(c) | 別の読み: 豪州で著作権侵害の提訴予告を受けた場合、§2.5 の不主張約束違反（§8.2(c)）だけで救済が決まり、単なる権利存在の通知も提訴予告に当たる | 法の側 | 根拠: 豪著作権法（Copyright Act 1968 (Cth)）202 条 1〜3 項（写し `rounds/2026-12-13-au-copyright-act-1968-s202-groundless-threats-docx-snapshot.txt`・Compilation No. 65 の `.docx` からスクリプト抽出・行き先: jurisdictions の豪州の段）は、根拠なき著作権侵害提訴の予告を受けた被害者に宣言・差止め・損害賠償を認める一方（1 項）、著作権の存在の単なる通知は予告に当たらないと定める（2 項）。有利な側: §2.5 の *not to assert … against You* は提訴予告にも及ぶと読め、権利や献呈範囲の事実どおりの説明は 202 条 2 項と同様に違反しない。逆側: 202 条は法定の不当警告救済であり、§8.2(c) が責任制限の外に残す献呈約束違反の契約責任とは別個の救済経路であって、202 条 3 項の弁護士免責など固有の要件に服する（同写しは `.docx` からの抽出であり制定法全文のバイトコピーではない・2026-12-20 追記・Gemini）

### 19.21 法の隙の読み 7 回目・読みの回の外・外の材料（議題 113・本文 28）

- §10.2（T338） | 別の読み: 権限の無い者が置いた通知が献呈を救う | 一意 | 根拠: *"that the Dedicator, or another with the Dedicator's authority, placed"*（T365 の前の語）
- §7.2(b)・§7.5（T339） | 別の読み: 特許の譲受人が Patent Claim の数えの外の請求で縛られない | 一意 | 根拠: *"a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches"* —— 両方に同じ句。公開された出願の仮の権利は errata で開示（LH-117）
- §1.11（T340） | 別の読み: 私信で「討議だけ」と言えば外せる | 一意 | 根拠: *"if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only"*
- §2.1・§2.5(a) | 別の読み: EU 貸与権指令の下で、§2.1 の *remuneration* 放棄により著作者・実演家の貸与に係る公正報酬請求権まで完全に消滅する | 法の側 | 根拠: EU 貸与・貸出権指令（Directive 2006/115/EC）5 条 1〜4 項（写し `rounds/2026-12-10-eu-rental-directive-2006-115-art5-unwaivable-remuneration-snapshot.txt`・行き先: jurisdictions の EU の段）は、著作者・実演家が貸与権を譲渡等した後に残る公正な報酬を受ける権利について「著作者または実演家は放棄できない（*cannot be waived*）」と明定し（2 項）、集中管理団体への委託や加盟国による強制集中管理の規律を許容する（3・4 項）。有利な側: §2.1 は *to the fullest extent the law permits* の範囲で働き、放棄できない報酬請求権は §2.5(a) の不主張・不徴収の約束が受け皿となるほか、5 条 1 項は貸与権の譲渡（*transferred or assigned*）を前提とするため ACD の公有献呈・非排他的許諾が同項の要件に当たるか自体は別個の先決問題である。逆側: 5 条 2 項が著作者・実演家による放棄を明文で禁じている以上、§2.1 の *remuneration* 放棄はこの権利を消滅させられず、さらに加盟国が 5 条 4 項に基づき集中管理団体による強制的徴収を定める場合には §2.5(a) の個人約束でも団体の徴収を止められない（同写しは legislation.gov.uk 保持版の WebFetch 逐語片であり EUR-Lex 原典の全文バイトコピーではない・2026-12-21 追記・Gemini）
- §1.12（T341） | 別の読み: 請求項の無い登録意匠が 2.3 の許諾に入らない | 法の側 | 根拠: *"and the design that a registered design protects is its claim"* —— 語の上は一意。登録意匠を特許と同じ枠で扱うことを各法域が受けるかは法の層（行き先: jurisdictions §5 の登録意匠の段）
- §5.1・§8.2(c)（T342） | 別の読み: 義務でない条件・制限なら課せる | 一意 | 根拠: *"a condition, obligation, or restriction that this Dedication does not itself impose"*
- §5.6（T344） | 別の読み: Work と別の素材を一緒に包む手段の回避で放棄が働かない | 一意 | 根拠: *"to the extent the circumvention is done in order to exercise, as to what is the Work, a permission this Dedication gives"*
- §5.4(a)（T345・T348） | 別の読み: 2.5(b) の請求が特許の侵害の除外に入る／指示的な使用をしない義務を課せる | 一意 | 根拠: *"outside what Sections 2.3 and 2.5(b) reach"*・*"or an obligation not to do any of those things"*
- §4.1（T346） | 別の読み: 派生物には条件を課せる | 一意 | 根拠: *"in respect of the Work, anything derived from it, or any Result"*（T376 の前の語 —— 今は *"upon You in respect of Covered Material"* と 1.13 の定義・*or* で並べるので一意は同じ） —— 2.4 と同じ型
- §4.4（T346） | 別の読み: 派生物についての依頼・希望は条件になる | 一意 | 根拠: *"in respect of the Work, anything derived from it, or any Result, however phrased"*（T376 の前の語） —— 4.1 と同じ型
- §4.2（T347） | 別の読み: 条件つきの答えが申込みを終わらせる（反対申込みの型） | 法の側 | 根拠: *"A response that proposes different terms does not end the offer."* —— 申込みの存続を定める。法がこの定めを受けるかは法の層（行き先: jurisdictions §2 の商法 508 条の段）
- §5.4(c)（T349） | 別の読み: 末の句が写しにも掛かり、写しの代金も外れる | 一意 | 根拠: *"for a copy that the Dedicator provides or for a service of the Dedicator, in either case not for permission to use the Work"*
- §8.1（T351） | 別の読み: 法が保守の義務を課す所でも義務が無いと言い張る | 一意 | 根拠: *"To the fullest extent the law permits"*
- §2.7（T353） | 別の読み: 8.2 の責任の制限が分離の列に入らない | 一意 | 根拠: *"withdrawal, disclaimer, limitation, and covenant"*
- §10.4（T354） | 別の読み: 一部の人は示していないとだけ書いて名指しを省く | 一意 | 根拠: *"those persons, and whether any of them is not identified"* —— 名指しを残し、名の無い者の有無を必ず言わせる

### 19.22 門の本文の固定の前の 3 本（議題 115・Claude Duet の材料・本文 28）

- §1.5（T335） | 別の読み: *including* が最後の項（その他の人格的な権利）だけに掛かり、名指した権利の譲れない部分を外す | 一意 | 根拠: *"Moral Rights include a right the law declares inalienable."* —— 独立の文で全体に掛かる
- §2.1（T335） | 別の読み: 共有の持分の例外がパブリックドメインの文には掛からない | 一意 | 根拠: *"Subject to the exception that follows, the Dedicator irrevocably surrenders all Covered Rights, … and places the Work in the public domain"* —— 1 つの前置きが両方の動詞に掛かる
- §2.5(a)（T335） | 別の読み: 使用料の放棄が示す約束の条件になる | 一意 | 根拠: *"The Dedicator nevertheless waives, so far as it can, any right to collect royalties directly from You"* —— 別の文
- §6.1（T335） | 別の読み: 黙示の許諾を外さない句が保全の範囲（例外・消尽）の中の制限に読める | 一意 | 根拠: *"It nevertheless excludes no licence that the law implies"* —— *It* は *This Dedication*
- §9.2（T335） | 別の読み: 狭めない改訂の限りが目的を保つ改訂の中だけに掛かる | 一意 | 根拠: *"Reformation narrows Your permissions only as that jurisdiction requires."*（議題 123 で詰めた語・効果は同じ） —— 独立の文で全ての改訂に掛かる
- §10.1（T335） | 別の読み: 例の通知の商標の文が条件の文の一部に読める | 一意 | 根拠: *"Trademarks, other rights in names, and rights of privacy, publicity, personality, and data protection are not granted"* —— 独立の文
- §2.4（T336） | 別の読み: *that person* の先行詞が供給した者（*whoever*）になる | 一意 | 根拠: *"Each person holds these licences directly from the Dedicator"*
- §2.1・§2.6・§4.2 | 別の読み: ブラジルで複数の寄与者による集合著作物（*obra coletiva*）を氏名省略で頒布すると、著作者名の省略から権利放棄・譲渡が推定される／あるいは編集者の法定記載義務（88 条）を ACD が免除できる | 法の側 | 根拠: ブラジル著作権法（Lei nº 9.610/1998）17 条・52 条・88 条（写し `rounds/2026-12-13-br-lei-9610-art17-52-88-obra-coletiva-snapshot.txt`・行き先: jurisdictions のブラジルの段）。有利な側: 52 条が「著作者・共同著作者の名の省略は匿名や権利譲渡を推定しない」と定める下でも、ACD は §2.1 の明示的な権利放棄・§2.2 の許諾および §2.6 の氏名省略への明示同意に依拠するため、単なる氏名省略の推定に頼らない。また 17 条 2 項は集合著作物全体の財産権を編集者（organizador）に帰属させる。逆側: 17 条 1 項は各参加者の個別寄与を保護し、88 条は集合著作物の公刊時に各複製物へ全参加者一覧等の記載を義務付けており（不記載には引渡しまでの書面通知を要する・88 条但書）、強行的な氏名記載義務や人格権の可処分性は各法域の著作権法が決める（同写しは WebFetch の逐語片でありアクセント復元の照合も未了・全文のバイトコピーではない・2026-12-20 追記・Gemini）
- §7.1（T337） | 別の読み: 依拠が献呈の目的で、目的の法理（UrhG 31 条 5 項の型）が依拠された利用へ範囲を寄せる | 一意 | 根拠: *"The Dedicator intends others to rely on it."*（議題 123 で詰めた語・効果は同じ） —— 目的を言い切る文は 2.2 だけ
- §5.6・§7.2(a)・§7.5 | 別の読み: EU データベース指令の下で、独自データベース権（*sui generis*）が著作権と独立して譲渡された後も §5.6 の不主張約束が当然に譲受人を拘束する／あるいは中身（Work）の権利がデータベース権の変動で損なわれる | 法の側 | 根拠: EU データベース指令（Directive 96/9/EC）7 条 3・4 項（写し `rounds/2026-12-10-eu-db-directive-96-9-art7-adopted-paragraph-4-snapshot.txt`・台帳 LH-110・行き先: jurisdictions の EU の段）は、独自データベース権は譲渡・移転または契約による許諾が可能であり（3 項）、著作権その他の保護適格とは無関係に成立し、かつデータベースの内容に関する既存の権利を害しない（4 項）と定める。有利な側: §1.6 は *database rights* を Covered Rights に明示的に含め、§7.2(a) は献呈後の承継人を拘束し、また 7 条 4 項後段はデータベース権が中身の Work の権利を害さないことを裏付ける（§6.1 と整合）。逆側: 7 条 3 項により独自データベース権は著作権と独立して譲渡できるため、§5.6 の技術的保護手段回避に関する不主張約束や §7.5 の承継人拘束条項がデータベース権の譲受人に物権的に対抗できるか（また第三者が Work を含む新たなデータベースを作成して独立のデータベース権を取得した場合の扱い）は EU 各加盟国の債権・物権法に委ねられる（同写しは legislation.gov.uk 採択版の WebFetch 逐語片であり全文のバイトコピーではない・2026-12-21 追記・Gemini）

### 19.23 同じ効果のまま短くする（議題 116・オーナー 2026-12-14・本文 28）

- §1.2（T355） | 別の読み: 例示が消えて、データや媒体が Work に入るかが分からない | 一意 | 根拠: *"in any medium and form, including each separable part"*（議題 123 で詰めた語・効果は同じ）
- §1.6（T356） | 別の読み: 将来の権利が Covered Rights に入らない | 一意 | 根拠: *"holds or may come to hold"*（T392 の前の語 —— 今は *holds or may later hold*）・*"whether or not presently known or subsisting"*
- §2.3（T358） | 別の読み: 後に得た請求項が許諾の外 | 一意 | 根拠: *"controls when this Dedication is applied or at any later time"*
- §2.3(b)（T369） | 別の読み: *by processing* が *extracted* にも掛かり、手で取り出した特徴が外れる | 一意 | 根拠: *"that is extracted from its content, or that is learned from its content by processing it alone or with other material"* —— 別の節
- §2.5(b)（T359） | 別の読み: 2 つ目の請求の肢に 2.3 の限りが掛からない | 一意 | 根拠: *"and that such an act would infringe as Section 2.3 states"*
- §5.2（T367） | 別の読み: 放棄の主体が献呈そのもの | 一意 | 根拠: *"The Dedicator waives any power under such a law"*
- §5.6（T362） | 別の読み: 回避の放棄が手段を問う | 一意 | 根拠: *"to the extent the circumvention is done in order to exercise"*
- §7.2(b)（T363） | 別の読み: 7.5 の現在形で、7.2(b) の過去の譲渡の時の請求が外れる | 一意 | 根拠: *"a right or claim that Section 7.5 describes"*（T375 の前の語） —— 7.5 の *when it is transferred* は 7.2(b) の譲渡の時に当たる
- §8.2(c)（T368） | 別の読み: 他人に主張させた責任が制限の内に入る | 一意 | 根拠: *"liability for asserting a claim or exercising a right, or, other than as the law requires, authorising or assisting another person to do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6"* —— 行為の列は前のまま。末尾の *in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6* の掛かりについて（2026-12-20 補記・Gemini）: 米国最高裁の *Facebook, Inc. v. Duguid*（2021・列全体修飾準則）は列全体（献呈者自身の主張・行使および授権・助力の双方）へ掛ける読みを支える（有利・写し `rounds/2026-12-13-us-scotus-lockhart-2016-duguid-2021-modifier-canons-snapshot.txt`）。逆側: *Lockhart v. United States*, 577 U.S. 347 (2016) の直前先行詞準則を採れば直前の句のみへ掛かる別解釈が残り、両準則とも文脈依存の推定にとどまる
- §10.2（T365） | 別の読み: 授権を受けた者の置いた通知が条の途中の文に入らない | 一意 | 根拠: *"In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator."*
- §10.4（T366） | 別の読み: 作って提出した者が献呈者にならない | 一意 | 根拠: *"Each person on whose authority, the submitter's own included, a Contribution is submitted"*

### 19.24 開示に回した 3 件を語で閉じる・呼び方（議題 117・本文 28）

- §3.1（T371） | 別の読み: 3.1 は約束でなく、7.4 の受益者が頼れない | 一意 | 根拠: *"and covenants to make none that identifies the Work"*
- §5.6（T371） | 別の読み: 5.6 の不主張は約束でない | 一意 | 根拠: *"The Dedicator covenants not to assert rights in that material"*（議題 123 で詰めた語・効果は同じ）
- §1.12（T373） | 別の読み: *Anyone may apply this Dedication* の *Anyone* に会社が入らない | 一意 | 根拠: *"and so do "anyone", "everyone", "someone", and "whoever""*
- §5.5(b)（T374） | 別の読み: 規約に同意した account からだけ取れる、が取得の手段の限りに入る | 一意 | 根拠: *"except a term limiting only the rate or technical means of obtaining it"*（T383 の前の語） —— 同意は技術の手段でない
- §1.7（T375） | 別の読み: 出願を譲った後の譲受人の登録の請求項が Patent Claim でない | 一意 | 根拠: *"a claim of a patent later granted on an application that the Dedicator owned or controlled at such a time is a Patent Claim"* —— 日本特許法では、特許を受ける権利は特許権と別個に移転でき（33 条 1 項・出願後の承継は届出が効力発生要件、34 条 4 項）、出願段階で許諾された仮通常実施権は設定登録により通常実施権とみなされる（34 条の 3 第 1・2 項・有利、写し `rounds/2026-12-14-jp-tokkyoho-33-34-34-3-65-e-gov-api-v2-snapshot.txt`・LH-117）。逆側（法の層・2026-12-20 補記・Gemini）: 特許を受ける権利が共有の場合は他の共有者の同意なく仮通常実施権を許諾できず（33 条 4 項）、また出願公開後から設定登録前までの実施に対する補償金請求権（65 条 1 項）は「侵害される請求項」に当たらず E106 (ii) として各国の法と errata 開示に残る（同写しは WebFetch の逐語でありバイトコピーではない）
- §7.5・§7.2(b)（T375） | 別の読み: 出願の譲受人は縛られない | 一意 | 根拠: *"an application on which a claim that Section 2.5(b) would reach may be granted"*・*"a right, claim, or application that Section 7.5 describes"* —— 写し `rounds/2026-12-14-jp-tokkyoho-33-34-34-3-65-e-gov-api-v2-snapshot.txt` の特許法 33 条・34 条（出願前後の承継）の下でも、出願譲渡前の献呈者による §7.5 の承継約束と §7.2(b) の譲受人拘束の対象に出願を明示した（有利・LH-117）。逆側: 届出を経た出願譲受人に契約外の承継拘束がどこまで及ぶか、および出願係属中の補償金請求（65 条 1 項）の扱いは各法域の特許法に委ねられる（2026-12-20 補記・Gemini）

### 19.25 構造の書き直し（議題 118・Claude Duet の PR 8884・本文 28）

- §1.13（T376） | 別の読み: 3 つを合わせた物だけが Covered Material | 一意 | 根拠: *"the Work, anything derived from it, or any Result"* —— *or*
- §8.2（T378） | 別の読み: 一般の文が 2.5(a)・7.6・10.4 の約束に掛からない | 一意 | 根拠: *"Section 8.2 does not limit an order to perform a covenant or undertaking in this Dedication."*
- §7.4（T379） | 別の読み: 列に無い約束を頼れない | 一意 | 根拠: *"every covenant and undertaking in this Dedication"*
- §8.1（T381） | 別の読み: 法が保守の義務を課す所でも義務が無いと言い張る | 一意 | 根拠: 2.7 *"to the fullest extent the law permits"* が 8.1 の *disclaimer* に掛かる
- §5.5(b)（T383） | 別の読み: 自動の収集を禁じる規約が 5.1 の外 | 一意 | 根拠: *"except a term limiting only the rate of obtaining it"* —— *technical means* を外し、自動収集を禁じる・条件付ける役務規約をすべて §5.1 へ戻した（LH-126・受け手に有利）。逆側（献呈者に重い・2026-12-20 補記・Gemini）: EU DSM 指令 2019/790 前文 16 がシステム・データベースの安全と完全性の保護手段として挙げる IP アドレス検証や利用者認証（*IP address validation or user authentication*・写し `rounds/2026-12-14-eu-dsm-2019-790-recital-16-as-adopted-snapshot.txt`）も §5.5(b) の例外から外れて §5.1 に戻るため、献呈者の役務は Work の写しの取得に認証を課せない（同写しは WebFetch の 2 つの短い逐語片と要約注であり全文のバイトコピーではない）

### 19.26 2.3(a) の寄与の時点（議題 119・本文 28）

- §2.3（T384） | 別の読み: 寄与が設計上組み合わさる素材として、取り込みの後に育ったプロジェクトまで許諾が届く | 一意 | 根拠: *"Where the Work is a Contribution, the only material in paragraph (a) is the material it was submitted for inclusion in, taken as it stood when the Contribution was first included in it"*（T385 の前の語）

### 19.27 T384 の引き金（議題 121・本文 28）

- §2.3（T385） | 別の読み: 通知で献呈された Work を他人が取り込むと寄与になり、許諾が後から縮む | 一意 | 根拠: *"Where the Dedicator applies this Dedication to the Work only as Section 10.4 states"*

### 19.28 *the Contribution* の先行詞（議題 122・本文 28）

- §2.3（T386） | 別の読み: 同じ献呈者の寄与が 2 つあると時点と提出先が割れる／他人の寄与まで含む | 一意 | 根拠: （T387 より前の語）*"for each of the Dedicator's Contributions"*・*"when that Contribution was first included in it"* —— **2026-12-17: この根拠の前の語は議題 124 の T387 で改まった（今の根拠は 19.29 の T387 の行 —— 組む側を寄与ごとに対にした）**
- §7.2(b)・§7.5 | 別の読み: 日本著作権法の出版権（79・80 条）の設定は準物権的な専有権の「設定」であり、§7.5 の *exclusively license*（契約上の独占的許諾）の語に含まれない | 法の側 | 根拠: 日本著作権法 79 条 1・2 項および 80 条 1〜4 項（写し `rounds/2026-12-10-jp-chosakukenho-79-80-shuppanken-e-gov-api-v2-snapshot.txt`・e-Gov 法令 API v2 取得・行き先: jurisdictions の日本の段）は、複製権等保有者が出版行為または電磁的記録を用いた公衆送信行為を引き受ける者に対し「出版権を設定」でき（79 条 1 項）、出版権者は原作のまま印刷・電磁的複製および公衆送信を行う権利を「専有」する（80 条 1 項）と定める。有利な側: §7.2(b) は Covered Rights を行使し得る排他的ライセンシーを承継人として拘束し、§7.5 も本献呈に服させない譲渡・排他的許諾を禁じており、機能的には出版権者も規制趣旨の射程内にある。逆側: 日本法上、出版権（79・80 条）や特許の専用実施権は契約上の独占的利用許諾（*exclusively license*）とは区別された法定の準物権的「設定」行為であるため、§7.5 の文言が出版権設定まで捕捉するか（また先行する ACD 非排他的許諾が後行の登録出版権者に対抗できるか・63 条の 2 参照）は日本法解釈の論点として残る（同写しは WebFetch 経由の 8 片であり全文のバイトコピーではない・2026-12-21 追記・Gemini）

### 19.29 組む側の対（議題 124・本文 28）

- §2.3（T387） | 別の読み: 寄与 P の中身を後の寄与 Q の時点の相手（他人の F を含む）と組む／献呈者の寄与どうしの組み合わせを外す | 一意 | 根拠: *"with which subject matter in each of the Dedicator's Contributions is combined"*・(a) の *"alone"*

### 19.30 許諾の下で持つ権利（議題 126・本文 26cfb7）

- §2.2（T425） | 別の読み: *the licence* が上流の許諾を指す／時点の主語が *a Covered Right*（目的語の権利が自分に届くことは無いので意味を成さない）／時点の主語が同じ文の上流の *a licence*（時点が上流の許諾の届いた時へ動き、背く害が戻る —— *when Section 2.2 first reaches* と条で名指して外した・ドシエ）／各時点で測り許諾が縮む／許諾は Covered Right でなく何も与えない | 一意 | 根拠: *"the licence in Section 2.2 reaches only what, when Section 2.2 first reaches that right"*・*"As to a Covered Right the Dedicator has under a licence"*
- §2.1（T425） | 別の読み: 放棄が被許諾者自身の許諾を失わせる | 一意 | 根拠: *"Neither reaches a right the Dedicator has under a licence"*

### 19.31 Codex と Muse の詰め（議題 123・T388〜T427・本文 26cfb7）

- §3.2（T404） | 別の読み: *regardless of human direction, review or editing* が *makes no representation* に掛かり、人の手の入った部分にまで表明しない範囲が広がる／*within its scope* の *its* が *the Work* を指す | 一意 | 根拠: *"any part of the Work generated by an automated system, regardless of human direction, review or editing"*（句は直前の *generated* を限り、どちらに掛けても表明しないのは自動生成の部分に限る）・*"This Dedication applies to every right within its scope"*（*its* は文の主語 *This Dedication*）。英国法との対応（2026-12-20 補記・Gemini）: 英 CDPA 1988 年法 178 条は *computer-generated* を「人間の著作者がいない状況でコンピュータにより生成された作品」と定義する（写し `rounds/2026-12-13-uk-cdpa-1988-s178-computer-generated-employment-snapshot.txt`・9 条 3 項は `rounds/2026-11-20-cdpa-1988-s9-s78-s79-s81-s84-s94-legislation-gov-uk-snapshot.txt`）。有利な側: §3.2 は人の指示・確認・編集の有無を問わず自動システム生成部分を射程に含めるため、人間の著作者の有無という法域固有の境界に依存せず献呈が機能する。逆側（法の層）: 人間の著作者がいるかは事実問題であり、§1.4 がシステム運用者へ許諾を与えることも §3.2 も、9 条 3 項の「必要な手配をした者」が誰かや著作権の成否自体は決めない（同写しは WebFetch の逐語片でありバイトコピーではない）
- §6.3（T410） | 別の読み: 詰めの *exclude* を「禁じる」と読み、偽の表示をしないことが受け手の条件になる（ドシエ —— その語は採らず *do not reach* に戻した） | 一意 | 根拠: *"Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation"*（届かないと言うだけで、受け手に何も課さない）
- §10.5（T421） | 別の読み: *regardless of case* が識別子の肢だけに掛かる（名の肢は大小を区別する） | 一意 | 根拠: *"in either case regardless of case"*（*in either case* が名と識別子の両方を受ける・1.4 の T50・Hermes issue 9017）
- §10.6（T424） | 別の読み: *from its holder* の *its* が *this text* を指す | 一意 | 根拠: *"the last assignee of that role from its holder"*（*its* は直前の *that role*。同じ文の *its name and identifier* の *its* は *this text* で、main の *by its holder*（T424 の前の語） と同じ 2 つの先行詞の形）
- §1.1（T426） | 別の読み: *this document's* が区切り線の上の説明や付録まで含み、それらが Dedication の条になる | 一意 | 根拠: *"means this document's Sections 1 to 10."*（名指すのは Sections 1 to 10 だけで、文書の他の部分は入らない）
- §4.3（T427） | 別の読み: *permits no person to impose* が、5 の禁じないものまで含め、誰かが何かを課すことを一切禁じる | 一意 | 根拠: *"permits no person to impose what Section 5 forbids that person to impose"*（目的語の *what Section 5 forbids* が範囲を限る。4.3 は許しを与えないと言うだけで、禁止を足さない）

### 19.32 2.2 末の時点（議題 130・T443・本文 26cfb7）

- §2.2（T443） | 別の読み: 時を並べた *or* を「どの時点でも許諾できるもの」（積）と読む（全称の語 *at every time* が無いので立たない —— 統合の反例・同じ組み立ての 1.7 も和で読まれてきた）／後の時点で許諾できるようになったものが、最初から届いていたと読む（遡及 —— 語は何に届くかを定め、いつから届くかを定めない。同じ構造の 1.7 と共有する既存の割れで、開示に残す —— ドシエ）／後の義務で届く範囲が縮む（最初の時点で許諾できたものは残るので立たない —— T425 の塞ぎは保たれる） | 一意（遡及の点は開示） | 根拠: *"when Section 2.2 first reaches that right or at any later time, the Dedicator may grant"*。独法での一次法源（2026-12-19 補記・Gemini・LH-136）: `rounds/2026-12-18-de-bgb-184-urhg-35-consent-retroactivity-snapshot.txt` —— 排他的利用権者による再許諾には原則として著作者の同意を要する（UrhG 35 条 1 項 1 文・例外は著作者の利益管理目的のみの 2 文）が、事後の追認（*Genehmigung*）は別段の定めがない限り法律行為の時点へ遡及する（BGB 184 条 1 項・有利）。逆側: 追認前に追認者・強制執行・倒産管財人が行った処分は遡及効で無効とならず（BGB 184 条 2 項）、遡及の有無と限界は各国の法に委ねられる（同写しは WebFetch の逐語の片でありバイトコピーではない）

