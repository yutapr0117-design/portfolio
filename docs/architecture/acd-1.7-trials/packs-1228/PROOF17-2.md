# PROOF17 の手書きの冊 2/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `3e0ad7d34f8e35f3…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `CQ17R NNNNN`。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

### 検証

特許は無償許諾できる場合、他の権利は約束だけできる場合を照合する。

### 60021　共同持分の例外を同一の権利の共同所有に結び付ける

一人が別地域だけの独占権を持つとき全員の同意待ちになるか。

共有の判断を同一の権利の同一範囲に限定する。

権利や負担の選択を伴う案。[1.7草案 §2.1](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L155-L158) の英語本文を直接変更する。語数差は +20 語。

#### 置換前

> A co-owner's share is excepted

#### 置換後

> For this exception, co-owners are persons who share ownership of the same right over the same subject matter and territory. A co-owner's share is excepted

### 変更一覧で再評価する効果

May end the exception earlier for some territorial interests. The classification of a shared right still depends on the law.

[変更一覧 1.7-14](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L136) を起点に1.4との差を再確認する。法域によって不可分な権利を分割する危険がある。持分の法的性質は確定しない。

### 検証

同一地域での共同保有と別地域のみの権利を対照し、独立した許諾を残す。

### 60022　中間者の条件や製品からの切り出しで直接許諾を失わせない

SDKを配る会社が独自条件を課し、単体で抽出された部品に直接の権利が届くかが争点になる。

配布者と包含製品の両方から直接許諾を独立させる。

先に検討する明確化案。[1.7草案 §2.4](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) の英語本文を直接変更する。語数差は +9 語。

#### 置換前

> whoever supplied Covered Material,

#### 置換後

> regardless of who supplied Covered Material or what product, if any, contains it,

### 変更一覧で再評価する効果

States that extracting a component from a product does not change the direct grant. It confers nothing over independent components.

[変更一覧 1.7-20](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L202) を起点に1.4との差を再確認する。別の者が課した契約一般を無効にするとは書かない。

### 検証

製品外に抽出したコピーにも直接許諾が届き、他者の追加コードには広がらない。

### 60023　管理団体の対象が一部の地域や期間に限られる場合を示す

録音の配信権だけを特定地域で管理委託したとき、全世界の全権利が委託済みだと誤認し得る。

既存の識別に当該委託の地域と期間の限定を加える。

権利や負担の選択を伴う案。[1.7草案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L226-L232) の英語本文を直接変更する。語数差は +7 語。

#### 置換前

> the organisation, the material, and the rights it so assigned or entrusted,

#### 置換後

> the organisation, the material and the rights it so assigned or entrusted, including any limits on territory and duration,

### 変更一覧で再評価する効果

Requires identification of territorial and temporal limits on managed rights. This increases the Dedicator's disclosure burden.

[変更一覧 1.7-23](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L265) を起点に1.4との差を再確認する。契約情報の開示負担が増える。秘密の契約金額は求めない。

### 検証

地域限定と全世界の委託を分け、契約額や下流への表示義務を追加しない。

### 60024　旧契約に基づく特許権者への援助の上限を明確にする

権利者への協力契約が適用後に拡張された。後から増えた協力まで不行使の例外とする余地を減らす。

適用前の契約が当時の内容で求めた範囲だけを示す。

先に検討する明確化案。[1.7草案 §2.5](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L240-L245) の英語本文を直接変更する。語数差は +0 語。

#### 置換前

> as required by a contract the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication

#### 置換後

> but only to the extent required by a pre-existing contract of the Dedicator as it stood when the Dedicator applied this Dedication

### 変更一覧で再評価する効果

Constrains the assistance exception to what the original contract required as of application. A later enlargement does not qualify.

[変更一覧 1.7-21](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L209) を起点に1.4との差を再確認する。継続契約で求められた協力の量はなお資料で立証する必要がある。

### 検証

適用後の任意協力や契約拡張を免除せず、適用前から必須の協力だけを切り出す。

### 60025　一括の機械学習留保が個別作品を指す条件を示す

ホスト全体の信号が個々のファイルを挙げない。作者の約束の範囲が曖昧になる。

明示された集合に含まれる場合を例示する。

権利や負担の選択を伴う案。[1.7草案 §3.1](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L276-L283) の英語本文を直接変更する。語数差は +11 語。

#### 置換前

> to make none that identifies the Work.

#### 置換後

> to make none that identifies the Work, individually or as part of a specified set that includes it.

### 変更一覧で再評価する効果

A reservation for a defined set can identify the Work. This may broaden the Dedicator's promise as to host-wide rules.

[変更一覧 1.7-25](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L281) を起点に1.4との差を再確認する。全体設定を変えられないホスティング先では履行の負担が問題となる。第三者の意思を作者に帰属させない。

### 検証

適用者自身による集合指定と、ホストが独自に付けたものを分ける。

### 60026　クリックやアカウントを許諾取得の条件から外す

オフラインのミラーを通じて受け取り、登録画面を経由しない利用者がいる。

免除の例に登録と画面操作を入れ、法が要求する承諾の規定を残す。

先に検討する明確化案。[1.7草案 §4.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L300-L304) の英語本文を直接変更する。語数差は +4 語。

#### 置換前

> You need not know of or accept this Dedication, give attribution

#### 置換後

> You need not register, use any interface, know of or accept this Dedication, give attribution

### 変更一覧で再評価する効果

Expressly rules out registration and interface requirements for permissions. The statutory acceptance qualification remains.

[変更一覧 1.7-30](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L314) を起点に1.4との差を再確認する。サービスへのアクセス制御と受領したソフトの許諾を混同しやすい。

### 検証

媒体配布とウェブ経由で同じ許諾を受け、外部法の承諾要件を消さない。

### 60027　引用の要望と同梱ソフトのライセンス指定を区別する

同梱ツールにも同じ許諾を希望する文が推奨なのか配布の制約なのか迷う。

別ソフトの条件を揃える要望も拘束力を持たない例に含める。

先に検討する明確化案。[1.7草案 §4.4](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L320-L323) の英語本文を直接変更する。語数差は +7 語。

#### 置換前

> including for attribution or citation,

#### 置換後

> including requests for attribution, citation or particular licensing terms for other software,

### 変更一覧で再評価する効果

A preference about the terms of another program remains a request. The other program's own licence still matters.

[変更一覧 1.7-32](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L328) を起点に1.4との差を再確認する。実際の別ソフトの権利者が定める条件までは変えられない。

### 検証

同梱ソフトの所有者の別許諾は残り、適用者の要望から新たな条件が生じない。

### 60028　公開済みの写しを提供した主体の読みを統一する

原著者以外が合法的なミラーを配っている。対抗しない約束が誰のコピーに及ぶか分かれ得る。

配布者を問わない対象を第5.2節の中で統一する。

権利や負担の選択を伴う案。[1.7草案 §5.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L333-L336) の英語本文を直接変更する。語数差は +12 語。

#### 置換前

> The Dedicator covenants not to assert rights concerning

#### 置換後

> In this Section, a copy may have been made available by anyone. The Dedicator covenants not to assert rights concerning

### 変更一覧で再評価する効果

Extends the actor-neutral reading to all copies made available under Section 5.2. The limits on who applied a measure still matter.

[変更一覧 1.7-36](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L348) を起点に1.4との差を再確認する。無断流出したコピーにも及ぶ読みを選ぶコストがある。アクセス権限や第三者の権利は別問題。

### 検証

適用済みの同じ作品について、本人とミラーで扱いが一致し、外部システムへの権利を作らない。

### 60029　媒体の対価と再配布の対価を明確に分ける

頒布料という名で、受領者が複製して配るたびに費用を請求する例を除きたい。

対価例外から利用・複製・再配布の許可料を明示的に外す。

先に検討する明確化案。[1.7草案 §5.4](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L364-L366) の英語本文を直接変更する。語数差は +3 語。

#### 置換前

> not for permission to use the Work

#### 置換後

> never for permission to use, copy or redistribute the Work

### 変更一覧で再評価する効果

Distinguishes an agreed price for provision from a fee for permission to redistribute.

[変更一覧 1.7-37](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L358) を起点に1.4との差を再確認する。コピーの販売や実際のサポート料金を一律に禁じない配慮が必要。

### 検証

有償媒体と、購入者自身が以後配った回数に応じた許可料を区別する。

### 60030　受領者に寄稿契約を波及させない

パッチの出所確認書を求めることと、全利用者に同じ確認を求めることが混同される。

投稿者に対して投稿者の資格でのみ求める条件に限定する。

先に検討する明確化案。[1.7草案 §5.4](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L368-L370) の英語本文を直接変更する。語数差は +5 語。

#### 置換前

> asked of the person submitting a Contribution,

#### 置換後

> asked of a person solely in the capacity of submitting a Contribution,

### 変更一覧で再評価する効果

Confines the submission exception to terms addressed to the contributor in that role. Limits concerning use remain.

[変更一覧 1.7-37](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L358) を起点に1.4との差を再確認する。同一人物が利用者でもある場合の切り分けを確認する。

### 検証

投稿時の出所確認を残し、既存の版を使うだけの人に確認を強制しない。

### 60031　改変前の出所を正確に示す説明を保つ

改変版が原作名を変更履歴に記した。出所説明を商標の使用許諾や推薦と取り違えないようにする。

来歴の事実に改変の説明を加える。

先に検討する明確化案。[1.7草案 §6.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L405-L408) の英語本文を直接変更する。語数差は +6 語。

#### 置換前

> what the Work is, where it came from, and who made it.

#### 置換後

> what the Work is, where it came from, who made it and how a version differs from it.

### 変更一覧で再評価する効果

Includes truthful descriptions of modifications within nominative reference. It does not grant trademark rights.

[変更一覧 1.7-38](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L365) を起点に1.4との差を再確認する。ロゴ利用や虚偽の広告を許す印象を避ける。

### 検証

改変事実を記す場合と公式推薦を偽る場合を対照する。

### 60032　原作の表示を残した場合の免責を単独行為に絞る

元の通知を残した上で新たな虚偽の推薦文を追加する例に、表示維持の保護が及ぶか。

単独で虚偽にならない二つの行為を並列にする。

先に検討する明確化案。[1.7草案 §6.3](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L410-L414) の英語本文を直接変更する。語数差は +4 語。

#### 置換前

> Omitting attribution alone, or retaining a notice that accompanied or was contained in the Work, is no false statement or representation here.

#### 置換後

> Neither omission of attribution nor retention of a notice that accompanied or was contained in the Work is by itself a false statement or representation here.

### 変更一覧で再評価する効果

Retaining a supplied notice alone is protected. A separate false endorsement is still assessed independently.

[変更一覧 1.7-44](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L411) を起点に1.4との差を再確認する。推薦の有無は表示全体の文脈も読む必要がある。

### 検証

通知だけを残す場合を保護し、新たな虚偽の主張は別に判定する。

### 60033　後からの制限で未受領者の直接許諾を狭めない

適用後にサーバーを閉鎖した。後から第三者経由でコピーを得る人が利用できるかを§2.4と一緒に読む必要がある。

提供時期や経路にかかわらず一度与えた権利を維持する。

先に検討する明確化案。[1.7草案 §7.1](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L428-L431) の英語本文を直接変更する。語数差は +5 語。

#### 置換前

> for any copy of the Work made available.

#### 置換後

> for the Work, regardless of when or from whom a copy is obtained.

### 変更一覧で再評価する効果

States that later restrictions do not narrow existing rights solely because a copy was obtained later or from a different source.

[変更一覧 1.7-46](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L425) を起点に1.4との差を再確認する。新しいバージョンにも自動適用されると誤解されないようWorkの範囲を残す。

### 検証

同一版を後日受領した場合と新たな版に独自の変更がある場合を区別する。

### 60034　譲受人、独占的許諾先、担保権者の要件を分ける

末尾の執行権要件を全ての取得者に適用すると、単なる譲渡が漏れる。

権利取得の各経路を並列にし、それぞれの要件を近くに置く。

先に検討する明確化案。[1.7草案 §7.2](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L439-L444) の英語本文を直接変更する。語数差は -3 語。

#### 置換前

> (b) any person to whom a right, claim, or application that Section 7.5 describes is, after this Dedication is applied, transferred, or exclusively licensed if the licensee is or becomes entitled to enforce it or recover for its infringement against others, or in whose favour a security interest in it is granted, if that person becomes entitled to enforce it;

#### 置換後

> (b) for any right, claim or application described in Section 7.5, each of the following persons acquiring an interest after this Dedication is applied: a transferee, an exclusive licensee who is or becomes entitled to enforce it or recover for its infringement against others, and a holder of a security interest who becomes entitled to enforce it;

### 変更一覧で再評価する効果

Separates the requirements for each class of transferee. An enforcement test for a security holder does not qualify an outright transfer.

[変更一覧 1.7-48](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L443) を起点に1.4との差を再確認する。第三者への対抗要件や登記の成否は外部法に残る。

### 検証

執行権のない譲受人、損害回収だけできる独占的許諾先、後で執行可能になった担保権者を比べる。

### 60035　未受領の利用者も約束の受益者に含める

利用者が第三者の設備上で権利を行使し、成果物もコピーも受け取らない場合がある。

実際の権利行使も受益者となる独立の経路に加える。

権利や負担の選択を伴う案。[1.7草案 §7.4](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L458-L461) の英語本文を直接変更する。語数差は +5 語。

#### 置換前

> Anyone receiving Covered Material or obtaining

#### 置換後

> Anyone exercising a permission given here, receiving Covered Material or obtaining

### 変更一覧で再評価する効果

Extends intended-beneficiary language to those exercising a permission without receipt. Enforceability remains subject to law.

[変更一覧 1.7-49](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L459) を起点に1.4との差を再確認する。約束を援用できる範囲を広げる。法域ごとの執行可能性は保証しない。

### 検証

何も受け取らない利用者と、何も受け取らず行使もしない第三者を区別する。

### 60036　登録書類の署名と登録完了を分ける

公簿が実名公開を求める。署名する約束だけで登録の成功まで約束したかのように読まれる。

本人に公開を強制しないまま登録結果の非保証を明記する。

権利や負担の選択を伴う案。[1.7草案 §7.6](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L472-L476) の英語本文を直接変更する。語数差は +8 語。

#### 置換前

> disclosed publicly.

#### 置換後

> disclosed publicly. The undertaking to sign does not guarantee registration.

### 変更一覧で再評価する効果

The undertaking is to sign qualifying documents. It gives no assurance about the action of a public register.

[変更一覧 1.7-52](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L477) を起点に1.4との差を再確認する。登録できないときの受領者保護は別に残る。

### 検証

非公開の署名方法がある場合は署名の約束が残り、登録完了の保証を生まない。

### 60037　提供者自身が提供するResultの保証範囲を確定する

生成モデルだけを同じ提供者から受け取る。§8.1の保証と§8.2の責任制限で対象が異なる。

適用者がこの文書のもとで提供するResultを明記する。

権利や負担の選択を伴う案。[1.7草案 §8.1](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L480-L484) の英語本文を直接変更する。語数差は +10 語。

#### 置換前

> THE WORK IS PROVIDED

#### 置換後

> THE WORK AND ANY RESULT SUPPLIED BY THE DEDICATOR UNDER THIS DEDICATION ARE PROVIDED

### 変更一覧で再評価する効果

Broadens the warranty disclaimer for Results supplied by the Dedicator under this instrument. It could disadvantage a recipient.

[変更一覧 1.7-53](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L483) を起点に1.4との差を再確認する。受領者が得る保証を狭め得る。第三者の別契約への影響も確認する。

### 検証

本人が提供した結果と受領者が独自に作った結果を区別する。

### 60038　解釈規則で未適用の素材を取り込まない

受領者に有利な読みを先に使うと、そもそも適用されているかの問題で循環する。

素材の特定と適用の有無を解釈の優先規則から外す。

権利や負担の選択を伴う案。[1.7草案 §9.1](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L511-L517) の英語本文を直接変更する。語数差は +14 語。

#### 置換前

> For Covered Material, the reading giving You more prevails.

#### 置換後

> For Covered Material, the reading giving You more prevails. These preferences do not determine whether the Dedicator applied this Dedication to particular material.

### 変更一覧で再評価する効果

Removes the pro-recipient preferences from the question whether application took place. The scope of an established grant remains subject to them.

[変更一覧 1.7-56](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L511) を起点に1.4との差を再確認する。曖昧な通知で従来受領者が受けた保護を狭める可能性がある。

### 検証

明示的に除外された素材と、適用済みで権利の広さだけが争われる素材を分ける。

### 60039　翻訳文の表示と英語優先を明確にする

原文が同梱されない翻訳にラベルだけ付けた。翻訳の扱いと原文優先の告知が混同される。

翻訳であることと英語原文優先の二点を明示する。

先に検討する明確化案。[1.7草案 §10.5](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L619-L623) の英語本文を直接変更する。語数差は +5 語。

#### 置換前

> a translation identified as such and stating that the English text prevails

#### 置換後

> a translation labelled as a translation and stating that the English text prevails in case of conflict

### 変更一覧で再評価する効果

Clarifies how a translation identifies the controlling text in case of conflict. No delivery format is specified.

[変更一覧の同等扱い](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L596-L608) を起点に1.4との差を再確認する。原文の添付や特定の機械形式は要求しない。

### 検証

言語名だけの表示と、翻訳かつ英語優先を示す表示を比較する。

### 60040　改変文書の命名規則をソフトの名称に及ぼさない

ライセンス文書の名前に関する制限が、派生ソフトのパッケージ名の制限に見える。

名称要件の対象を文書に限定する。

先に検討する明確化案。[1.7草案 §10.7](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L636-L639) の英語本文を直接変更する。語数差は +4 語。

#### 置換前

> They are not terms of the Work and impose nothing upon You in respect of the Work.

#### 置換後

> They impose no terms on the Work or on You in respect of the Work, including its name or version number.

### 変更一覧で再評価する効果

Makes explicit that the naming rules govern the licence document alone, leaving names and versions of software outside those rules.

[変更一覧の同等扱い](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/CHANGES-ACD-1.7.txt#L596-L608) を起点に1.4との差を再確認する。商標権の許諾を与えたとはいえない。第6.2節は残る。

### 検証

ソフトのリネームを強制せず、文書の改変配布には従来の制限を残す。
