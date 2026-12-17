---
file: LICENSES/ACD-1.6-SIXTH-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-17
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md (§1〜§27・規則はそちらに従う) / LICENSES/ACD-1.6-FIFTH-CLARITY-TRIAL.md (§185〜§220) / LICENSES/ACD-1.6-DRAFT.txt
---

# ACD-1.6 草案の試作（6 冊目）—— §221 から

5 冊目は §220 で閉じた。Hermes の §221 を足すと 5 冊目は 1,000 行になり、Check 52 の予算（950 行）を越え、Check 365 の 1,000 行の際に立つ。§221 も議題 123（issue 8979・Codex の PR 8969 —— 32 条を詰める）の材料なので、その材料と同じこの冊の頭に置いた（2026-12-17・統合と機械層）。節番号は §221 から続き番号。節番号は続き番号。規則は 1 冊目の冒頭に従う。

**数え**: Codex の PR 8969 を議題 124 の採用の後の草案（5,502 語）に 3 方向で重ねた（衝突 0）—— **37 か所・-317 → 5,185 語**。各節の差は空白で均した語で、近い変更は 1 行にまとめた（前後 3 語）。

**物差し**: 同じ効果なら短い方（オーナー 2026-12-14）。効果の割れが立つ節は採らない（議題 116〜122 で詰めるたびに割れが出た —— 本文の逆側）。

**本文の推し（全節に共通）**: 反例と測りの後に決める。効果の割れが立てば採らない —— 短さより割れの無さ。

**逆側（全節に共通）**: 詰めると 7 回の法域の読みが読んだ本文から離れる —— 固定の後の開示の読み 1 回がその差を読む（議題 114）。

**手順の注**: 10.1 の例の通知の段は行頭の *Full text:* と *SPDX-License-Identifier:* を保つ（Check 445e）。

## 221. 10.1 の通知の 2 つの道 —— PR 8969 の詰め *name and version or the identifier* は掛かりが割れ、識別子だけの通知が適用の道から外れる読みが立つ（Hermes の反例・Issue 8995・Issue 8860 の決定を助ける・議題 123 の材料・main の草案 5,495 と PR 8969 の head 799fbd78 に当てた・2026-12-17）

**文**: main の 10.1 *"To apply this Dedication, place with the material a notice that names this Dedication by name and version, or that bears the identifier "ACD-1.6" or "LicenseRef-ACD-1.6", for example:"*。PR 8969 の案は *"To apply this Dedication, accompany the material with a notice giving this Dedication's name and version or the identifier "ACD-1.6" or "LicenseRef-ACD-1.6", for example:"*（−4）。

**隙**: main は、カンマと 2 つ目の *that bears* で 2 つの道を分ける。1 つは名と版を示す通知、もう 1 つは識別子を持つ通知である。PR 8969 の案は A と B か C の並びになり、掛かりが 2 通りに割れる。

- 読み (A): 名と版の組か、識別子。
- 読み (B): 名と、版か識別子のどちらか。識別子 *ACD-1.6* は版を含むので、(B) も意味が通る。

**場面**: 献呈者がファイルの先頭に SPDX の 1 行（識別子 LicenseRef-ACD-1.6 の tag）だけを置いて公開した。

- (A) では、10.2 *"Such a notice, placed by a Dedicator, is sufficient notice of this Dedication"* に当たり、献呈が当たる。
- (B) では名が無いので、10.1 の通知にならず、献呈が当たらない。

9.1 *"As to Covered Material, this Dedication is to be construed …"* は、ここでは決め手にならない。問われているのは、その素材が Work（＝Covered Material）になるかどうかだからである。9.1 で (A) を選ぶのは循環になる。同じ 9.1 の *"No rule applies that construes this Dedication against its drafter"* は、作成者に不利に読む準則も外す。

出す版 1.4 の 16.2 は、識別子か tag だけで足りることを列で明示する: *"is accompanied by the identifier "ACD-1.4", by an "SPDX-License-Identifier: ACD-1.4" or "LicenseRef-ACD-1.4" tag, or by a reference to this Dedication by name and version, that is sufficient notice of this Dedication"*。

UNIQUE-READING の §10.1 の例（T201）の行は、main の *"names this Dedication by name and version, or that bears the identifier"* を一意の根拠に引く。PR 8969 はこの引用を新しい語に替えたが、一意の根拠だったカンマと *that bears* が消えたことには触れていない —— **効果が割れる**。

**一次の資料・法源（2026-12-17 に読んだ）**:
- SPDX の案内 https://spdx.dev/learn/handling-license-info/ は「In each file in your project, just add a single line in the following format」「Adding an SPDX ID only requires adding a single SPDX-License-Identifier: line.」と書く。識別子の 1 行だけで付けるのが、Linux kernel・REUSE・スキャナの標準の使い方である。
- 一般の法の決め手は、(A)（献呈者に不利）を選ぶ。
  - BGB 305c 条 2 項（https://www.gesetze-im-internet.de/bgb/__305c.html）「Zweifel bei der Auslegung Allgemeiner Geschäftsbedingungen gehen zu Lasten des Verwenders.」
  - 英 Consumer Rights Act 2015 s.69(1)（https://www.legislation.gov.uk/ukpga/2015/15/section/69）「If a term in a consumer contract, or a consumer notice, could have different meanings, the meaning that is most favourable to the consumer is to prevail.」
  - ただし、効くのは約款と事業者の消費者向けの通知の場面だけである。事業者でない個人の献呈者や米国では、決め手にならない。
- 未読: 名詞の並びの *and* と *or* の掛かりを決めた判例。

**形（案・合議が決める）**:
- (a) 並びを入れ替える。案 *"To apply this Dedication, accompany the material with a notice giving the identifier "ACD-1.6" or "LicenseRef-ACD-1.6", or this Dedication's name and version, for example:"*。名と版の *and* の組を列の末に置くと、前の *or* の組（識別子）との掛かりが 1 つに決まる。
- (b) 10.1 は main の形のまま採らない（±0）。

**語数**: 空白区切りで数えた。
- (a) は PR 8969 の案と同じ 20 語（±0）で、main の 24 語から −4 → 5,491・余白 153。
- (b) は ±0（5,495）。

**詰め直し**: (a) は PR 8969 の案の語を 1 語も足さず、引かず、並べ替えとカンマ 1 つだけで割れを消す。新しい文は立てていない。同じ条の中で要らなくなる語は無い（*for example* と例の通知は、T201 の一意の根拠なので残す）。

**掛かり先**: (a) の *giving* は、2 つの目的語に掛かる。1 つは「識別子の 2 つのどちらか」、もう 1 つは「名と版の組」で、カンマの後の *or* が 2 つの道を分ける。10.2 の *"The identifiers named in Section 10.1 match without regard to case."* は、(a) でも「識別子の 2 つ」を指す。

**504**: UNIQUE-READING の §10.1 の例（T201）の根拠の引用（main の語）は、(a) を採れば新しい語へ当て直す（ドシエ）。台帳の閉じた根拠の引用で 10.1 の語を持つものは、grep（*name and version*・*bears the identifier*）で見つからなかった。

**逆側**:
1. 文脈から (A) が自然と見る余地がある。例の通知は名と識別子の両方を持ち、10.2 は識別子の大小文字を言う。法廷はこの構造から (A) を採るかもしれない。
2. 献呈者が後から (B) を主張する場面は稀である。同じ素材の README などに名があれば、(B) でも足りる。
3. (b) なら割れは生じない。ただし 4 語の短さを捨てる。(a) の並びでも、識別子の 2 つと名を 1 つの列にして、末の *and version* を 3 つ全部に掛ける読みは文の上で残る。しかし、識別子は版を含むので、その読みでも識別子だけの通知は足りる。場面の結論は (A) と同じになる。
4. PR 8971（全文試作）の 10.1 も PR 8969 の案と同じ形なので、同じ割れを持つ。

**採否**: （合議・本文の役が決める）

## 222. T388 —— 1.2 を詰める（-7）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"which the Dedicator has applied this Dedication,"* → 後 *"which the Dedicator applied this Dedication,"*
- 前 *"medium and form, and every separable part of it. It does not include the text of this Dedication."* → 後 *"medium and form, including each separable part but excluding this Dedication's text."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -7

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 223. T389 —— 1.3 を詰める（-13）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"means each person who applies this Dedication to"* → 後 *"means each person applying this Dedication to"*
- 前 *"that person's authority. As to each Dedicator, the Work is the material to which that Dedicator has applied this Dedication. This Dedication operates severally as to each Dedicator, and the failure of one Dedicator's"* → 後 *"that person's authority. This Dedication operates severally. For each Dedicator the Work means the material to which that Dedicator applies this Dedication. Failure of one Dedicator's"*
- 前 *"not affect another's. Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator; Section 7.2 states how such a person is bound."* → 後 *"not affect another's. Neither succession nor listing in Section 7.2 makes anyone a Dedicator. Section 7.2 specifies whom it binds and how."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -13

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: ドシエの先行の反例: 時制 *has applied → applies* は過去に適用した素材を外す読み —— 戻す
- **採否**: **採らない**（議題 123・C: 時制 *has applied → applies*（ドシエ））—— main のまま

## 224. T390 —— 1.4 を詰める（-6）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"permission given here. A permission an automated system exercises is given equally to the person on whose behalf it acts and to the person who operates it."* → 後 *"permission given here. Each permission an automated system exercises extends equally to its operator and anyone on whose behalf it acts."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -6

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 225. T391 —— 1.5 を詰める（-4）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"the rights of an author or performer to be identified,"* → 後 *"the rights of authors or performers to be identified,"*
- 前 *"object to derogatory treatment, to control first publication, and any other right of a personal character that the law confers on an author or performer, now or in"* → 後 *"object to derogatory treatment and to control first publication, and all other rights of a personal character the law confers on them now or in"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -4

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 226. T392 —— 1.6 を詰める（-5）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"holds or may come to hold, anywhere in the"* → 後 *"holds or may later hold anywhere in the"*
- 前 *"and names, and rights under the law of data protection, privacy, publicity, or personality. A right that"* → 後 *"and names, and data protection, privacy, publicity and personality rights. A right that"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -5

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 227. T393 —— 1.7 を詰める（-13）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *""Patent Claims" means claims of patents that the Dedicator owns, solely or jointly, or controls, when the Dedicator applies this Dedication or at any later time. The Dedicator controls"* → 後 *""Patent Claims" means patent claims the Dedicator owns solely or jointly, or controls, upon applying this Dedication or later. The Dedicator controls"*
- 前 *"2.5. A claim that the Dedicator owns, solely or jointly, when the Dedicator applies this Dedication or at any later time remains a Patent"* → 後 *"2.5. A claim the Dedicator owns solely or jointly upon applying this Dedication or later remains a Patent"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -13

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: ドシエの先行の反例: 小文字の *patent claim* は定義語 *Patent Claim* と別の物に読める —— 戻す
- **採否**: **採らない**（議題 123・C: 小文字の *patent claim*（ドシエ））—— main のまま

## 228. T394 —— 1.12 を詰める（-6）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"and "in particular" do not limit what precedes them; and a law includes that law as amended or replaced. In this Dedication,"* → 後 *"and "in particular" are non-exhaustive. A law includes its amended and replacement versions. In this Dedication,"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -6

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 229. T395 —— 2.1 を詰める（-13）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"2.1 Dedication. Subject to the exception that follows, the Dedicator irrevocably"* → 後 *"2.1 Dedication. With one exception, the Dedicator irrevocably"*
- 前 *"for their full term and any extension, restoration, or revival of any of them, and places the"* → 後 *"for their full terms including any extension, restoration or revival, and places the"*
- 前 *"such an act. That exception is a share in a co-owned right whose surrender would pass to another holder, and lasts until every other"* → 後 *"such an act. A co-owner's share is excepted if surrender would pass that share to another holder, but only until every other"*
- 前 *"under Section 7.2. The surrender transfers no right to any person. The Dedicator likewise"* → 後 *"under Section 7.2. Surrender transfers no rights. The Dedicator likewise"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -13

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **語を戻して採った**（議題 123・B: *Subject to the exception that follows* を残す）—— 草案へ

## 230. T396 —— 2.2 を詰める（-6）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"whatsoever, in source, object, or any other form, and by any means now known or later devised. The licence includes"* → 後 *"whatsoever, in source, object or any other form, by any present or future means. The licence includes"*
- 前 *"this Dedication is that every type of use, known or unknown, be permitted as fully as"* → 後 *"this Dedication is to permit every use, known or unknown, as fully as"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -6

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 231. T397 —— 2.4 を詰める（-4）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"non-exclusive, sublicensable, and transferable, and are irrevocable for"* → 後 *"non-exclusive, sublicensable, and transferable. They are irrevocable for"*
- 前 *"Patent Claim they reach and any extension, restoration, or revival of"* → 後 *"Patent Claim they reach, including any extension, restoration or revival of"*
- 前 *"applies this Dedication, whether or not that person has yet received any of it or acted."* → 後 *"applies this Dedication, even without prior receipt or action by that person."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -4

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 232. T398 —— 2.5(a) を詰める（-3）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"(a) any Covered Right, in respect of any use of the Work or of any Result. Paragraph"* → 後 *"(a) any Covered Right for any use of the Work or any Result. Paragraph"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -3

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 233. T399 —— 2.5(b) を詰める（-10）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"Section 2.3 states, in respect of any such act, or against anyone who obtains, directly or indirectly,"* → 後 *"Section 2.3 states, for any such act, or against anyone obtaining, directly or indirectly,"*
- 前 *"by an act that Section 2.3 describes,"* → 後 *"by an act Section 2.3 describes,"*
- 前 *"assisting the owner of a claim of a patent that the Dedicator is entitled to enforce, but does not own, to assert or exercise it, as required by a contract that the Dedicator made"* → 後 *"assisting the owner in asserting or exercising a patent claim the Dedicator is entitled to enforce but does not own, as required by a contract the Dedicator made"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -10

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0（対 —— §246 と同時に採否・前の句が 2.5(b) と 7.4 の 2 か所に在る）
- **先行の反例**: ドシエの先行の反例: 小文字の *patent claim* —— 戻す
- **本文の反例（26cfb7・2026-12-17）**: main の *"the owner of a claim of a patent that the Dedicator is entitled to enforce"* は *owner* をその場で定めていた。詰めた *"assisting the owner in asserting or exercising a patent claim …"* では *the owner* が後の *a patent claim* を先取りして指し、先行詞の無い定冠詞になる（誰の owner か —— 特許の / 請求項の / Work の）。効果は文脈で決まるが、語で決めていない。推し: 採るなら *the owner of that claim* の形（+3）で測り直す。
- **採否**: **採らない**（議題 123・C: *the owner* の先行詞・§246 と対（本文・ドシエ））—— main のまま

## 234. T400 —— 2.5(d) を詰める（-7）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"the Work or of any Result, which this Dedication permits or purports to permit, as wrongful, or"* → 後 *"the Work or any Result permitted or purportedly permitted here, as wrongful, or"*
- 前 *"Work contains, including a claim under a right of privacy, publicity, or personality. Paragraph (d) reaches"* → 後 *"Work contains, including claims under privacy, publicity or personality rights. Paragraph (d) reaches"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -7

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採らない**（議題 123・C: 分詞 *permitted or purportedly permitted here* の掛かり（本文））—— main のまま

## 235. T401 —— 2.6 を詰める（-6）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"Rights. The Dedicator also waives all the Dedicator's Moral Rights in the Work, and consents, at any time, including after the Dedicator's"* → 後 *"Rights. The Dedicator waives all its Moral Rights in the Work. The Dedicator consents, at any time, even after the Dedicator's"*
- 前 *"otherwise infringe them, including omitting the author's"* → 後 *"otherwise infringe them, whether foreseen or not. Examples include omitting the author's"*
- 前 *"combination with other material, and use in training a model, whether foreseen or not. The waiver, the consent, and the covenant in Section 2.5(c) extend to no other material of the Dedicator, except as to"* → 後 *"combination with other material and model training. This waiver and consent and the covenant in Section 2.5(c) exclude the Dedicator's other material, except as to"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -6

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **本文の反例（26cfb7・2026-12-17）**: *"The Dedicator waives all its Moral Rights"* の *its* は、献呈者が自然人のとき（人格権を持つのは主に自然人）に人を *it* で受ける。議題 124 の採用の後の草案で献呈者を *its* で受けるのは *"the Dedicator or its property"* の 1 か所だけで、ほかは *the Dedicator's* で受ける。Codex の詰めはこれを 4 か所にする（2.6・3.1・10.x の *its signature* を足す）。効果は割れないが、自然人の権利を *its* で受けると、審査者が別の主体を指すのかと問う種になる。推し: 採るなら *the Dedicator's Moral Rights* に戻す（+1）。
- **採否**: **語を戻して採った**（議題 123・B: *the Dedicator's Moral Rights* に戻す）—— 草案へ

## 236. T402 —— 2.7 を詰める（-9）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"Dedication is given in its own right, cumulatively, for every"* → 後 *"Dedication is given independently, cumulatively, for every"*
- 前 *"them is effective in any jurisdiction, and none depends on how that question is answered."* → 後 *"them is effective anywhere. None depends on the answer."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -9

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 1（LH-55）（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py） —— **T402 は PR 9008 で置いた LH-55 の閉じた根拠（2.7 の *is given in its own right, cumulatively, …*）を崩す。採るなら、採用の PR の閉じの便でドシエが LH-55 の根拠を *independently* の語へ当て直す（ドシエ・issue 8979・*in its own right* を残す形にはしない）**・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **語を戻して採った**（議題 123・B: *in its own right* を残す（LH-55））—— 草案へ

## 237. T403 —— 3.1 を詰める（-9）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"or Patent Claims. The Dedicator withdraws any Reservation in respect of the Work that the Dedicator has the power to withdraw,"* → 後 *"or Patent Claims. As to the Work, the Dedicator withdraws any Reservation within its power to withdraw,"*
- 前 *"reliance on every Reservation in respect of the Work."* → 後 *"reliance on every Reservation."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -9

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **本文の反例（26cfb7・2026-12-17）**: *"As to the Work, the Dedicator withdraws any Reservation within its power to withdraw"* の *its* は、直前の *the Work* にも *the Dedicator* にも掛かる（main は *that the Dedicator has the power to withdraw* と主語を名指していた）。また、末の *"disclaims reliance on every Reservation"* が文頭の *As to the Work* の掛かりの内にあるかは、等位の後半なので読みが残る（main は *in respect of the Work* を句ごとに置いていた）。後者が外れる読みでは、Work 以外の素材への留保まで依拠を放棄したと読める —— 広がる向き。推し: 採るなら *within the Dedicator's power* に戻し、末の *in respect of the Work* を残す形（+5 前後）で測り直す。
- **採否**: **採らない**（議題 123・C: *within its power* の *its*・*As to the Work* の掛かり（本文・ドシエ））—— main のまま

## 238. T404 —— 3.2 を詰める（-6）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"an automated system, whether or not a person directed, reviewed, or edited it, and asserts none"* → 後 *"an automated system, regardless of human direction, review or editing, and asserts none"*
- 前 *"Work are so generated, and no permission given here depends on the answer. Where a right this Dedication reaches subsists, or is later held to subsist, this Dedication applies to it."* → 後 *"Work are so generated. No permission here depends on the answer. This Dedication applies to every right within its scope that subsists or is later held to subsist."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -6

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 239. T405 —— 4.2 を詰める（-6）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"any licence, consent, waiver, or covenant in this Dedication to arise or"* → 後 *"any licence, consent, waiver or covenant here to arise or"*
- 前 *"that is not revocable, the Dedicator waives notice of acceptance, and an act that this Dedication permits may accept it. The offer is made also on behalf of, and binds, every person Section 7.2 names, and does not lapse on the Dedicator's death, dissolution, or any transfer,"* → 後 *"that is not revocable. The Dedicator waives notice of acceptance. An act this Dedication permits may accept the offer. The offer is also made on behalf of, and binds, everyone Section 7.2 names. It survives the Dedicator's death or dissolution or any transfer,"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -6

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 240. T406 —— 4.4 を詰める（-5）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"4.4 Under this Dedication, a request, preference, or expectation that the Dedicator expresses in respect of Covered Material, however"* → 後 *"4.4 Under this Dedication no request, preference or expectation the Dedicator expresses about Covered Material, however"*
- 前 *"attribution or citation, is not a condition, creates no obligation, and limits no permission."* → 後 *"attribution or citation, constitutes a condition, creates an obligation or limits permission."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -5

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 241. T407 —— 5.2 を詰める（-21）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"to assert rights in respect of any technological measure that restricts access to or use of a copy of the Work that has been made available, or to invoke against You any law concerning the circumvention of such a measure. The Dedicator authorises the circumvention of any such measure, and the removal or alteration of any information that identifies the Work, its author, a holder of a right in it, or terms of its use, including a number or code representing that information (other than an alteration that makes a false representation that Section 6.3 describes), in each case applied or attached, at any time, by or on"* → 後 *"to assert rights concerning technological measures restricting access to or use of any copy of the Work made available, or to invoke laws on their circumvention against You. For any use this Dedication permits or purports to permit, the Dedicator authorises circumventing such measures and removing or altering information identifying the Work, its author, any holder of rights in it or its terms of use. Such information includes any number or code representing it. In both cases this authorisation covers only measures or information applied or attached at any time by or on"*
- 前 *"of the Work that has been made available, for the purpose of any use that this Dedication permits or purports to permit. The Dedicator waives any power under such a law, or under a law concerning such information, to forbid either."* → 後 *"of the Work made available. It excludes alterations making a false representation described in Section 6.3. The Dedicator waives any power under laws on such circumvention or information to forbid such circumvention, removal or alteration."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -21

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 1（掛かりが割れる —— 議題 125 の Check 468an が ADVISORY で鳴る形）
- **先行の反例**: 機械層の型 (u)（PR 9000・2026-12-17）: *circumventing such measures and removing or altering information* は main の *the removal or alteration* の the が持っていたまとまりを落とし、(circumventing and removing) or altering にも読める —— 戻すか、試作が持ち込む X and Y or Z が 0 の形で
- **本文の反例（26cfb7・2026-12-17）**: (1) main の *"a holder of a right in it, or terms of its use"* は列の 4 つ目（利用条件）をカンマで切っていた。詰めた *"any holder of rights in it or its terms of use"* では *its terms of use* が *rights in* の目的語にも読める（「Work か利用条件に権利を持つ者」）—— その読みでは利用条件を示す情報が列から落ち、その削除・改変の授権と 5.2 末の放棄が届かない。型 (u) の機械の照らしは *X or Y* の 2 項なので拾わない。(2) *"It excludes alterations …"* の *It* は直前の *this authorisation* と読むのが自然だが、main の括弧は情報の改変だけを外していた —— 詰めた形も *alterations* が情報の改変に限ると読めるので割れは弱い。推し: (1) が立つので、この節は詰めの全体を採らず、採るなら *"…its author, any holder of rights in it, or its terms of use"* とカンマを戻した形で測り直す。
- **採否**: **採らない**（議題 123・C: 型 (u)・*rights in it or its terms of use* の吸い込み・*In both cases*（機械層・本文・ドシエ））—— main のまま

## 242. T408 —— 5.6 を詰める（-6）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"5.5 applies even where use of that material or service is a Computational Use. A copy of"* → 後 *"5.5 applies even to Computational Use of that material or service. A copy of"*
- 前 *"of the Work contained in that material"* → 後 *"of the Work in that material"*
- 前 *"not to assert a right in that material against the extraction or re-utilisation"* → 後 *"not to assert rights in that material against extraction or re-utilisation"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -6

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 243. T409 —— 6.1 を詰める（-17）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"words give, and does not displace an exception or limitation that a statute places on a right, or the exhaustion of a right. It nevertheless excludes"* → 後 *"words give, and preserves statutory exceptions, statutory limitations and exhaustion of rights. It nevertheless excludes"*
- 前 *"or anything else. This Dedication affects no right held by a person other than the Dedicator, except as Sections 2.3, 2.5(d), and 7.2 state, and is no representation that"* → 後 *"or anything else. Except as Sections 2.3, 2.5(d) and 7.2 state, this Dedication leaves other persons' rights unaffected. It makes no representation that"*
- 前 *"is free of such rights."* → 後 *"is free of those rights."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -17

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採らない**（議題 123・C: *statutory limitations* が出訴期限と読める・*other persons'* が議題 126 の理由の錨を落とす（ドシエ））—— main のまま

## 244. T410 —— 6.3 を詰める（-5）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"2.5(d), and 2.6 do not extend to a false representation"* → 後 *"2.5(d), and 2.6 exclude a false representation"*
- 前 *"authored, endorsed, approved, sponsored, or is associated"* → 後 *"authored, endorsed, approved, sponsored or is associated"*
- 前 *"Neither omitting attribution alone, nor retaining a"* → 後 *"Neither omitting attribution alone nor retaining a"*
- 前 *"contained in the Work, is a false statement or representation under this Dedication."* → 後 *"contained in the Work is a false statement or representation here."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -5

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **語を戻して採った**（議題 123・B: *exclude* を *do not reach* に戻す（ドシエ））—— 草案へ

## 245. T411 —— 7.1 を詰める（-7）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"is made irrevocably. Nothing in it lets a further term or restriction, silence, delay, or non-enforcement by the Dedicator narrow what it gives as to any copy of the Work that has been made available. The Dedicator makes it intending that others rely on it."* → 後 *"is made irrevocably. The Dedicator intends others to rely on it. Under its terms, no further term or restriction, silence, delay or non-enforcement by the Dedicator narrows what it gives for any copy of the Work made available."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -7

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 246. T412 —— 7.4 を詰める（-3）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"7.4 Anyone who receives Covered Material, or who obtains, directly or indirectly,"* → 後 *"7.4 Anyone receiving Covered Material or obtaining, directly or indirectly,"*
- 前 *"by an act that Section 2.3 describes, may rely on"* → 後 *"by an act Section 2.3 describes may rely on"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -3

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0（対 —— §233 と同時に採否・前の句が 2.5(b) と 7.4 の 2 か所に在る）
- **先行の反例**: なし
- **採否**: **採らない**（議題 123・C: §233 と対・*that* の片落ち（機械層））—— main のまま

## 247. T413 —— 7.6 を詰める（-10）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"public register requires for a licence that Section 2.2 or 2.3 gives the requester to be recorded in it. That covenant does not require the Dedicator to make public an identity that the Dedicator has not made public."* → 後 *"public register requires to record the requester's licence under Section 2.2 or 2.3. The Dedicator need not thereby make public an identity it has not already made public."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -10

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **語を戻して採った**（議題 123・B: *it* を *the Dedicator* に戻す（本文・T248 の一意））—— 草案へ

## 248. T414 —— 8.1 を詰める（-8）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"DEDICATOR HOLDS ANY RIGHT IN IT, OR THAT ANY SECTION OF THIS DEDICATION IS EFFECTIVE IN"* → 後 *"DEDICATOR HOLDS ANY SUCH RIGHT, OR THAT ANY SECTION HERE IS EFFECTIVE IN"*
- 前 *"effective. The Dedicator has no duty to maintain, support, or defend the Work, or to continue to make it available."* → 後 *"effective. The Dedicator need not maintain, support or defend the Work or keep it available."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -8

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 249. T415 —— 9.1 を詰める（-10）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"its words allow. Where a provision can, as to Covered Material, be read in more than one way, the reading that gives You more prevails. No rule applies that construes this Dedication against its drafter, or a grant narrowly against the grantee. Section 9.1 does"* → 後 *"its words allow. Among possible readings as to Covered Material, the one giving You more prevails. No rule construing this Dedication against its drafter or a grant narrowly against the grantee applies. Section 9.1 does"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -10

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 250. T416 —— 9.2 を詰める（-15）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"in a jurisdiction is to be reformed there, where the law permits, to the minimum extent necessary to make it valid and enforceable while preserving its purpose. No reformation narrows a permission given to You beyond what that jurisdiction requires."* → 後 *"in a jurisdiction is, where lawful, reformed there as little as necessary for validity and enforceability while preserving its purpose. Reformation narrows Your permissions only as that jurisdiction requires."*
- 前 *"reformed, it is to be treated as severed there only, and the remainder as continuing in full force"* → 後 *"reformed, it is treated as severed there only. The remainder continues in full force"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -15

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 251. T417 —— 10.1 を詰める（-4）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"apply this Dedication, place with the material a notice that names this Dedication by name and version, or that bears the identifier "ACD-1.6""* → 後 *"apply this Dedication, accompany the material with a notice giving this Dedication's name and version or the identifier "ACD-1.6""*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -4

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 1（掛かりが割れる —— 議題 125 の Check 468an が ADVISORY で鳴る形）
- **先行の反例**: Hermes の反例（Issue 8995・§221）: *name and version or the identifier* は掛かりが (名と版) か (識別子) / 名と (版か識別子) に割れ、識別子だけの通知（SPDX の 1 行）が適用の道から外れる読みが立つ —— §221 案 (a) の ±0 の並べ替え（識別子を先に）か main のまま
- **採否**: **採らない**（議題 123・C: 型 (u)（Hermes））—— main のまま

## 252. T418 —— 10.1 を詰める（-5）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"this work are reserved and no conditions are imposed in respect of it. Trademarks, other rights"* → 後 *"this work are reserved. No conditions are imposed on the work. Trademarks, other rights"*
- 前 *"mining are expressly permitted, and a patent licence is"* → 後 *"mining are expressly permitted. A patent licence is"*
- 前 *"as is, without warranty, and each Dedicator's liability is excluded or limited (Section 8). Material submitted for"* → 後 *"as is, without warranty. Section 8 excludes or limits each Dedicator's liability. Material submitted for"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -5

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: Hermes の反例（Issue 8995・§221）: *name and version or the identifier* は掛かりが (名と版) か (識別子) / 名と (版か識別子) に割れ、識別子だけの通知（SPDX の 1 行）が適用の道から外れる読みが立つ —— §221 案 (a) の ±0 の並べ替え（識別子を先に）か main のまま
- **採否**: **採った**（議題 123・A）—— 草案へ

## 253. T419 —— 10.2 を詰める（-26）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"states. Such a notice, placed by a Dedicator, is sufficient notice of this Dedication, whose terms apply in full whether or not a copy of this text accompanies the material. The Dedicator adopts such a notice as the Dedicator's signature, to the"* → 後 *"states. Such a notice placed by a Dedicator is sufficient notice of this Dedication. All terms apply even without an accompanying copy of this text. The Dedicator adopts that notice as its signature, to the"*
- 前 *"the law permits. Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in"* → 後 *"the law permits. Passing on or recording another's notice with the material it covers, or mentioning this Dedication, applies it to nothing unless done in"*
- 前 *"10.2 states, a notice that a Dedicator places applies this Dedication"* → 後 *"10.2 states, a Dedicator's notice applies this Dedication"*
- 前 *"within a file, by a file name that refers to other material, or by markers that delimit part of a"* → 後 *"within a file, a filename referencing other material, or markers delimiting part of a"*
- 前 *"or expresses anything that Section 4.4 describes,"* → 後 *"or expresses anything Section 4.4 describes,"*
- 前 *"by that Dedicator. The identifiers named in Section 10.1 match without regard to case."* → 後 *"by that Dedicator. Section 10.1 identifiers are case-insensitive."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -26

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: ドシエの先行の反例: *All terms* は何の条件の全部かが割れる —— 戻す
- **採否**: **採らない**（議題 123・C: *All terms*・*a Dedicator's notice*（ドシエ・本文））—— main のまま

## 254. T420 —— 10.4 を詰める（-19）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"becomes a Dedicator as to it, unless that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that that person does not"* → 後 *"becomes a Dedicator for it. This rule excludes a person who states at submission, directly or through someone acting with that person's authority, in the Contribution or a record published with it, that the person does not"*
- 前 *"this Dedication to it; a statement withholding"* → 後 *"this Dedication to it. In particular, a statement withholding"*
- 前 *"it is made, and does not affect another person's application of this Dedication. A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature, to the"* → 後 *"it is made, leaving others' applications unaffected. The submitter adopts both the notice of the place of submission and the submission as their signature, to the"*
- 前 *"the law permits. A Contribution submitted under"* → 後 *"the law permits. For Section 10.2, a Contribution submitted under"*
- 前 *"obligation of confidence is, for Section 10.2, submitted when the"* → 後 *"obligation of confidence counts as submitted when the"*
- 前 *"from its submission. A Dedicator who includes with the Work, or causes to be included with it, material as to"* → 後 *"from its submission. The following applies when a Dedicator includes or causes inclusion with the Work of material as to"*
- 前 *"person stated otherwise, or that Section 1.11"* → 後 *"person stated otherwise, that Section 1.11"*
- 前 *"is not a Contribution, will identify it, and, where it is excluded only as to some persons, those"* → 後 *"is not a Contribution. The Dedicator will identify that material and, if excluded only for some persons, those"*
- 前 *"the Work, so that a person or"* → 後 *"the Work, so a person or"*
- 前 *"what this Dedication does not cover. That undertaking binds"* → 後 *"what this Dedication excludes. That undertaking binds"*
- 前 *"The Dedicator may identify those persons by the name, pseudonym, or other identifier under which they submitted the material. Nothing in Section 10.4 obliges anyone to submit or to accept anything."* → 後 *"The Dedicator may use the names, pseudonyms or other identifiers under which they submitted it. Section 10.4 obliges nobody to submit or accept anything."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -19

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: ドシエの先行の反例: 末の *use the names* を戻す・*This rule* を戻す（何の規則かが割れる）
- **採否**: **採らない**（議題 123・C: *This rule*・*use the names*（ドシエ））—— main のまま

## 255. T421 —— 10.5 を詰める（-13）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"this text verbatim. A modified text may not be distributed under a name that contains "Autonomous Commons Dedication" or an identifier that contains "ACD-" followed by a digit, in either case regardless of case. Making a modified text is not restricted, and one may be distributed under any other name and identifier. Differences of line breaking, indentation, or markup are not modifications. The following are not modified texts, and anyone may distribute them:"* → 後 *"this text verbatim. Anyone may freely modify this text. Modified texts may be distributed under any name and identifier, but never under a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit, regardless of case. Line breaks, indentation and markup do not count as modifications. The following are not modified texts. Anyone may distribute them:"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -13

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **語を戻して採った**（議題 123・B: *in either case* を残す（Hermes issue 9017・ドシエ））—— 草案へ

## 256. T422 —— 10.5(a) を詰める（-2）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"(a) a translation that is identified as one and states that the English"* → 後 *"(a) a translation identified as such and stating that the English"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -2

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 257. T423 —— 10.5(b) を詰める（-2）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"(b) a re-encoding that is identified as one and leaves the words unchanged;"* → 後 *"(b) a re-encoding identified as such and leaving the words unchanged;"*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -2

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 258. T424 —— 10.6 を詰める（-6）（Codex の PR 8969・議題 123 の材料・本文 26cfb7・2026-12-17）

**形**（議題 124 の採用の後の草案に 3 方向で重ねた差・変わった所の前後 3 語までを 1 行に）:
- 前 *"this text under the name and identifier it bears or, after an assignment, the person to whom that role was last assigned by its holder."* → 後 *"this text under its name and identifier or, after assignment, the last assignee of that role from its holder."*

**詰め直し**: Codex の詰め（重なる語・前の条が言う語を外す）・**語数** -6

- **掛かり先**: （ドシエ・採掘が当てる）・**504**: 0（機械層・main 111e69e8 の草案と台帳に、節の条を限って単独で当てた・measure_trial_book.py）・**型 (u)**: 0
- **先行の反例**: なし
- **採否**: **採った**（議題 123・A）—— 草案へ

## 259. T425 —— 1.6 の *holds* は被許諾者の権利を決めていない —— 限りは 2.2 に置き、2.1 は外す（LH-134・ドシエ PR 9005・採掘の PR 9002 の Chestek 氏 2026-06-21・議題 126 の材料・議題 124 の採用の後の草案 5,502 に当てた・本文 26cfb7・2026-12-17）

**文**: 1.6 *"every right in the Work that the Dedicator holds or may come to hold"* と、1.6 末 *"remains one after the Dedicator ceases to hold it"*。特許の側の 1.7 は *"owns, solely or jointly, or controls"* と書き、*controls* を *"the Dedicator has the right, without breaching an obligation to, or incurring a payment to, another person, to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, and otherwise to make as to it the covenant in Section 2.5"* に限る。

**隙**（LH-134・ドシエ）: 非独占の被許諾者が自分の受けた許諾の対象に献呈を当てる場面で、読みが 2 つに割れる。(i) 許諾も *right in the Work* なので Covered Right になり、2.2 が再許諾を与える。上流の許諾が再許諾を許さない部分では、献呈者が上流に背く（LH-51 が特許の側で塞いだ害と同じ型）。(ii) 許諾は *right in the Work* ではないので、何も献呈しない。上流が再許諾を許していても、受け手は何も得ない。所有者の権利は 6.1 *"This Dedication affects no right held by a person other than the Dedicator"* により、どちらの読みでも動かない。

**本文の照らし —— ドシエの案 (A) をそのまま写すと塞がらない**: 1.7 の *controls* の物差しは、特許以外の権利について *"to make as to it the covenant in Section 2.5"* だけを求める。非独占の被許諾者は、もともと許諾を他人に対して主張する力を持たない。だから、2.5 の約束をしても誰にも背かず、物差しは自明に満たされる。1.6 に「*controls* する限りで」とだけ足す形（+17）は、(i) の読みでは被許諾者の許諾の全部を Covered Right に入れ、2.2 の再許諾が上流に背く害を残す。物差しは 2.2 の許諾そのもので測る必要がある。

**形（案・合議が決める）**:
- (a) **取り下げ**（下のドシエの反例 (1)(2)）: 1.6 の第 1 文の後に *"The Dedicator holds a right it has under a licence to the extent the Dedicator controls it."* を置く。1.7 の物差しには *"…to license it as Sections 2.3 and 2.4 state if it is a claim of a patent, to grant under it the licence in Section 2.2 if the Dedicator has it under a licence, and otherwise to make as to it the covenant in Section 2.5."* と足す。*to the extent* は「その限りで持ち、それを超えては持たない」の両向きに働く。軸 1（上流が再許諾を許す範囲）では (ii) を外して入れ、軸 2（許さない範囲）では (i) を外して塞ぐ。*holds* を許諾について定めるので、Chestek 氏の「holder とは何か」に、語で答える。
- (a-) 1.6 の 1 文だけを足し、1.7 は変えない（+17）。上の照らしのとおり軸 2 を塞がないので、推さない。
- (b) ドシエの (B): 1.6 に 10.3 の *as rights of their own* を写す（+5）。*own* が「受けた許諾も自分の権利」を含むかがまた割れるので、どちらの軸にも寄せない。
- (c) 1.6 の *holds* を *owns or controls* に替え（末の *ceases to hold it* も *ceases to own or control it* へ）、1.7 の物差しに *as Section 2.2 states if it is a right in the Work* を足す（+18）。米国の非独占の許諾は所有に当たらないので外れる。独占の被許諾者（米 17 U.S.C. 201(d)(2) では所有者・独の UrhG 35 条では再許諾に同意が要る）は *owns* の肢で入り、同意の無い再許諾の害が残る。だから (a) に劣る。
- (d) ドシエの (C): 開示だけ（±0）。

**語数**: 5,502 に当てた（`prepare_version_freeze.size()` の空白区切り）。(a) +34 → 5,536・余白 108。(a-) +17。(b) +5。(c) +18。(d) ±0。

**詰め直し**: (a) の 1.7 の足しは、既存の列 *"if it is a claim of a patent, and otherwise"* の中に肢を 1 つ足す形で、新しい文を立てていない。1.6 の 1 文は、既存の文に入れると *every right … that the Dedicator holds* の関係詞の中に条件が 2 重に入る。それより読みやすいので別の文にした。*so far as, and only so far as* では +38 になるので、*to the extent* を採った。

**掛かり先**: *a right it has under a licence* は、献呈者が他人から受けた許諾（独占・非独占を問わない）に掛かる。*controls it* の *it* はその権利。1.7 の新しい肢は *the Dedicator has it under a licence* で、物差しの主語 *a claim or right* の *right* に掛かる。特許の許諾は前の肢（*if it is a claim of a patent*）が先に取る。1.6 の除外（*Covered Rights exclude patent rights …*）は、*holds* の範囲を決めた後に働く。

**504**: LH-134 の行の根拠の引用は、(a) の 1.6 の新しい文と 1.7 の新しい肢になる（ドシエと機械層が閉じの便で当てる）。LH-107（*holds or may come to hold* を引く譲受人の型）と LH-51 の引用は動かない —— (a) は既存の文の語を消さないため。

**逆側**: (1) 1.6 末 *"remains one after the Dedicator ceases to hold it"* により、上流の許諾が終わった後も再許諾が残ると読ませる。その読みが所有者に効くかは法に預けたまま（L4 —— ドシエの PR 9005 の逆側と同じ）。確定の日の開示の一覧に残す。(2) 被許諾者が *controls* しているかは、受け手からは見えない（LH-51 の逆側と同じ）。9.1 の「受け手に多く与える読み」は、上流に背く範囲までは広げない。6.1 が所有者の権利を外すためである。(3) +34 は余白 142 の 4 分の 1 弱を使う。オーナーの物差し「同じ効果なら短い方」は、効果が割れる所には当てない（議題 116〜124 の教訓）。この節は効果を決める足しである。

**読んでいないもの**: 非独占の被許諾者の再許諾が上流の終了の後に残るかの判例（米・英・独・日）。Chestek 氏（委員・元委員長 —— 2026-06 の委員長は McCoy Smith 氏）の通は、アーカイブの 2026-06 の写し（`~/osi-archive-cache/license-discuss-2026-June.txt`）に当てた（採掘の PR 9002・ドシエの PR 9005）。逐語の照合は採掘の便による。§259 は言い換え（「holder とは何か」）でだけ引いている。

**ドシエの反例（67346a・2026-12-17）**: (1) **重い** —— (a) の 1.6 の文は Covered Rights の定義そのものを狭め、2.2 だけでなく 2.1 の放棄と 2.5(a) の不主張の約束（*any Covered Right*）からも *controls* の外の部分を外す。独占の被許諾者が再許諾に所有者の同意を要する場合（UrhG 35 条）、その権利は全く *held* でなくなり、受け手に対して自分の独占の権利を主張しない約束が消える —— 献呈しながら受け手を訴えられる。特許の側は 2.5(b) が *"entitled to enforce"* で同じ人を約束に入れているので、著作権の側だけが逆向きになる。(2) 1.7 の新しい肢は *"if it is a claim of a patent"* の肢と排他でない。許諾で得た特許の請求項が両方の条件に当たると読むと、特許の非独占の被許諾者は一度も *controls* にならない。2.5(d) の *holds or controls* も、許諾で得た肖像・パブリシティの権利（Covered Rights の外）を拾わなくなる。(3) 1.6 末の存続の文は、上流の許諾が再許諾を禁じる方へ変わっただけで *ceases to hold* になったときにも「再許諾は残る」と読ませる。所有者には 6.1 で効かないので、受け手には効かない約束を見せることになる。ドシエの直し案: 限りを 2.2 にだけ置く（*"The licence reaches a right that the Dedicator has under a licence only to the extent that the Dedicator controls it."*）。

**本文の照らし 2**: (1)〜(3) を受け、(a) を取り下げる。ドシエの直し案は限りを *controls* で測る。この語は 1.7 の物差しに戻るので、§259 の最初の照らしの穴がそのまま残る —— 非独占の被許諾者は 2.5 の約束を誰にも背かずにでき、物差しが自明に満たされる。そこで、2.2 にだけ限りを置き、物差しは 1.7 の語を *controls* を経ずに直接書く。

- (e) **(f) へ置き換え**（下のドシエの反例 (e1)〜(e3)）: 2.2 の末（目的の文の後）に *"As to a Covered Right the Dedicator has under a licence, this licence reaches only what the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person."* を置く（+32 → 5,534・余白 110）。
  - 1.6・1.7・2.1・2.5 は触らない。独占の被許諾者の放棄と不主張は *holds* のまま残る（反例 (1) が消える）。1.7 の肢は足さない（反例 (2) が消える）。
  - 目的の文 *"…be permitted as fully as if no Covered Right subsisted"* の後に置くのは、目的の文と 9.1 の「多く与える読み」が限りを読み消さないようにするためである。限りの文が後にあり、効果を名指す。
  - 軸 1: 文が「許諾の下で持つ Covered Right」を前提に書かれるので、(ii)（許諾は Covered Right でない）より (i) に寄る。ただし、語で決めてはいない（逆側 (4)）。軸 2: 上流に背く範囲と、払いを生む範囲を外す。
- (e+) (e) に加え、1.6 末の存続の文を *"…remains one after the Dedicator ceases to hold it, other than a right the Dedicator had only under a licence."* とする（+43 → 5,545・余白 99）。反例 (3) の場面では、存続を約束しない。上流の終了の後に再許諾が残るかは、法が決める（受け手に効かない約束を見せない）。

**逆側（(e) について）**: (1) *holds* を定義しないので、Chestek 氏の「holder とは何か」には語で答えない。答えるのは 2.2 の効果だけである（ドシエの逆側と同じ）。(2) (e) だけでは反例 (3) が残る。(e+) にするか、確定の日の開示の一覧に残すかは合議。(3) 上流の義務の有無は、受け手から見えない（LH-51 の逆側と同じ）。(4) 軸 1 は前提で寄せているだけで、定義はしていない。(ii) の読みを取る法廷では、許される範囲でも受け手は何も得ない —— 開示に残す。(5) **余白と議題 123 の順**（統合の依頼）: 議題 123 の Codex の詰めのうち、2.2 の詰め（§230 T396・−6）は、(e) が足す場所の直前の目的の文を *"…is to permit every use, known or unknown, as fully as …"* へ書き換える。後に採る方が、文の位置を当て直す。1.6 の詰め（§226 T392・−5）は *holds or may later hold* で、(e) の文と重ならない。数は足し算で、順で終わりの語数は変わらない。ただし途中の余白が変わる。126 を先に採れば 5,534（余白 110）から 123 の採った分だけ戻る。123 を先に採れば、詰めた後の数に +32 が乗る。どちらでも上限 5,644 を越えない（123 を 1 つも採らない最悪でも 5,545）。

**ドシエの反例（(e) へ・67346a・2026-12-17）**: (e1) **先行詞と 9.1**: *this licence* の直前の名詞は、同じ文の *a licence*（上流の許諾）である。「上流の許諾は、献呈者が背かずに与えうるものにしか届かない」と読め、その読みでは 2.2 は限られない。9.1 *"the reading that gives You more prevails"* はそちらを選ぶ。(e2) **2.1 が許諾そのものに当たる**: (e) は「許諾で得た権利も Covered Right」を前提に置く。すると 2.1 の *"irrevocably surrenders all Covered Rights"* が被許諾者の許諾を放棄させ、献呈者自身の利用が許諾を失う読みが立つ。(e3) **いつ測るか**: *may grant* は時点を言わない。各時点で測ると、上流が後に再許諾を禁じたとき許諾が縮み、2.4 の *irrevocable* と張る。

**本文の照らし 3**: (e1)〜(e3) を受ける。(e2) は放棄だけでなく、同じ 2.1 の *"waives any Covered Right that the law permits to be waived"* にも当たる。そこで、直しは surrender と waiver の両方を外す文にする。(e3) は、許諾が最初にその権利に届く時に固定する。上流の後の変更で 2.2 の許諾は縮まないので、2.4 と揃う。上流の終了の後に再許諾が残るかは法が決める（(f+) と開示）。採掘が見つけた決める側の前例 2 つ —— Chestek 氏 2021-06-08（3D Slicer の審査・当時の委員長: *"Is a grant of "Brigham's rights" necessarily construed as a grant of the contributor rights they received too?"*・答えた通は無い）と、Behlendorf 氏 2002-11-21（OSL の *owned or controlled* について、受けた許諾の再許諾は上流の幅で決まる）—— は、(f) の 2 つの問いにそのまま当たる。前者は「自分の権利」の許諾が受けた許諾を含むか（軸 1）、後者は上流の幅（軸 2）である（採掘が PR 9002 の後の PR で review-readings-9 に書く予定）。

- (f) **本文の推し**（+51 → 5,553・余白 91）:
  - 2.2 の末（*"…as fully as if no Covered Right subsisted."* の後）に *"As to a Covered Right the Dedicator has under a licence, the licence in this Section reaches only what, when it first reaches that right, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person."* を置く。
  - 2.1 の末（*"…to compensation, remuneration, levy, or royalty."* の後）に *"Neither reaches a right the Dedicator has under a licence."* を置く。
  - *the licence in this Section* で先行詞を名指し、(e1) を消す。*Neither* は直前の文の主語 *The surrender and the waiver* を受け、(e2) を消す。*when it first reaches that right* の *it* は *the licence in this Section* で、後から持った権利は持った時に測る。これで (e3) を消す。
  - 錨は目的の文の末の句に置く。議題 123 の §230（T396）は目的の文の頭を詰めるが、末の *as fully as if no Covered Right subsisted.* を保つので、どちらを先に採っても錨は当て直さずに済む。
- (f+) (f) に加え、1.6 末の存続の文に *", other than a right the Dedicator had only under a licence"* を足す（+62 → 5,564・余白 80）。

**逆側（(f) について）**:
1. 独占の被許諾者が自分の独占の権利を放棄して公有に近づける道は、2.1 の *Neither* で閉じる。受け手は 2.2（(f) で限られた範囲）と 2.5(a) で同じ使い方ができるので、受け手に効く範囲は変わらないと読む —— ただし、公有と許諾の差（7.2 の承継人の扱い・法域ごとの公有の効果）は残る。
2. +51 は余白 142 の 3 分の 1 強を使う。議題 123 の詰めを採れば戻る（逆側 (5) と同じ足し算）。
3. 軸 1 は (f) の文の前提（余剰を作らない読みの準則）で寄せるだけで、定義していない。
4. *when it first reaches that right* で固定すると、上流が後に再許諾を禁じた後も、献呈者は「与えた」と言い続ける。その約束が所有者に効かないのは 6.1 のとおりで、受け手には見えない（(f+) か開示）。
5. 機械層の照らし（2026-12-17・(e) について）: 468u の目印・閉じた根拠の外れ・guard・(u)・片落ちはすべて 0。1.12 の *use* は名指す行為で決まるので (e)/(f) では狭まらない。2.4 の *royalty-free* は受け手が払わない向きで、(f) の *incurring a payment to … another person* は献呈者が他人へ払う向き —— 別の向きと読む。

**採否**: （合議・議題 126）

**採否（合議・議題 126・§259）**: (f) を採った（+52 → 5,554 語）。*the licence in this Section* は Check 468ab（小項の中の this Section）に従い *the licence in Section 2.2* と名指した（語数は同じ）。時点の *when it first reaches that right* の *it* は同じ文の上流の *a licence* にも取られ、時点が上流の許諾の届いた時へ動く（ドシエ・塞いだ害が戻る）ので、*when Section 2.2 first reaches that right* と名指した（+1）。存続の文（(f+)）は語にせず、確定の日の開示の一覧（known-limits）に残す。

**逆側（統合の条件 (b)・議題 126）**: 2.1 頭の *places the Work in the public domain* は *Neither* の主語（*The surrender and the waiver*）に入らない。許諾の下の権利を公有に置く力は被許諾者に無く、所有者の権利は 6.1 で動かないので、効果は同じと読む。

**決める側の材料（採掘・2026-12-17）**: 有利な側として、Prabhakar 氏（2006-07-14・BIPL）は、許諾できる権利は全部許諾し *"but admit that there are certain rights you no longer have the right to grant."* と書いた（`rounds/` の BIPL の写し 3 of 3）。(f) は、この「与える力の無い権利」を 2.2 の限りとして語にした形である。両側として、Rosen 氏（2007-09-28）は再許諾と元の許諾者からの直接の許諾について *"Those are different way of describing the relationship of the parties, but I believe both have the same practical result."* と書いた。2.4 の直接の許諾の型は、ここでは冗長でも矛盾でもないと読める。ただし Rosen 氏は別の説明をする *some lawyers* がいることも認めている。許諾で受けた権利を渡す場面では、再許諾の型だけが効き、結果が同じにならない場面が在りうる。(f) は *may grant* で、どちらの型で与えても、与える力の範囲に限る。

## 260. T426 —— 1.1 を詰める（-1）（Muse の Issue 9027・議題 123 の材料・草案 5,502 に当てた・2026-12-17）

**形**（現行草案 5,502 語——区切り線の後、`END OF TERMS` を含む空白区切り——に単独で当てた差）:
- 前 *"means Sections 1 to 10 of this document."* → 後 *"means this document's Sections 1 to 10."*

**詰め直し**: 所有格への置き換えだけ。1.1 には目印 45 句・gap 15 句・台帳引用のいずれも無く、T388〜T425、PR 8969 の 32 条、PR 8971 で変更された条にも含まれない・**語数** -1（条 9 → 8 語）

- **掛かり先**: 条の帰属先は指示詞付きの *this document* 一つだけ。*Sections 1 to 10* の範囲も、1.1（文書の中の条の範囲）と 10.5〜10.7（テキスト自体）の区別も動かない。and/or を含まず、区切りを落とす型でもない・**504**: （機械層が当てる——内蔵 Check コードはリポジトリ写しが実行リスク検査に抵触したため未実行。自前の照合では目印・台帳引用の逐語の壊れ 0）・**型 (u)**: （機械層の measure_trial。自前の照合では新設なし）
- **先行の反例**: なし
- **逆側**: 無生物の *'s* 所有格は本文で初（既存は *the Dedicator's* 等、人のもの。無生物所有自体は *its words*・*its terms* の形で在る）。効果は同じでも、言い方の揃いを理由に退ける余地は残る
- **採否**: **採った**（議題 123・A）—— 草案へ

## 261. T427 —— 4.3 を詰める（-2）（Muse の Issue 9027・議題 123 の材料・草案 5,502 に当てた・2026-12-17）

**形**（現行草案 5,502 語——区切り線の後、`END OF TERMS` を含む空白区切り——に単独で当てた差。4.3 末文だけ）:
- 前 *"Section 4.3 does not permit a person to impose what Section 5 forbids that person to impose."* → 後 *"Section 4.3 permits no person to impose what Section 5 forbids that person to impose."*

**詰め直し**: 否定の置き場所を助動詞側から目的語側へ移すだけ。動詞は *permit* のままで禁止動詞を持ち込まない。目的語側に否定を置く形は本文の常套（1.3 *makes no person a Dedicator*、4.1 *imposes no condition*、4.2・4.4 *limits no permission* 等）。4.3 には目印 45 句・gap 15 句・台帳引用のいずれも無く、T388〜T425 と PR 8969 には含まれず、PR 8971 でも基点のまま・**語数** -2（末文 17 → 15 語・条 54 → 52 語）

- **掛かり先**: *that person* の先行詞は直前の *person* 一つだけ。人的射程・条件・例外（5.4・5.5 は 5 章側の定義に組み込み済み）も不変・**504**: （機械層が当てる——内蔵 Check コードはリポジトリ写しが実行リスク検査に抵触したため未実行。自前の照合では目印・台帳引用の逐語の壊れ 0）・**型 (u)**: （機械層の measure_trial。自前の照合では新設なし）
- **先行の反例**: なし
- **逆側**: 「許可の不在か禁止か」の問いは原文の *does not permit* にも同じ強さで在り、この節が新設するものではない。仮に禁止と読んでも、対象は *what Section 5 forbids that person to impose* によって 5 章が既に禁じているものに限られ、新しい禁止対象は生じない
- **採否**: **採った**（議題 123・A）—— 草案へ

### §261 の後の比較試作（§1.11・§10.2・§10.4、未採決）

議題 123 の後の草案に対し、投稿の入口、通知の範囲、各人への効果を通して読む。§221・§253・§254 に付す個別案と同じ箇所を扱い、どちらかを選ぶ。草案への置換は未決定。

| 条 | 現行 → 案（語） | 反例を当てる箇所 |
|---|---:|---|
| 1.11 | 185 → 146 | 招待制でも、投稿前に、投稿場所で、本人に特許を含む通知を示す。討議専用の印と一人だけの非寄与の印を区別する。 |
| 10.2 | 364 → 305 | 他人の通知を残した追加と自らの適用を区別する。代理、より狭い通知を置く期限、指定のない場合も照合する。 |
| 10.4 | 343 → 304 | 一人の一部留保が他人に及ばないか。守秘下の提出と収録後の提供の間に権利が移った例で、二つの時点を区別する。 |

三条計 892 → 755 語。第 6 冊の既存の試作は書き換えず、次の配列を measure_trial.py の --edits に渡して比較する。台帳の根拠が逐語一致しなくなる 16 断片（15 行）は採否の前に当て直す。

- §1.11　LH-96・105・112・123
- §10.2　LH-34・64・72・73・83・97・121
- §10.4　LH-2・35・97・106・130

```json
[
  {"clause": "1.11", "old": "\"Contribution\" means any material intentionally submitted, by or on behalf of a person, for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication, to a Dedicator, repository, or forum that offers that Work or material, to the public or to those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions under other terms instead; a term that Section 5.4(d) describes does not by itself do so. Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it.", "new": "\"Contribution\" means material intentionally submitted by or on behalf of a person for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication. Submission qualifies only if made to a Dedicator, repository, or forum offering that Work or material publicly or to invited contributors. Both routes require notice at the place of submission, shown to the submitter before submission, stating that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Submissions a repository or forum puts under other terms instead are excluded. A term that Section 5.4(d) describes does not suffice by itself. Marks count only in the material or a record published with it. Material marked for discussion only when sent is excluded. Marking material at submission as not a Contribution excludes it only for those making or authorising that mark."},
  {"clause": "10.2", "old": "A person applies this Dedication to material only when that person, or another with that person's authority, makes the material available, with such a notice, to the public or to someone who receives it neither on that person's behalf nor under an obligation of confidence, or when it is submitted as a Contribution, as Section 10.4 states. Such a notice, placed by a Dedicator, is sufficient notice of this Dedication, whose terms apply in full whether or not a copy of this text accompanies the material. The Dedicator adopts such a notice as the Dedicator's signature, to the fullest extent the law permits. Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it. Leaving in place a notice that came with material received, even where one adds material of one's own beside it, is not, by itself, making anything available with such a notice. At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies, whether by its words, by its place in a comment within a file, by a file name that refers to other material, or by markers that delimit part of a file, and, if it identifies none, to the material it accompanies. It does not apply this Dedication to material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states, or, for a Contribution, its submission, puts under other terms instead of this Dedication. Except as to a statement that Section 10.4 describes, a notice that adds terms to this Dedication, or expresses anything that Section 4.4 describes, puts nothing under other terms. A notice that is only a Reservation puts nothing under other terms, and a copyright notice, or a statement that rights are reserved, that the Dedicator placed and that names no other licence or terms puts nothing under other terms. In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator. The identifiers named in Section 10.1 match without regard to case.", "new": "A person applies this Dedication to material only when that person, or another with that person's authority, makes it available with such notice, or when it is submitted as a Contribution under Section 10.4. Making it available means doing so publicly or to someone receiving it neither on behalf of the person applying this Dedication nor under an obligation of confidence. Such notice placed by a Dedicator is sufficient notice of this Dedication, whose terms apply fully even without an accompanying copy. The Dedicator adopts that notice as the Dedicator's signature to the fullest extent the law permits. Forwarding or recording another's notice with the material covered, or mentioning this Dedication, applies it to nothing unless done in a way that a reasonable recipient would understand as applying it. Merely retaining the notice received with material, even alongside one's own additions, does not make anything available with such notice. At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies, whether by words, by its place in a comment within a file, by filename referring to other material or by markers delimiting a file segment. If it identifies none, it covers the material it accompanies. It excludes material placed under other terms instead by a narrower notice the Dedicator placed by that time or, for a Contribution, by its submission. Except for statements under Section 10.4, a notice adding terms or expressing anything Section 4.4 describes puts nothing under other terms. A Reservation alone puts nothing under other terms. The same holds for a copyright notice or statement reserving rights, in either case placed by the Dedicator and naming no other licence or terms. In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator. Section 10.1 identifiers match regardless of case."},
  {"clause": "10.4", "old": "Each person on whose authority, the submitter's own included, a Contribution is submitted applies this Dedication to it, other than to material that the person only passed on with another person's notice of this Dedication, and becomes a Dedicator as to it, unless that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding any part of what this Dedication gives withholds all of it for the person on whose behalf it is made, and does not affect another person's application of this Dedication. A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature, to the fullest extent the law permits. A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states; the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission. A Dedicator who includes with the Work, or causes to be included with it, material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution, will identify it, and, where it is excluded only as to some persons, those persons, and whether any of them is not identified, in a form that accompanies the Work, so that a person or an automated system can determine what this Dedication does not cover. That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else. The Dedicator may identify those persons by the name, pseudonym, or other identifier under which they submitted the material. Nothing in Section 10.4 obliges anyone to submit or to accept anything.", "new": "Each person authorising submission of a Contribution, including the submitter on the submitter's own authority, applies this Dedication to it and becomes its Dedicator, except for material merely forwarded by that person with another's notice of this Dedication. Neither effect follows for anyone who, personally or through someone they authorise, states at submission in the Contribution or a record published with it that they decline to apply this Dedication. A statement withholding any part of what this Dedication gives withholds all of it only for the person on whose behalf it is made. Others' applications remain unaffected. The submitter adopts the submission and the notice of the place of submission as the submitter's signature to the fullest extent the law permits. For Section 10.2, a Contribution submitted under an obligation of confidence counts as submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as Section 10.2 states. The Dedication then reaches every right each person applying it held at actual submission. Sections 7.2 and 7.5 then apply from that submission. A Dedicator who includes or causes inclusion with the Work of material as to which anyone declined application, material Section 1.11 excludes, or other material submitted for inclusion without qualifying as a Contribution will identify that material. For exclusions affecting only some persons the Dedicator will also identify them and indicate whether any remain unidentified. All this information accompanies the Work so a person or automated system can determine the exclusions. That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else. The Dedicator may identify them by the name, pseudonym or other identifier under which each submitted the material. Section 10.4 compels neither submission nor acceptance."}
]
```
