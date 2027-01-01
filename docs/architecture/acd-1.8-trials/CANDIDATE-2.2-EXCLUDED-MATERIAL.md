# Candidate — §2.2 の到達外素材を識別する開示

作成者: OpenAI Codex (ChatGPT) · AI-generated
状態: **未採用の試案**。ACD-1.8 の本文、ACD-1.4 の提出対象、凍結値、正式な版指定を変更しない。

## 目的

ACD-1.8 §2.2 は、Dedicator が他人への義務違反や支払なしに許諾できる範囲へ到達を制限する。これは権利を持たない人が権利を作り出さないために必要な上限である。一方、Work に複数の素材を含めた場合、受け手がどの素材・どの権利がその上限の外にあるかを、本文だけから再現できるとは限らない。

この資料の目的は、次の二つを混同しないことにある。

1. **権利が到達しない**: Dedicator は上流の非再許諾ライセンスだけを持つため、§2.2 がその Covered Right へ到達しない。
2. **事実が不足している**: その素材に関する契約・権原を確認できず、到達するかをまだ判定できない。

どちらも、ACD が権利を無条件に除外した、または受け手が必ず侵害する、という結論ではない。

## 固定した条文上の根拠

- §2.2: `the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person` の範囲だけへ到達する。
- §2.5(a): 管理団体へ委ねた organisation・material・rights の識別を扱う。§2.2 の上限で到達しない素材全般の目録ではない。
- §10.4: Contribution に含めない素材や一部の人に関する除外表示を扱う。上流ライセンスのために §2.2 が到達しないという別の原因を置き換えない。

## 再現可能な最小例

| ケース | 素材 A | 素材 B | §2.2 の読み | 受け手が確認すべきこと |
| --- | --- | --- | --- | --- |
| 正常 | Dedicator が直接保有 | なし | A の Covered Right は到達し得る | A の権利と適用範囲 |
| 境界 | 直接保有 | 非再許諾ライセンスのみ | A は到達し得るが、B の当該権利は到達しない | B の上流条件と権利の対応 |
| 混在 | 同じ Work・同じ配布物 | B を同梱 | 配布物全体が自動的に同じ範囲になるとは限らない | A/B の素材境界、各権利、利用行為 |
| 不明 | 契約資料なし | 契約資料なし | 到達の有無を判定できない | 不明を「到達外」と断定しない |

### 追試の入力事実

- A は Dedicator が単独で保有し、第三者への無償許諾を妨げる義務がない。
- B は上流の提供者から受けたライセンスで利用できるが、再許諾には同意または追加支払が必要である。
- Dedicator は A と B を一つの Work として配布する。
- 受け手は、B の上流条件を示す通知を受け取った場合と、受け取らなかった場合を別々に読む。

この入力で、B の上流条件が存在することと、ACD が B の権利を受け手へ与えることは同じではない。通知がない場合も、B が ACD の対象になることの証明にはならない。

## 開示資料に置く英文候補（本文ではない）

> Section 2.2 reaches only rights that the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person. If material included in the Work is subject to a known upstream limit of that kind, an adopter may identify the affected material and describe the limit, subject to any duty of confidence. The absence of that description does not by itself prove that the right is reached or not reached.

この候補は、(a) §2.2 の上限、(b) 既知の事実を説明する任意の開示、(c) 開示がないことから法的結論を導けないこと、を分ける。`may` を `must` に変えると、上流契約の守秘と小規模配布者の監査負担を新たな義務として生むため、本文へ入れる場合は別の合議が必要である。

## 本文修正文を直ちに採らない理由

次の短い本文案は考えられるが、この資料では採用しない。

> The Dedicator will identify every material in the Work to which Section 2.2 does not reach.

この案は「every」の範囲、知っているかどうか、守秘義務がある場合、混在素材をどの粒度で分けるかを追加で定めないまま、Dedicator に実質的な調査・開示義務を課す。§2.2 の到達範囲を明確にする代わりに、OSD 7 の受け手への権利と、上流契約の履行負担を別の争点にするため、採否は本文を変更する合議へ回す。

## 影響と限界

- **受け手:** A と B を同一配布物から機械的に同じ許諾範囲とみなさず、素材単位の事実を確認できる。
- **Dedicator:** 自分が持たない権利を与えたと断定されず、開示可能な範囲で限界を説明できる。
- **上流権利者:** 守秘契約の内容を公開する義務が当然に生じるわけではない。
- **審査者:** §2.2 の法的上限と、資料不足による未判定を別のケースとして追試できる。
- **限界:** この資料は個別法域での権原、契約解釈、侵害成立を判断しない。OSI の承認や法的有効性も保証しない。

## 合議へ渡す問い

1. 開示は本文上の義務にするか、採用ガイド・提出資料上の任意の事実記録に留めるか。
2. 義務にする場合、known / reasonably discoverable / all のどの範囲を採るか。
3. 上流の守秘義務があるとき、受け手へ伝える最小の粒度をどう定めるか。
4. A/B のような混在素材を、ファイル・部分・権利・利用行為のどの単位で識別するか。

## 対象外

- `LICENSES/ACD-1.4.txt`（提出対象）
- `LICENSES/FROZEN.md` と FREEZE-DATA
- `SUBMISSION-TARGET`、適用版、ACD-1.7 の固定門
- OSI への申請・外部連絡・main への直接 push