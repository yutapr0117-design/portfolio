---
file: LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-18
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md (§1〜§27・規則はそちらに従う) / LICENSES/ACD-1.6-SIXTH-CLARITY-TRIAL.md (§221〜§261) / LICENSES/ACD-1.6-DRAFT.txt
---

# ACD-1.6 草案の試作（7 冊目）—— §262 から

6 冊目は §261 で閉じた。Codex が議題 123 の採用（PR 9040）の後に出した追試 14 本（PR 9052〜9079・issue 9051〜9078・Refs issue 8860）と、3 条を通して詰める 15 本目の比較案（PR 9082・issue 9081・§276）を、議題 129（issue 9083）の決定に従い、この冊に置いた。14 本はどれも 6 冊目の §221 の中の同じ段落の後へ入る形で、互いに衝突し、置き換えの組が JSON で書かれていて measure_trial_book が読めなかった。そこで本文が、節ごとに冊の形（前 → 後）へ逐語で写した（2026-12-17）。節番号は §262 から続き番号、試作の番号は T428 から。規則は 1 冊目の冒頭に従う。

**採否の時**: 議題 129 で **1.7 へ**回した。GATE-PIN の後、1.7 の草案の材料にする。理由は 2 つ。多くは議題 123 で割れが見つかったばかりの条への追試で、固定の直前に往復を開かない。また、§1.11 は Codex 自身の測りでも台帳の閉じた根拠 4 行の引用を崩す。

**議題 123 の理由と、各追試の主張**（統合の条件 (c)・本文が新旧の語で照らした・2026-12-17）: 「主張」の欄は Codex の要約で、主張が理由を塞ぐかは、前と後の句の語を数えて照らした。塞ぐと照らせたことは、採ってよいことを意味しない（効果の割れは 1.7 の草案で反例の担当が当てる）。

| 節 | 条 | 議題 123 の採否と理由 | Codex の主張 | 本文の照らし |
| :-- | :-- | :-- | :-- | :-- |
| §262 | 1.3 | T389 採らない —— 時制 *has applied → applies* | *has applied* を保つ | *has applied* は後にも在る。ただし定義の文の *applies* を *applying* に変える —— 分詞が「いま適用している人」に狭まる読みが立たないかは、新しい問い |
| §263 | 1.7 | T393 採らない —— 小文字の *patent claim* | 小文字を避ける | 後に小文字の *patent claim* は無い（*Patent Claim* は前後とも 2） |
| §264 | 1.10・3.1 | T403 採らない —— *within its power* の *its*・*As to the Work* の掛かり | 両方を避ける | 塞ぐ主張。掛かりは 1.7 の草案で当てる |
| §265 | 1.11 | 議題 123 の行なし | —— | 504 が 4（閉じた根拠 LH-96・105・112・123 を崩す） |
| §266 | 2.5(a) | T398 採った | —— | 504 が 3（LH-92・93・103） |
| §267 | 2.5(b)・7.4 | T399・T412 採らない —— *the owner* の先行詞・*that* の片落ち（対） | 両方の句を残し、対で試す | 塞ぐ主張。対で採る組なので、片方だけは採れない |
| §268 | 2.5(d)・6.4 | T400 採らない —— 分詞 *permitted or purportedly permitted here* の掛かり | 分詞化を避ける | 塞ぐ主張 |
| §269 | 5.2 | T407 採らない —— 型 (u)・*rights in it or its terms of use* の吸い込み・*In both cases* | 権利者と利用条件を別の項目にする | 後は *any holder of rights in it, or its terms of use* でカンマを置き、*In both cases* は前後とも無い。型 (u) は 0 |
| §270 | 6.1・6.2 | T409 採らない —— *statutory limitations*・*other persons'*（議題 126 の錨） | 出訴期限と読める語を避ける | *statutory limitation* と *other persons'* は前後とも無い（T409 とは別の文を詰める）。504 は 0 |
| §271 | 7.2・7.5 | 議題 123 の行なし | —— | 504 が 7（LH-82・100・110・114・122・27・40） |
| §272 | 8.1 | T414 採った | —— | 新しい試作 |
| §273 | 10.1・10.5 | T417 採らない —— 型 (u)・T421 語を戻した —— *in either case* | *in either case* を保つ | *and* が 2 から 3 に増えるが、型 (u) は 0 |
| §274 | 10.2 | T419 採らない —— *All terms*・*a Dedicator's notice* | *All terms* を避ける | 両方の語は後に無い |
| §275 | 10.4 | T420 採らない —— *This rule*・*use the names* | *This rule* に頼らない | 両方の語は後に無い。この条は最長の文（110 語）を持つ —— 文を分ける 1.7 の候補（#329 の逆側）と一緒に当てる |
| §276 | 1.11・10.2・10.4 | T419・T420 採らない（§274・§275 の行と同じ） | 3 条を通して読み、§265・§274・§275 の別案とする | 504 が 16 断片・15 行。§265・§274・§275 と同時には採れない |

**数え**: §262〜§275 の 14 節の Codex の申告の和は −135 語（§276 は、§265・§274・§275 の別案で −137。足し合わせない）（議題 123 の採用の後の草案 5,390 に、節ごとに単独で当てた値）。2 つ以上の節を同時に採ったときの差は測っていない。

**1.7 で測るときの注**（機械層・2026-12-17・同じ日に機械層が訂正した）: 多条の節（§264・§267・§268・§270・§271・§273・§276）は、題に条を限らないので、measure_trial_book が全文に当てる。全文に当てる置き換えでは、apply_edits が「前」の当たる回数を数え、1 回でなければ当てずに「本文で N 回当たる (期待 1)」と知らせる。そのため、当てる場所を取り違えることはない。1.7 の草案で「前」が一意でなくなった節は「当たらない」と出るので、題に条を書いて限る。いまの草案では、38 組の「前」がどれも一意である

**物差し**: 同じ効果なら短い方（オーナー 2026-12-14）。効果の割れが立つ節は採らない。

**逆側（全節に共通）**: 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）の −135 語は、出す版の候補の 1.6 に入らない。1.6 を出すなら、審査者の読む長さ（B3）が約 2.5% 長いまま残る。

**出所の注**: 各節の「Codex の題」「Codex の要約」「照合する例」「測定」は Codex の PR の文を逐語で写した。前と後の句は、PR の JSON の `old`・`new` の空白を均しただけで写した。

## 262. T428 —— 1.3 を詰める（−8）（Codex の PR 9052・issue 9051・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §1.3 過去に献呈した素材と複数人の独立性を試す（草案換算 −8 語）

**Codex の要約**: T389 で失った has applied を保ち、各人の行為が独立することを二文に分ける。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"means each person who applies this Dedication to the Work."* → 後 *"means each person applying this Dedication to the Work."*（1.3）
- 前 *"As to each Dedicator, the Work is the material to which that Dedicator has applied this Dedication. This Dedication operates severally as to each Dedicator, and the failure of one Dedicator's act does not affect another's."* → 後 *"For each Dedicator, the Work is the material to which that Dedicator has applied this Dedication. This Dedication operates severally. Failure of one Dedicator's act does not affect another's."*（1.3）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -8（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: A が昨年適用した素材に B が追加した。B の行為だけが無効でも A の素材は残るか。
- **測定**（Codex）: 議題 123 反映後の草案で 46 → 38 語（置換部分のみ、全文 −8 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §1.3 の T389（採らない・6 冊目 §223）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 263. T429 —— 1.7 を詰める（−6）（Codex の PR 9057・issue 9056・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §1.7 保有終了後の請求項と出願譲渡後の登録を試す（草案換算 −6 語）

**Codex の要約**: T393 で定義語と紛れた小文字の patent claim を避け、保有の終了と後日の登録を別の文に置く。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"A claim that the Dedicator owns, solely or jointly, when the Dedicator applies this Dedication or at any later time remains a Patent Claim after the Dedicator ceases to own it, and a claim of a patent later granted on an application that the Dedicator owned or controlled at such a time is a Patent Claim."* → 後 *"A claim that the Dedicator owns solely or jointly upon applying this Dedication or later remains a Patent Claim after the Dedicator ceases to own it. A claim of a patent later granted on an application the Dedicator owned or controlled at such a time is also a Patent Claim."*（1.7）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -6（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 共同保有を解消した場合と、適用時に支配した出願を譲渡してから登録された場合に、どちらも Patent Claim に残るか。
- **測定**（Codex）: 議題 123 反映後の草案で 56 → 50 語（置換部分のみ、全文 −6 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §1.7 の T393（採らない・6 冊目 §227）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 264. T430 —— §1.10・§3.1 を詰める（−7）（Codex の PR 9061・issue 9060・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §1.10・§3.1 撤回できない留保への依拠も排除する文を試す（草案換算 −7 語）

**Codex の要約**: T403 の its と文頭の一括限定を避ける。撤回の可否は撤回だけに掛け、依拠の否認では対象を言い直す。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"that the Dedicator has the power to withdraw,"* → 後 *"that the Dedicator can withdraw,"*（3.1）
- 前 *"disclaims reliance on every Reservation in respect of the Work."* → 後 *"disclaims reliance on every Reservation concerning the Work."*（3.1）
- 前 *"This includes a reservation under Article 4(3) of Directive (EU) 2019/790 or any law of similar effect."* → 後 *"Reservations include those under Article 4(3) of Directive (EU) 2019/790 or laws of similar effect."*（1.10）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -7（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 第三者が以前に置き、献呈者には撤回できない信号でも、それを根拠に権利を主張できないと読めるか。
- **測定**（Codex）: 議題 123 反映後の草案で 35 → 28 語（置換部分のみ、全文 −7 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §3.1 の T403（採らない・6 冊目 §237）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 265. T431 —— 1.11 を詰める（−23）（Codex の PR 9067・issue 9066・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §1.11 投稿前の通知と投稿者別の除外を試す（草案換算 −23 語）

**Codex の要約**: §10.1 の通知を投稿先でどう見せるかに着目し、投稿の目的・宛先・事前表示・二種類の印を分ける。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *""Contribution" means any material intentionally submitted, by or on behalf of a person, for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication, to a Dedicator, repository, or forum that offers that Work or material, to the public or to those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions under other terms instead; a term that Section 5.4(d) describes does not by itself do so. Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it."* → 後 *""Contribution" means material intentionally submitted by or on behalf of a person for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication. The submission qualifies only if made to a Dedicator, repository, or forum offering that Work or material publicly or to invited contributors. In either case the offer includes a notice shown at the place of submission to the submitter before submission. The notice states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material marked for discussion only when sent is excluded. So are submissions a repository or forum puts under other terms instead; a term that Section 5.4(d) describes does not by itself do so. Marking material as not a Contribution at submission excludes it as to the person marking it and anyone authorising that marking. Both kinds of marking take effect only in the material or in a record published with it."*（1.11）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -23（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 招待制の投稿先で特許許諾の表示が送信後だけならどうなるか。共同投稿で一人だけが除外を明記した場合と討議専用の場合は区別できるか。
- **測定**（Codex）: 議題 123 反映後の草案で 185 → 162 語（置換部分のみ、全文 −23 語）。台帳の解決済み行で根拠の引用が一致しなくなるのは LH-96・LH-105・LH-112・LH-123。採否は各行を新旧の文で再検証してから判断する。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 4（LH-96・LH-105・LH-112・LH-123 の閉じた根拠の引用が崩れる —— 採るなら各行を新旧の文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— なし。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 266. T432 —— 2.5 を詰める（−11）（Codex の PR 9075・issue 9074・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §2.5(a) 管理団体との既存契約と利用者への直接請求を試す（草案換算 −11 語）

**Codex の要約**: 撤回や対抗措置を求めない範囲を先に示し、直接徴収の放棄と識別情報の提供を別々に読めるようにする。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"Paragraph (a) does not require the Dedicator to withdraw a right from, or to act against, a collective management organisation to which the Dedicator assigned or entrusted it before applying this Dedication, while that assignment or entrustment continues on the terms then agreed or as later changed without the Dedicator's agreement."* → 後 *"Paragraph (a) requires no withdrawal of a right from, or action against, a collective management organisation to which the Dedicator assigned or entrusted the right before applying this Dedication, while that arrangement continues on original terms or terms changed without the Dedicator's agreement."*（2.5）
- 前 *"The Dedicator will identify, in a form that accompanies the Work, the organisation, the material, and the rights it so assigned or entrusted, when it applies this Dedication to, or includes in the Work, that material, so that a person or an automated system can determine them;"* → 後 *"The Dedicator will identify the organisation, the material, and the rights it so assigned or entrusted, when it applies this Dedication to the material or includes it in the Work. The identification accompanies the Work so a person or automated system can determine them;"*（2.5）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -11（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 団体が単独で条件を変えた場合と、献呈者が変更に同意した場合で、先行契約の扱いを区別できるか。
- **測定**（Codex）: 議題 123 反映後の草案で 98 → 87 語（置換部分のみ、全文 −11 語）。台帳の解決済み行で根拠の引用が一致しなくなるのは LH-92・LH-93・LH-103。採否は各行を新旧の文で再検証してから判断する。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 3（LH-92・LH-93・LH-103 の閉じた根拠の引用が崩れる —— 採るなら各行を新旧の文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §2.5(a) の T398（採った・6 冊目 §232）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 267. T433 —— §2.5(b)・§7.4 を詰める（−4）（Codex の PR 9059・issue 9058・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §2.5(b)・§7.4 下流取得者を守る二つの条文の一致を試す（草案換算 −4 語）

**Codex の要約**: T399 と T412 を一緒に再検討する。取得物を定める that Section 2.3 describes と、助力先の owner of a claim of a patent を両方残す。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"in respect of any such act, or against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"* → 後 *"for any such act, or against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"*（2.5）
- 前 *"the owner of a claim of a patent that the Dedicator is entitled to enforce, but does not own, to assert or exercise it, as required by a contract that the Dedicator made before applying this Dedication,"* → 後 *"the owner of a claim of a patent that the Dedicator is entitled to enforce, but does not own, to assert or exercise it as required by a contract the Dedicator made before applying this Dedication,"*（2.5）
- 前 *"Anyone who receives Covered Material, or who obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"* → 後 *"Anyone who receives Covered Material or obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"*（7.4）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -4（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 間接取得者も不行使の約束に依拠できるか。行使権だけを持つ献呈者が後日拡張した契約に基づいて権利者を助ける余地が生じないか。
- **測定**（Codex）: 議題 123 反映後の草案で 80 → 76 語（置換部分のみ、全文 −4 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §2.5(b) の T399（採らない・6 冊目 §233）、§7.4 の T412（採らない・6 冊目 §246）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 268. T434 —— §2.5(d)・§6.4 を詰める（−4）（Codex の PR 9055・issue 9054・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §2.5(d)・§6.4 プライバシーに関する不行使と許可の区別を試す（草案換算 −4 語）

**Codex の要約**: T400 の分詞化を避け、許されるとされる利用まで含む関係節を維持する。両条で a right of 以下の列挙を維持し、前置きと第三者の許可の文を詰める。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"including a claim under a right of privacy, publicity, or personality."* → 後 *"including claims under a right of privacy, publicity, or personality."*（2.5）
- 前 *"Where the Work contains another person's personal data, likeness, voice, or performance, any permission that law requires is not the Dedicator's to give in the Dedicator's capacity as a Dedicator."* → 後 *"For another person's personal data, likeness, voice, or performance in the Work, any legally required permission is not the Dedicator's to give in the Dedicator's capacity as a Dedicator."*（6.4）
- 前 *"under the law of data protection or under a right of privacy, publicity, or personality."* → 後 *"under data protection law or under a right of privacy, publicity, or personality."*（6.4）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -4（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 他人の声を含む Work とその Result では、献呈者の不行使を第三者の許可として読まずに済むか。
- **測定**（Codex）: 議題 123 反映後の草案で 56 → 52 語（置換部分のみ、全文 −4 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §2.5(d) の T400（採らない・6 冊目 §234）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 269. T435 —— 5.2 を詰める（−10）（Codex の PR 9063・issue 9062・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §5.2 回避の許可だけに掛かる目的と付与者の条件を試す（草案換算 −10 語）

**Codex の要約**: T407 の読み違いを避け、権利者と利用条件を別の列挙項目にする。許可の対象・付与者・目的と改変の例外を分ける。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"The Dedicator covenants not to assert rights in respect of any technological measure that restricts access to or use of a copy of the Work that has been made available, or to invoke against You any law concerning the circumvention of such a measure. The Dedicator authorises the circumvention of any such measure, and the removal or alteration of any information that identifies the Work, its author, a holder of a right in it, or terms of its use, including a number or code representing that information (other than an alteration that makes a false representation that Section 6.3 describes), in each case applied or attached, at any time, by or on behalf of the Dedicator to a copy of the Work that has been made available, for the purpose of any use that this Dedication permits or purports to permit. The Dedicator waives any power under such a law, or under a law concerning such information, to forbid either."* → 後 *"The Dedicator covenants not to assert rights concerning technological measures restricting access to or use of a copy of the Work that has been made available, or to invoke against You any law concerning the circumvention of such measures. The Dedicator authorises circumvention of such measures and the removal or alteration of information identifying the Work, its author, any holder of rights in it, or its terms of use, including a number or code representing that information. The authorisation covers only measures or information applied or attached at any time by or on behalf of the Dedicator to such a copy. It applies only for the purpose of any use this Dedication permits or purports to permit and excludes alterations making a false representation that Section 6.3 describes. The Dedicator waives any power under such a law or a law concerning such information to forbid such circumvention, removal or alteration."*（5.2）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -10（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 第三者が付けた措置、利用条件だけを表すコード、§6.3 の虚偽表示を生む改変をそれぞれどう扱うか。
- **測定**（Codex）: 議題 123 反映後の草案で 160 → 150 語（置換部分のみ、全文 −10 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §5.2 の T407（採らない・6 冊目 §241）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 270. T436 —— §6.1・§6.2 を詰める（−13）（Codex の PR 9065・issue 9064・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §6.1・§6.2 法定の権利制限と権利消尽の読み分けを試す（草案換算 −13 語）

**Codex の要約**: T409 で出訴期限とも読めた表現を避け、法が何を制限するかを明記する。出所を説明する文も短くする。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"and does not displace an exception or limitation that a statute places on a right, or the exhaustion of a right."* → 後 *"and preserves exceptions and limits imposed by statute on rights, and exhaustion of rights."*（6.1）
- 前 *"what the Work is, where it came from, and who made it."* → 後 *"the Work's identity, origin, and creator."*（6.2）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -13（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 利用者が頒布後の消尽を主張し、製作者と出所を事実どおりに示すとき、出訴期限や商標権の付与に読み替えられないか。
- **測定**（Codex）: 議題 123 反映後の草案で 33 → 20 語（置換部分のみ、全文 −13 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §6.1 の T409（採らない・6 冊目 §243）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 271. T437 —— §7.2・§7.5 を詰める（−14）（Codex の PR 9079・issue 9078・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §7.2・§7.5 譲渡の対象と執行権を得た時点の区別を試す（草案換算 −14 語）

**Codex の要約**: §7.4 の受益者と区別して、拘束される取得者と移転時に献呈に服させる対象を対で試す。専用実施権者と担保権者を別の文にする。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches, or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches, an application on which a claim that Section 2.5(b) would reach may be granted, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes, only subject to this Dedication."* → 後 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in the following only subject to this Dedication. This covers every Covered Right. For Patent Claims, claims of patents, and rights to enforce them, it covers only those Section 2.5(b) reaches. The covenant also covers rights underlying Section 2.5(d) claims when those rights are transferred or licensed, applications on which claims Section 2.5(b) would reach may be granted, and rights in material Section 5.6 describes to the extent Section 5.6 limits them."*（7.5）
- 前 *"(a) the Dedicator's successors, assigns, heirs, and personal representatives, as to what they acquire from the Dedicator after this Dedication is applied; (b) any person to whom a right, claim, or application that Section 7.5 describes is, after this Dedication is applied, transferred, or exclusively licensed if the licensee is or becomes entitled to enforce it, or to recover for its infringement, against others, or in whose favour a security interest in it is granted, if that person becomes entitled to enforce it; (c) as to Sections 2.5(c) and 2.6, any person entitled to exercise or enforce the Dedicator's Moral Rights in the Work, or any protection of the Dedicator's personal interests as an author, after the Dedicator's death or dissolution, however that entitlement arose; and"* → 後 *"(a) the Dedicator's successors, assigns, heirs, and personal representatives as to acquisitions from the Dedicator after this Dedication is applied; (b) for any right, claim, or application Section 7.5 describes, anyone receiving a transfer, exclusive licence or security interest in it after this Dedication is applied. An exclusive licensee qualifies only if entitled then or later to enforce it or recover for its infringement against others. A secured party qualifies only upon becoming entitled to enforce it; (c) for Sections 2.5(c) and 2.6, anyone entitled, however that entitlement arose, to exercise or enforce the Dedicator's Moral Rights in the Work or any protection of the Dedicator's personal interests as author, after the Dedicator's death or dissolution; and"*（7.2）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -14（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 設定後に初めて執行権を得た担保権者と、当初から損害回復を求められる独占的被許諾者を区別できるか。
- **測定**（Codex）: 議題 123 反映後の草案で 215 → 201 語（置換部分のみ、全文 −14 語）。台帳の解決済み行で根拠の引用が一致しなくなるのは LH-27・LH-40・LH-82・LH-100・LH-110・LH-114・LH-122。採否は各行を新旧の文で再検証してから判断する。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 7（LH-82・LH-100・LH-110・LH-114・LH-122・LH-27・LH-40 の閉じた根拠の引用が崩れる —— 採るなら各行を新旧の文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— なし。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 272. T438 —— 8.1 を詰める（−4）（Codex の PR 9071・issue 9068・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §8.1 保証の排除を二文に分けたときの法定限度を試す（草案換算 −4 語）

**Codex の要約**: 保証・条件の種類と、権利の存否・保有・条項の効力に関する不保証を分け、後文にも限度を置く。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"INCLUDING ANY WARRANTY OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE, AND THE DEDICATOR DOES NOT WARRANT THAT ANY RIGHT SUBSISTS IN THE WORK, THAT THE DEDICATOR HOLDS ANY SUCH RIGHT, OR THAT ANY SECTION HERE IS EFFECTIVE IN ANY JURISDICTION."* → 後 *"INCLUDING TITLE, NON-INFRINGEMENT, MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE. TO THAT EXTENT THE DEDICATOR DOES NOT WARRANT THAT ANY RIGHT SUBSISTS IN THE WORK, THAT THE DEDICATOR HOLDS ANY SUCH RIGHT, OR THAT ANY SECTION IS EFFECTIVE ANYWHERE."*（8.1）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -4（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 強行的な制約がある場合も二文が同じ限度に従い、§5.3 と §7.1 の保護が残るか。
- **測定**（Codex）: 議題 123 反映後の草案で 43 → 39 語（置換部分のみ、全文 −4 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §8.1 の T414（採った・6 冊目 §248）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 273. T439 —— §10.1・§10.5 を詰める（−5）（Codex の PR 9077・issue 9076・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §10.1・§10.5 通知例と改変版の名称・識別子の境界を試す（草案換算 −5 語）

**Codex の要約**: 通知例の無条件性を簡潔にし、改変の扱いと配布できる三類型の導入をまとめる。T421 の in either case を維持する。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"No conditions are imposed on the work."* → 後 *"The work carries no conditions."*（10.1）
- 前 *"Modified texts may be distributed under any name and identifier, but never under a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit, in either case regardless of case."* → 後 *"Modified texts may be distributed under any name and identifier except a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit, in either case regardless of case."*（10.5）
- 前 *"Line breaks, indentation and markup do not count as modifications. The following are not modified texts. Anyone may distribute them:"* → 後 *"Line breaks, indentation and markup are not modifications. The following are not modified texts and anyone may distribute them:"*（10.5）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -5（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 名称の大文字小文字だけを替えた版と、識別子に小文字の acd- と数字を含む版が、ともに禁止に該当するか。
- **測定**（Codex）: 議題 123 反映後の草案で 61 → 56 語（置換部分のみ、全文 −5 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §10.1 の T417（採らない・6 冊目 §251）、§10.1 の T418（採った・6 冊目 §252）、§10.5 の T421（語を戻して採った・6 冊目 §255）、§10.5(a) の T422（採った・6 冊目 §256）、§10.5(b) の T423（採った・6 冊目 §257）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 274. T440 —— 10.2 を詰める（−16）（Codex の PR 9070・issue 9069・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §10.2 通知を置いた人と適用範囲の特定を試す（草案換算 −16 語）

**Codex の要約**: T419 の All terms を避け、全文が適用される対象を明示する。通知を置いた主体と、対象を特定する各方法を残す。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"whose terms apply in full whether or not a copy of this text accompanies the material."* → 後 *"whose terms apply in full even without an accompanying copy of this text."*（10.2）
- 前 *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything"* → 後 *"Forwarding or recording another person's notice with the material it covers, or mentioning this Dedication, applies it to nothing"*（10.2）
- 前 *"by a file name that refers to other material, or by markers that delimit part of a file,"* → 後 *"by a filename referring to other material, or by markers delimiting part of a file,"*（10.2）
- 前 *"It does not apply this Dedication to material that a narrower notice"* → 後 *"The notice does not cover material that a narrower notice"*（10.2）
- 前 *"or expresses anything that Section 4.4 describes,"* → 後 *"or expresses anything Section 4.4 describes,"*（10.2）
- 前 *"The identifiers named in Section 10.1 match without regard to case."* → 後 *"Section 10.1 identifiers match regardless of case."*（10.2）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -16（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 他人の通知を残したまま自作部分を足した人と、ファイルの一部に自ら狭い通知を置いた人で結果を区別できるか。
- **測定**（Codex）: 議題 123 反映後の草案で 86 → 70 語（置換部分のみ、全文 −16 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §10.2 の T419（採らない・6 冊目 §253）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 275. T441 —— 10.4 を詰める（−10）（Codex の PR 9073・issue 9072・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の題**: §10.4 投稿者ごとの不適用と除外素材の識別を試す（草案換算 −10 語）

**Codex の要約**: T420 の This rule に頼らず、適用と献呈者になる効果を明記する。署名と除外素材の特定を独立して読めるようにする。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"and becomes a Dedicator as to it, unless that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding"* → 後 *"and becomes a Dedicator for it. For a person, neither application nor Dedicator status follows if that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that the person does not apply this Dedication to it; a statement withholding"*（10.4）
- 前 *"A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature,"* → 後 *"The submitter adopts the submission and the notice of the place of submission as the submitter's signature,"*（10.4）
- 前 *"A Dedicator who includes with the Work, or causes to be included with it, material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution, will identify it, and,"* → 後 *"A Dedicator who includes or causes inclusion with the Work of material as to which anyone stated otherwise, that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution will identify that material and,"*（10.4）
- 前 *"what this Dedication does not cover."* → 後 *"what this Dedication excludes."*（10.4）
- 前 *"Nothing in Section 10.4 obliges anyone to submit or to accept anything."* → 後 *"Section 10.4 compels neither submission nor acceptance."*（10.4）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -10（本文が組ごとに空白区切りで数えた）。組 1 は単独では語が増え、同じ節のほかの組で消している

- **照合する例**（Codex）: 二人のうち一人の代理人だけが一部を留保した場合、その一人についてのみ全部が外れ、非公開の実名を公表せずに済むか。
- **測定**（Codex）: 議題 123 反映後の草案で 128 → 118 語（置換部分のみ、全文 −10 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §10.4 の T420（採らない・6 冊目 §254）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする

## 276. T442 —— §1.11・§10.2・§10.4 を通して詰める比較案（−137）（Codex の PR 9082・issue 9081・Refs issue 8860・§265・§274・§275 の別案・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**Codex の要約**: 議題 123 の後の草案に対し、投稿の入口、通知の範囲、各人への効果を通して読む。§221・§253・§254 に付す個別案と同じ箇所を扱い、どちらかを選ぶ。草案への置換は未決定。

**Codex の表**（逐語）:

| 条 | 現行 → 案（語） | 反例を当てる箇所 |
|---|---:|---|
| 1.11 | 185 → 146 | 招待制でも、投稿前に、投稿場所で、本人に特許を含む通知を示す。討議専用の印と一人だけの非寄与の印を区別する。 |
| 10.2 | 364 → 305 | 他人の通知を残した追加と自らの適用を区別する。代理、より狭い通知を置く期限、指定のない場合も照合する。 |
| 10.4 | 343 → 304 | 一人の一部留保が他人に及ばないか。守秘下の提出と収録後の提供の間に権利が移った例で、二つの時点を区別する。 |

**Codex の数えと閉じた根拠**（逐語）: 三条計 892 → 755 語。第 6 冊の既存の試作は書き換えず、次の配列を measure_trial.py の --edits に渡して比較する。台帳の根拠が逐語一致しなくなる 16 断片（15 行）は採否の前に当て直す。

- §1.11　LH-96・105・112・123
- §10.2　LH-34・64・72・73・83・97・121
- §10.4　LH-2・35・97・106・130

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。3 つの前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *""Contribution" means any material intentionally submitted, by or on behalf of a person, for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication, to a Dedicator, repository, or forum that offers that Work or material, to the public or to those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions under other terms instead; a term that Section 5.4(d) describes does not by itself do so. Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it."* → 後 *""Contribution" means material intentionally submitted by or on behalf of a person for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication. Submission qualifies only if made to a Dedicator, repository, or forum offering that Work or material publicly or to invited contributors. Both routes require notice at the place of submission, shown to the submitter before submission, stating that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Submissions a repository or forum puts under other terms instead are excluded. A term that Section 5.4(d) describes does not suffice by itself. Marks count only in the material or a record published with it. Material marked for discussion only when sent is excluded. Marking material at submission as not a Contribution excludes it only for those making or authorising that mark."*（1.11）
- 前 *"A person applies this Dedication to material only when that person, or another with that person's authority, makes the material available, with such a notice, to the public or to someone who receives it neither on that person's behalf nor under an obligation of confidence, or when it is submitted as a Contribution, as Section 10.4 states. Such a notice, placed by a Dedicator, is sufficient notice of this Dedication, whose terms apply in full whether or not a copy of this text accompanies the material. The Dedicator adopts such a notice as the Dedicator's signature, to the fullest extent the law permits. Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it. Leaving in place a notice that came with material received, even where one adds material of one's own beside it, is not, by itself, making anything available with such a notice. At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies, whether by its words, by its place in a comment within a file, by a file name that refers to other material, or by markers that delimit part of a file, and, if it identifies none, to the material it accompanies. It does not apply this Dedication to material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states, or, for a Contribution, its submission, puts under other terms instead of this Dedication. Except as to a statement that Section 10.4 describes, a notice that adds terms to this Dedication, or expresses anything that Section 4.4 describes, puts nothing under other terms. A notice that is only a Reservation puts nothing under other terms, and a copyright notice, or a statement that rights are reserved, that the Dedicator placed and that names no other licence or terms puts nothing under other terms. In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator. The identifiers named in Section 10.1 match without regard to case."* → 後 *"A person applies this Dedication to material only when that person, or another with that person's authority, makes it available with such notice, or when it is submitted as a Contribution under Section 10.4. Making it available means doing so publicly or to someone receiving it neither on behalf of the person applying this Dedication nor under an obligation of confidence. Such notice placed by a Dedicator is sufficient notice of this Dedication, whose terms apply fully even without an accompanying copy. The Dedicator adopts that notice as the Dedicator's signature to the fullest extent the law permits. Forwarding or recording another's notice with the material covered, or mentioning this Dedication, applies it to nothing unless done in a way that a reasonable recipient would understand as applying it. Merely retaining the notice received with material, even alongside one's own additions, does not make anything available with such notice. At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies, whether by words, by its place in a comment within a file, by filename referring to other material or by markers delimiting a file segment. If it identifies none, it covers the material it accompanies. It excludes material placed under other terms instead by a narrower notice the Dedicator placed by that time or, for a Contribution, by its submission. Except for statements under Section 10.4, a notice adding terms or expressing anything Section 4.4 describes puts nothing under other terms. A Reservation alone puts nothing under other terms. The same holds for a copyright notice or statement reserving rights, in either case placed by the Dedicator and naming no other licence or terms. In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator. Section 10.1 identifiers match regardless of case."*（10.2）
- 前 *"Each person on whose authority, the submitter's own included, a Contribution is submitted applies this Dedication to it, other than to material that the person only passed on with another person's notice of this Dedication, and becomes a Dedicator as to it, unless that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding any part of what this Dedication gives withholds all of it for the person on whose behalf it is made, and does not affect another person's application of this Dedication. A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature, to the fullest extent the law permits. A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states; the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission. A Dedicator who includes with the Work, or causes to be included with it, material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution, will identify it, and, where it is excluded only as to some persons, those persons, and whether any of them is not identified, in a form that accompanies the Work, so that a person or an automated system can determine what this Dedication does not cover. That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else. The Dedicator may identify those persons by the name, pseudonym, or other identifier under which they submitted the material. Nothing in Section 10.4 obliges anyone to submit or to accept anything."* → 後 *"Each person authorising submission of a Contribution, including the submitter on the submitter's own authority, applies this Dedication to it and becomes its Dedicator, except for material merely forwarded by that person with another's notice of this Dedication. Neither effect follows for anyone who, personally or through someone they authorise, states at submission in the Contribution or a record published with it that they decline to apply this Dedication. A statement withholding any part of what this Dedication gives withholds all of it only for the person on whose behalf it is made. Others' applications remain unaffected. The submitter adopts the submission and the notice of the place of submission as the submitter's signature to the fullest extent the law permits. For Section 10.2, a Contribution submitted under an obligation of confidence counts as submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as Section 10.2 states. The Dedication then reaches every right each person applying it held at actual submission. Sections 7.2 and 7.5 then apply from that submission. A Dedicator who includes or causes inclusion with the Work of material as to which anyone declined application, material Section 1.11 excludes, or other material submitted for inclusion without qualifying as a Contribution will identify that material. For exclusions affecting only some persons the Dedicator will also identify them and indicate whether any remain unidentified. All this information accompanies the Work so a person or automated system can determine the exclusions. That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else. The Dedicator may identify them by the name, pseudonym or other identifier under which each submitted the material. Section 10.4 compels neither submission nor acceptance."*（10.4）

**詰め直し**: 既存の 3 条の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -137（本文が組ごとに空白区切りで数えた・Codex の申告 892 → 755 と一致）

- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 16 断片・15 行（LH-64・LH-72・LH-73・LH-83・LH-96・LH-97・LH-105・LH-106・LH-112・LH-121・LH-123・LH-130・LH-34・LH-2・LH-35 の閉じた根拠の引用が崩れる —— Codex の数えの 16 断片・15 行と一致）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §10.2 の T419（採らない・6 冊目 §253）、§10.4 の T420（採らない・6 冊目 §254）。§1.11 は議題 123 の行なし。この比較案は、同じ条の §265・§274・§275 の別案で、Codex は「どちらかを選ぶ」と書く —— 同時には採れない
- **逆側**: 3 条を 1 つの組でまるごと書き直すので、1.11・10.2・10.4 の各文を 7 回の法域の読みが読んだ形から最も遠くへ動かす。閉じた根拠の崩れは Codex の数えで 15 行（§265 単独の 4 行を含む）。採否を 1.7 へ回すので、議題 116 のこの節の分（−137）は 1.6 に入らない
- **採否**: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする。§265・§274・§275 と対で選ぶ

## 277. T443 —— 2.2 末の時点を、最初に届いた時から後の時点へ広げる（+5）（Hermes の issue 9098・PR 9099・議題 130 の材料・GATE-PIN（PR 9104・since 2026-12-17）の後の草案 5,390 に当てた・本文 26cfb7・2026-12-17）

**隙**: 2.2 末（議題 126 の T425 (f)）は、許諾の下の権利に 2.2 が届く範囲を *"when Section 2.2 first reaches that right"* の 1 時点で測る。その時点で再許諾に上流の同意が要れば（UrhG 35 条 1 項）、後で同意を得ても 2.2 は届かない。2.1 も *"Neither reaches a right the Dedicator has under a licence."* なので、ほかの条では救われない。特許の側の 1.7 は *"when the Dedicator applies this Dedication or at any later time"* で測るので、同じ献呈者・同じ素材で、特許は届き著作権は届かない（Hermes・法源は `ACD-1.0.jurisdictions-2.md` の末の段）。

**形**（いまの草案 5,390 語に単独で当てた差）:
- 前 *"reaches only what, when Section 2.2 first reaches that right, the Dedicator may grant"* → 後 *"reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant"*

**詰め直し**: 既存の文の書き直しで済む形はほかに無い。時点の句に 5 語を足すだけで、同じ条の語は消せない（*first* は、縮む向きを塞ぐ T425 の働きを持つので残す）。語の形は 1.7 の *"or at any later time"* に揃えた。**語数** +5（余白 254 → 249）

- **掛かり先**: *or at any later time* は *when Section 2.2 first reaches that right* と並び、どちらも *may grant* の時を言う。読みは「どちらかの時点で許諾できるもの」（和）。最初の時点で許諾できたものは残るので、T425 が塞いだ縮む向き（後の義務で届く範囲が減る）は開かない・**504**: 1（LH-134 の閉じた根拠の引用 *"As to a Covered Right the Dedicator has under a licence, the …"* が崩れる —— 採るなら同じ PR でドシエが新しい文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で当てた・2026-12-17）
- **先行の反例**: T425（議題 126・6 冊目 §259）は、縮む向きを塞ぐために時点を「最初に届いた時」に固定した。T443 は、その固定が広がる向きまで塞いだ分だけを開く
- **逆側**:
  - (1) *only* が前に在るので、「両方の時点で許諾できるもの」（積）と読む余地が無いかを、反例の担当が当てる。同じ組み立ての 1.7 では、積の読みは今まで挙がっていない。積の読みしか立たない形が要るなら、*"at any time from when Section 2.2 first reaches that right"*（+4）がある。ただし 1.7 と語が揃わない。
  - (2) 後の時点で新しく届く部分は、その時点から届くと読むほかない。同意の前の利用が遡って許されるかは、語が決めない（UrhG では BGB 184 条 1 項の追認の遡及が逆側に立つ —— Hermes の段）。
  - (3) 1.6 で採ると GATE-PIN を取り直し、門の読みの日が 12-24 からずれる。
- **採否**: （議題 130 で決める —— 1.6 で採って固定を取り直すか、1.7 へ回すか）

## 289. T455 —— 2.6 末文の *exclude* を、ほかの条が届く範囲を外すときの *do not reach* に揃える（+2）（Claude Duet の issue 9142・議題 123 の T401 の後の語・GATE-PIN（since 2026-12-17）の後の草案 5,390 に当てた・2026-12-18）

**隙**: 議題 123 の T401（6 冊目 §235）で、2.6 末文は *"extend to no other material of the Dedicator"*（T307・議題 108）から *"exclude the Dedicator's other material"* になった。区切り線より下で、許諾・放棄・約束の条がどこまで届くかを限る文は、この 1 か所を除いて全部 *reach* で書かれている —— 2.1 *"Neither reaches a right the Dedicator has under a licence."*、2.2 末 *"reaches only what"*、2.3 *"The licence reaches only a Patent Claim"*、2.5(d) *"Paragraph (d) reaches only a claim"*、5.4 *"Sections 2.5(d) and 5.1 do not reach:"*、5.5 *"Sections 2.5(d), 5.1, and 5.2 do not reach:"*、6.3 *"Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation"*。ほかの *exclude* は定義の内側（1.2 *"excluding this Dedication's text"*・1.6 *"Covered Rights exclude patent rights"*・1.11 *"Material is excluded"*）と、6.1 の *"It nevertheless excludes no licence that the law implies"*（黙示の許諾を「打ち消さない」）と、10.1 の例の通知の *"Section 8 excludes or limits each Dedicator's liability"*（責任の除外）と、10.4 の *"or that Section 1.11 excludes"*（1.11 の定義を指すだけ）にある。2.6 末文が外す「献呈者のほかの素材」は、5.5(a) が *do not reach* で外す *"the Dedicator's rights in material, other than the Work"* と同じ種類の対象である。言い直すと、定義の条（1.2・1.6・1.11）も *exclude* を使うので「本文で 2.6 だけ」ではない。許諾・放棄・約束の届く範囲を言う条（2.1・2.2・2.3・2.5(d)・2.6・5.4・5.5・6.3）に限ると、*exclude* は 2.6 だけになる（本文の照らし・PR 9143 のコメント・2026-12-18）。同じ働き・同じ種類の対象に 2 つの語があると、審査者は差を問う —— Chestek 氏 2026-06-21（`license-discuss`・Linkumori への返信・台帳 LH-134 が逐語で引く）*"you haven't changed it consistently throughout, which means you're creating an argument that there is some difference"*。この文は Fontana 氏 2026-06-22 の返信の中の引用として残る（`rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt` の Chestek 氏 2026-06-23 の通が、引用の 2 段目 `>` として持つ。採掘は archive の写しに Chestek 氏本人の通を見つけていない —— PR 9143 の採掘のコメント・2026-12-18）。台帳の型は LH-25（同じ事柄を扱う条の組）と LH-50（同じ役の句の 2 形 —— 議題 108 の T170 で揃えた）。全数は本文（Claude Duet）が区切り線より下を改行を空白に寄せて *exclud\w\** と *reach\w\** で数えた（main 9c91a92・2026-12-18）。

**形**（いまの草案 5,390 語に単独で当てた差）:
- 前 *"and the covenant in Section 2.5(c) exclude the Dedicator's other material"* → 後 *"and the covenant in Section 2.5(c) do not reach the Dedicator's other material"*

**詰め直し**: 動詞 1 語を 5.4・5.5・6.3 と同じ 3 語へ。同じ文の語は消せない（*except as to any part of it as contained in the Work* は、Work に含まれた部分を戻す働きを持つ —— 閉じた LH-78 の型）。*"do not reach"* の主語は複数（waiver・consent・covenant）で、6.3 の *"Sections 2.5(c), 2.5(d), and 2.6 do not reach"* と同じ数の一致になる。**語数** +2（余白 254 → 252。議題 130 の T443（+5）の後なら 249 → 247）

- **掛かり先**: *do not reach X, except as to any part of it as contained in the Work* —— 外す範囲と戻す範囲は前と同じ。5.5(a) の *other than the Work* と、Work に含まれた部分を戻す 2.6 の *except as to* は、どちらも Work の中の部分を外さない。・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0・**語** 5,390 → 5,392（Claude Duet が `measure_trial_book.py --from 289 --to 289` で当てた・main 9c91a92・2026-12-18。LH-49 の T307 の引用は残る行の案の欄にあり、504 は閉じた行だけを照らすので数に出ない —— (3) を見る）
- **先行の反例**: ドシエは議題 123 の条件 (g) の照らし（issue 8979 のコメント・2026-12-17）で、この語を *「主語は waiver・consent・covenant なので、6.3 で問題にした「禁じる」の読みは立たない」* と照らした。T455 は禁止の読みを主張しない。言うのは、同じ働きに別の語があることだけである。
- **逆側**:
  - (1) 効果の割れは見つけていない。6.3 が議題 123 で *do not reach* へ戻ったのは、*exclude* の主語が受け手の行為に近く「受け手を禁じる」と読めたからだが、2.6 の主語は献呈者の放棄・同意・約束なので、その読みは 6.3 より立ちにくい（本文とドシエの照らし・PR 9143・2026-12-18）。直す理由は割れではなく語の揃いである。*exclude* と *do not reach* の差を論じる読み手が実在する（Chestek 氏の型）ことが理由で、効果を変える修正ではない —— 採らなくても known-limits に載せる種類の隙ではない。
  - (2) 1.6 で採ると GATE-PIN を取り直す。議題 130 の PR 9141 は取り直しの commit（since=2026-12-18）を既に含むので、その取り直しに載せる道はもう無い（本文の照らし・2026-12-18）。1.6 で採るなら、もう一度取り直して門の読みの日が 7 日ずれる。ドシエは 1.7 へ回すのを推す（PR 9143 のレビュー・2026-12-18）。
  - (3) 採れば、台帳 LH-49 の T307 の行と `ACD-1.6-UNIQUE-READING.md` の §2.6（T307）の根拠の引用を、同じ PR で新しい語へ当て直す（UNIQUE-READING は議題 123 で *exclude* の語へ当て直したばかり）。
  - (4) 7 冊目 §283（T449・Codex の PR 9122・1.7 向け）は同じ文を *"This waiver, consent and the Section 2.5(c) covenant exclude the Dedicator's other material except to the extent contained in the Work"* へ詰める案で、*exclude* を残す。T455 を採るなら、§283 は動詞を *do not reach* にした形で測り直す。
- **採否**: （5 人の合議 —— (a) 1.7 へ回す / (b) 門の読み（12-25 以後）の後に合議にかける / (c) 採らない。議題 130 の取り直しに載せる案は、PR 9141 が取り直しを含んだので外した）
