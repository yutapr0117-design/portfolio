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
