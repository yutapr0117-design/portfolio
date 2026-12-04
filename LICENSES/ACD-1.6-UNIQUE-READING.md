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
- §2.3 末文（T175） | 別の読み: *"first included in it"* の取り込みは、提出先の素材への取り込みでなく、作業中の branch への取り込みでも足りる | 一意 | 根拠: *"the material it was submitted for inclusion in"* は 1.11 が名指す提出先（Dedicator・repository・forum で、*"offers the Work with a notice of this Dedication"* もの）の素材で、取り込みはその素材への取り込みを言う。逆側: repository の既定の branch と公開した版がずれる運用では、どちらを「その素材」と読むかが割れうる
- §7.2(b)（T185） | 別の読み: *"is or becomes entitled to enforce it, or to recover for its infringement, against others"* の *it* が、Covered Right か Patent Claim でなく、排他的な許諾そのものを指す | 一意 | 根拠: 先行する名詞は *"a Covered Right, or a Patent Claim that Section 2.3 reaches"* で、*enforce* と *infringement* の目的語になれるのは権利か請求項だけ（許諾は侵害されない）
- §7.2(b)（T185） | 別の読み: 行使の資格を判定する時点 —— 許諾の時に行使できない者は、後から資格を得ても縛られない | 試作 T185 で入った | 根拠: *"is or becomes entitled"* が資格を得た時から縛る（ドシエの反例を閉じた語）。逆側: 資格を得る前の行為は約束違反にならない —— その間は受け手を訴える資格も無いので害は生じない
- §7.2(b)（T185） | 別の読み: 行使できるかは当事者適格の法で決まるので、同じ排他的ライセンシーが国によって縛られたり縛られなかったりする | 法の側 | 根拠: 採掘の材料（readings-8 §1.526・jurisdictions）—— 英国 CDPA s.101 は書面の排他的ライセンシーに訴える権利を与え、日本の著作権法 112 条 1 項は差止めの請求者に独占的ライセンシーを挙げない（賠償は判例の問い・確かめていない）。受け手の守りは、どの国でも「受け手を訴えられる者は縛られる」で揃う

### 19.2 §2.5(c)・§5.4(b)・§6.4（束 2・議題 79・2026-12-04・本文 28）

- §2.5(c)（T177） | 別の読み: 7.2(c) が 2.5(c) について縛る死後の行使者ほかは、自分が別に持つ人格権（共著者でもある相続人）まで *"any Moral Rights in the Work"* で縛られる | 法の側 | 根拠: 1.4 §12.2・§12.4 にも在った読み（ドシエ）。1.3 末文（承継しても Dedicator から得たのでないものについて Dedicator にならない）は逆の向きに働くが、7.2 は Dedication の全体で縛るので割れは残る。相続人を約束で縛れる範囲は法域が決める（jurisdictions）
- §2.5(c)（T177） | 別の読み: *"not to assert or exercise against You … any Moral Rights in the Work"* は、Dedicator が著作者の代理として行使する場面を外す | 一意 | 根拠: 2.5(c) は持ち主を限らないので、Dedicator が自分で行使するのが誰の人格権でも約束に当たる（1.4 §12.2 と同じ）。授権・助力しない肢は 2.5 の頭の語
- §5.4(b)（T186） | 別の読み: 義務の肢の *"a false representation that Section 6.3 describes"* が、名を使わない義務や真実の帰属を述べる義務まで含む | 試作 T186 で入った | 根拠: 6.3 が述べるのは Dedicator が書いた・推した・承認した・後援した・関係すると装う虚偽の表示で、名の使用そのもの（6.2 の nominative reference）でも真実の帰属でもない —— *false* を残したので中身だけを受ける読みは立たない（機械層の測り）。逆側: 請求の肢は虚偽の言明一般（モデル出力の名誉毀損まで・1.5 の冊の §5.4(b) の行）を残し、義務の肢は 6.3 の型だけ —— 利用規約の「私たちについて虚偽を言うな」は 5.1 を破るが、名誉毀損の請求そのものは残る（ドシエ）
- §5.4(b)（T186） | 別の読み: 4.3 は Section 5 が禁じるものを課すことを許さないので、5.4(b) で外した義務も 4.3 の下では課せない | 一意 | 根拠: 5.4 の柱書が *"Sections 2.5(d) and 5.1 do not reach"* と言い、5.4(b) の義務は 5.1 が禁じるものの外にあるので、4.3 の下でも課せる
- §6.4 第 2 文（T173） | 別の読み: *"in the Dedicator's capacity as a Dedicator"* により、Dedicator が別の立場（親として）で同意を与えたことを、ACD の通知が示すと読む | 一意 | 根拠: 句は Dedicator としての立場で与えないことだけを言い、別の立場の同意を与えたとは言わない。第 1 文 *"grants no permission under the law of data protection"* と 4.2（通知は条件でない）が、通知を同意の根拠にする読みを閉じる（ドシエ）

### 19.3 §2.1 第 3 文（束 3 第 1 部・議題 85・2026-12-04・本文 28）

- §2.1 第 3 文（T174） | 別の読み: *"whether it arose before or after this Dedication was applied"* が、法が事前の放棄を許さない報酬の権利（UrhG 63a 条・CDPA s.93B ほか）まで放棄すると主張する | 一意 | 根拠: 第 2 文 *"waives any Covered Right that the law permits to be waived"* と 2.7 の「法の許す限り」が放棄の範囲を法の許す所に限り、第 3 文はその放棄と放棄の中身（補償の権利）の時点を言うだけ。法が許さない報酬は放棄されない（束 L の台帳の「残る（語で閉じない）」の行）
- §2.1 第 3 文（T174） | 別の読み: 適用の前の使用について既に判決や合意で確定した請求まで消える | 法の側 | 根拠: 語は「生じた」権利を含むと言い、確定した債権（判決・和解）を一方的な放棄で手放せるかは法域が決める。献呈者が手放したくなければ、適用の前に処理するか、適用しない（一覧の 1.6-6 の逆側・jurisdictions）

