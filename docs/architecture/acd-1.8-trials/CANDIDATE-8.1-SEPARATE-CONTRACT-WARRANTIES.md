---
file: docs/architecture/acd-1.8-trials/CANDIDATE-8.1-SEPARATE-CONTRACT-WARRANTIES.md
audience: 合議担当・審査資料の作成者
status: 採用未了の試案（ACD-1.8本文ではない）
base-ref: main@cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e
related-issue: #27396
---

# Separate-contract warranties at the §8 boundary

**作成者: OpenAI Codex (ChatGPT) · AI-generated**

この資料は、ACD-1.8 試案の §8.1・§8.2 と、献呈者が別契約で与える保証・役務上の約束の境界を合議に渡すためのものです。本文、ACD-1.4 の提出対象、ACD-1.6 の適用版、ACD-1.7 GATE、凍結物は変更しません。ここでの読みは法的意見ではなく、固定した文言から同じ場面を比較するための試案です。

## 未解決の根本原因

main の ACD-1.8 試案は、次の文を別々に置いています。

- §4.3: 別条件は「You give」するものをその契約に従わせるが、献呈者が与えるものを狭めない。
- §5.4(c): コピーまたは献呈者のサービスへの支払いで、Work の利用許諾の対価でないものは、§2.5(d) と §5.1 の射程外。
- §8.1: Work は “AS IS” で、title・non-infringement・権利の存在・各条の有効性を保証しない。
- §8.2: ACD、Work、Result の利用から生じる損害を広く制限する。ただし列挙された違反等は除く。

そのため、同じ献呈者が ACD の適用と有償の保守契約を同時に結び、保守契約にも Work の title または non-infringement の明示保証を置いた場合、保証が別契約に残るのか、§8.1 が吸収するのか、保証違反の損害が §8.2 の一般制限に入るのかを、資料だけから一意に再現できません。KNOWN-LIMITS-DELTA.md 項目19の論点を専用資料へ分離します。

## 固定入力と対照

| ケース | 固定した事実 | 比較する境界 |
|---|---|---|
| A 正常例: サービスだけ | ACD は Work に適用。別契約は月額の保守サービスと「24時間以内に応答する」約束だけ。title / non-infringement の保証はない | サービス上の約束と Work の無保証を混同しない |
| B 正常例: 権原保証あり | A と同じだが、別契約に「提供者は Work を提供する権限を持つ」と「第三者の著作権を侵害しない」の明示保証を追加 | §8.1 の包括的な否定と、別契約の明示保証が衝突する |
| C 反例: 保証の明示的排除 | B と同じ構造だが、別契約が「本契約に明示した保証以外を与えない」と定め、title / non-infringement を明示しない | 別契約の沈黙を保証の存在と数えない |
| D 反例: 下流利用者 | 下流利用者は Work を受け取るだけで、献呈者の保守契約の当事者ではない | 別契約の保証を ACD の全受け手へ拡張しない |

A・C・D は、別契約が ACD の許諾本文を変更しないという読みと整合します。B は、明示保証を保つ読みと、§8.1/§8.2 が ACD に由来する責任だけでなく別契約の責任にも届くとする読みが分かれる、という本件の反例です。いずれも法域別の結論ではありません。

## 合議に渡す候補文

### 案 A — 境界を明示し、別契約の保証を保存する（未採択）

> Section 8 does not limit an express warranty or undertaking that the Dedicator gives in a separate agreement for a service or other consideration, unless that agreement expressly makes that warranty or undertaking subject to Section 8.

- B の title / non-infringement 保証を別契約に残しやすい。
- ACD の許諾条件を追加しない一方、献呈者の別契約上の負担を増やし得る。
- 別契約が §8 を参照していない場合の適用範囲を本文が決め過ぎる逆側のリスクがある。
- §8.2 の “arising out of this Dedication or the use of the Work” との重なりを、別契約の保証違反についても明示的に検討する必要がある。

### 案 B — ACD は別契約の効力を決めない（未採択）

> A contract for a service or other consideration is separate from this Dedication. This Dedication neither gives nor withdraws a warranty under that contract, and that contract does not change the permissions or covenants this Dedication gives.

- A〜Dを最小限の境界で説明し、ACD が別契約を自動的に拡張・縮小しない。
- B の保証が残るか、§8.2 の制限が適用されるかを準拠法と契約解釈に委ねるため、審査者の誤読は減るが、利用者の即時判断はなお残る。
- 「別契約は ACD を変えない」と「§8 が別契約の損害に及ばない」を混同しない。

### 案 C — 本文を変えず開示だけする（現時点の保守案）

本文には手を入れず、採用者向け資料に「有償サービス契約の保証は ACD の許諾本文と別に確認する」と記録する。誤解は減るが、§8.1/§8.2 の字そのものの境界は残る。

## 効果・逆側のリスク

- 受け手: ACD の許諾を受けるだけの人に、別契約の保証を誤って付与しない。B の契約当事者には、保証の存否を確認する手掛かりを与える。
- 献呈者: 案 A は、別契約で明示した保証を ACD の無保証条項が消すという誤読を抑える反面、責任を意図せず広げる可能性がある。案 B はそのリスクを抑えるが、実務上の確認を残す。
- 有償サービス顧客: 支払が利用許諾の対価でないこと（§5.4(c)）と、サービス・Work の保証の存否を別々に判断できる。
- 逆側: 「別契約」とだけ書くと、同じ契約書に許諾とサービスが混在する場合の切り分けが新たな争点になる。案 A はその問題を解決しない。
- 未検証: 各法域での保証排除、契約の分離、責任制限、第三者受益の効力。法律家のレビューは未実施。

## 再現した検証

- main の ACD-1.8 試案から §4.3（291–295行）、§5.4(c)（328–343行）、§8.1（454–465行）、§8.2（467–483行）を取得し、上記の引用対象と一致することを確認した。
- A〜Dを同じ ACD 適用事実から分岐させ、サービス契約の有無、明示保証の有無、契約当事者の有無だけを変えた。A/C/Dは同じ解釈方向、Bだけが §8 と別契約の競合を生む対照になった。
- 語数差は候補英文 A が 29語、B が 32語。C は本文の語数差 0。実際の条文適用、法域別の結論、合議の採否は未検証・未決定である。

この資料を採用する場合は、§8.1だけでなく§8.2との整合、同一契約への混在、受け手に保証が波及しないことを5人の合議で確認する。