# EVT17 の手書きの冊 —— 変更の記録の直しの案 18（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `74ffa5cbf80b6a45…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。冊の中の相対の link は元の zip の中を指す。 土台は採用の PR 21493 の木。

## 変更記録の修正案 18件

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

既存の変更項目を置き換える案。項番号と比較元は維持する。

### EVT17-0001　登録署名の拒否で損害賠償の扱いを断定しない

第52項の末尾は不署名なら金銭請求が常に制限されるように読める。第55項が挙げる故意や重過失、強行法の例外が抜ける。

**現在**　1.7-52. Section 7.6 [new]. Heavier for the Dedicator. On request, and at the requester's expense, the Dedicator will sign a document a public register needs to record the requester's licence, without having to publish an identity it has kept private. The limit of Section 8.2 does not limit an order to sign, but it does limit damages for not signing.

**提案**　1.7-52. Section 7.6 [new]. Heavier for the Dedicator. On request, and at the requester's expense, the Dedicator will sign a document a public register needs to record the requester's licence, without having to publish an identity it has kept private. Section 8.2 leaves an order to perform the covenant outside the limit. Section 7.6 is not listed in Section 8.2(c). Damages for failure to sign remain subject to Section 8.2, including its exceptions.

**確認例**　登録簿が要求する文書を費用負担の申出後も署名しない。単なる事務遅延と、故意の違法行為に当たると仮定した拒否を比較する。履行命令を裁判所が必ず出すとも書かない。

関連する既存の試験案は履行命令の語句を対象とする。この案では第52項の金銭に関する要約を訂正する。

対象箇所 ・ §7.6 ・ §8.2

### EVT17-0002　担保権者の執行資格と現実の行使を区別する

実際に権利行使した時点まで拘束を遅らせる説明は、entitled を落とす。

**現在**　1.7-48. Section 7.2 [ACD-1.4 Section 2.8, 2.9, 12.4]. Wider for recipients. Later exclusive licensees who can enforce the right or recover for its infringement, holders of a security interest who come to enforce it, and those who take an application or a right on which a claim of Section 2.5(d) rests, are named as bound; ACD-1.4 named successors and transferees. Those who may enforce personal interests after a dissolution, as well as after a death, are bound however their entitlement arose.

**提案**　1.7-48. Section 7.2 [ACD-1.4 Section 2.8, 2.9, 12.4]. Wider for recipients. Later exclusive licensees who can enforce the right or recover for its infringement, holders of a security interest who become entitled to enforce the underlying right, claim or application, and those who take an application or a right on which a claim of Section 2.5(d) rests, are named as bound; ACD-1.4 named successors and transferees. Those who may enforce personal interests after a dissolution, as well as after a death, are bound however their entitlement arose.

**確認例**　債務不履行で行使資格を得たが請求を開始していない者と、まだ資格がない者を分ける。担保設定だけで当然に拘束されるとも言わない。

対象箇所 ・ §7.2 ・ §7.5

旧版との対照　1.4 §1.4 ・ 1.4 §2.8 ・ 1.4 §2.9 ・ 1.4 §12.4

### EVT17-0003　利用を禁止しない報告義務も寄稿条件の例外から外す

条文は制約と義務の両方を例外から外す。変更一覧が前者だけ挙げると利用回数の報告を看過し得る。

**現在**　1.7-37. Section 5.4 [ACD-1.4 Section 2.6, 5.2]. Narrower for recipients. Two exceptions are new. The Dedicator may impose, by its terms, an obligation not to make a false representation of the kind Section 6.3 describes; and it may ask the person submitting a Contribution to agree to terms about that Contribution, if they do not restrict the use of the Work or a Result. ACD-1.4 Section 2.6 left such terms to project governance.

**提案**　1.7-37. Section 5.4 [ACD-1.4 Section 2.6, 5.2]. Narrower for recipients. Two exceptions are new. The Dedicator may impose, by its terms, an obligation not to make a false representation of the kind Section 6.3 describes; and it may ask the person submitting a Contribution to agree to terms about that Contribution, if they neither restrict nor impose an obligation in respect of the use of the Work or any Result. ACD-1.4 Section 2.6 left such terms to project governance.

**確認例**　投稿前の出所確認を求める場合と、投稿者に将来の利用実績報告を求める場合を対照にする。例外から外れること自体は義務の法的な無効を意味しない。

対象箇所 ・ §5.4 ・ §5.1 ・ §1.11

旧版との対照　1.4 §1.4 ・ 1.4 §2.6 ・ 1.4 §5.2

### EVT17-0004　通知の形式、適用の時点、特許の事前告知を分ける

識別子を置くことだけで適用が成立し、送信後に通知を見せても足りるように読める。

**現在**　1.7-58. Section 10.1 [ACD-1.4 Section 16.1]. The same in effect. A notice that names the Dedication and its version, or bears either identifier, applies it. The example notice says more: that some claims of privacy or personality are covenanted, that liability is limited, and that material submitted for inclusion is dedicated with its patent licence. Its SPDX line bears only the LicenseRef identifier. The example has places for a name or pseudonym and a date, and its sentence on submissions is one of the notices Section 1.11 asks for, if it is shown where material is submitted.

**提案**　1.7-58. Section 10.1 [ACD-1.4 Section 16.1]. The same in effect. The Dedication's name and version, or either identifier, suffice for the notice format. Section 10.2 determines when the Dedication applies. The example adds a name or pseudonym, a date, a liability warning and a reference to the covenant on some personal claims. Its SPDX line uses the LicenseRef form. Its submission sentence addresses the patent licence. To meet the notice element in Section 1.11 it must be shown to the submitter at the point of submission before sending.

**確認例**　社内でタグだけを置いたファイルと権限ある公開、送信後の受領メールと送信前のフォームを別々に比べる。名称と版、又は識別子という二経路を残す。

対象箇所 ・ §10.1 ・ §10.2 ・ §1.11

旧版との対照　1.4 §1.4 ・ 1.4 §16.1

### EVT17-0005　通常適用の説明に寄稿経路の境界を付ける

only when に続く列挙が通常経路だけで閉じ、未採用の公開寄稿にも一般公開を要求するおそれがある。

**現在**　1.7-59. Section 10.2 [ACD-1.4 Section 16.2]. Narrower for recipients. A notice applies the Dedication only when the Dedicator, or someone with the Dedicator's authority, makes the material available with it to the public or to an outsider who is not bound to confidence. Passing on another person's notice, recording it, or mentioning the Dedication applies nothing, unless a reasonable recipient would understand it as doing so. Under ACD-1.4, material "accompanied by" the identifier had sufficient notice, and none of this was said. Leaving in place a notice that came with material, and adding material beside it, does not by itself dedicate what was added.

**提案**　1.7-59. Section 10.2 [ACD-1.4 Section 16.2]. Narrower for recipients. Apart from the Contribution route in Section 10.4, application requires the person or an authorised agent to make the material available with notice to the public or to someone receiving it neither on that person's behalf nor in confidence. Passing on another person's notice, recording it, or mentioning the Dedication applies nothing, unless a reasonable recipient would understand it as doing so. Under ACD-1.4, material "accompanied by" the identifier had sufficient notice, and none of this was said. Leaving in place a notice that came with material, and adding material beside it, does not by itself dedicate what was added.

**確認例**　招待制の窓口で非守秘の寄稿を提出し、後に不採用となる。§1.11が満たされる場合に受領者一般への公開を別途求めない。

対象箇所 ・ §10.2 ・ §10.4 ・ §1.11

旧版との対照　1.4 §1.4 ・ 1.4 §16.2

### EVT17-0006　付加条件と寄稿時の部分留保を混同しない

同じ特許留保の文句が通常の表示と本人による寄稿時の声明で別の処理になる。

**現在**　1.7-60. Section 10.2 [ACD-1.4 Section 16.2]. Wider for recipients. A notice that adds terms to the Dedication, and a copyright notice or a statement that rights are reserved which the Dedicator placed and which names no other licence or terms, do not take material out of it, and a narrower notice counts only if it was placed by the time the Dedication was applied or the Contribution submitted. ACD-1.4 said this only of a Reservation, and set no time. The notice is also adopted as the Dedicator's signature.

**提案**　1.7-60. Section 10.2 [ACD-1.4 Section 16.2]. Wider for recipients. Except for a statement described in Section 10.4, a notice adding terms does not displace the Dedication. Neither a copyright notice nor a statement reserving rights displaces it if placed by the Dedicator without naming other terms or a licence. Also, a narrower notice counts only if it was placed by the time the Dedication was applied or the Contribution submitted. A Reservation alone still does not displace the Dedication. ACD-1.4 specified no deadline for a narrower notice. The notice is also adopted as the Dedicator's signature.

**確認例**　通常の適用に付けた追加条件と、寄稿時に本人が公表した特許だけを留保する声明を比較する。§10.4では本人の分だけ全部を留保する読みを落とさない。

対象箇所 ・ §10.2 ・ §10.4

旧版との対照　1.4 §1.4 ・ 1.4 §16.2

### EVT17-0007　守秘寄稿の時点を目的別に残す

著作者ならいつでも取り戻せるように読める。適用の擬制、狭い別条件通知、実際の提出時点に及ぶ扱いを分ける。

**現在**　1.7-61. Section 10.4 [ACD-1.4 Section 2.6]. Narrower for recipients. A statement that withholds any part of what the Dedication gives withholds all of it for the person on whose behalf it is made. Material the submitter only passed on with another person's notice is not dedicated by the submitter. A Contribution sent in confidence is not dedicated until the material it was sent for is first made available with it included, and never if it is not, though it then reaches every right the person held when it was sent; until then its author may also take part of it out. A person who made material, but neither submits it nor authorises its submission, such as a contractor, does not become a Dedicator of it. ACD-1.4 said none of this.

**提案**　1.7-61. Section 10.4 [ACD-1.4 Section 2.6]. Narrower for recipients. A statement that withholds any part of what the Dedication gives withholds all of it for the person on whose behalf it is made. Material the submitter only passed on with another person's notice is not dedicated by the submitter. A Contribution sent in confidence is not dedicated until the material it was sent for is first made available with it included in the manner Section 10.2 describes. If that never happens, this route does not apply. A narrower notice placing part under other terms can be given by or for that Dedicator up to that time. On application the dedication reaches rights held at actual submission, and Sections 7.2 and 7.5 apply as from that submission. A person who made material, but neither submits it nor authorises its submission, such as a contractor, does not become a Dedicator of it. ACD-1.4 said none of this.

**確認例**　守秘提出の翌日に特定部分へ別条件を置き、後日初めてその部分を含む版を外部提供する。留保声明一般の期限まで同じだけ延ばさない。

対象箇所 ・ §10.4 ・ §10.2 ・ §7.2 ・ §7.5

旧版との対照　1.4 §1.4 ・ 1.4 §2.6

### EVT17-0008　1.4が私信を明文で許したとの断定を避ける

旧§2.6は提出時に別の意思を述べるとする。送付方法を特定しないことと私信で必ず足りることには差がある。

**現在**　1.7-62. Section 10.4 [ACD-1.4 Section 2.6]. Wider for recipients. A Contribution is dedicated by each person on whose authority it is submitted, such as an employer, and not only by the person making it. The submission and the project's notice count as the submitter's signature. A statement that the Dedication does not apply must be in the Contribution or in a record published with it; under ACD-1.4 a private message was enough.

**提案**　1.7-62. Section 10.4 [ACD-1.4 Section 2.6]. Wider for recipients. A Contribution is dedicated by each person on whose authority it is submitted, such as an employer, and not only by the person making it. The submission and the project's notice count as the submitter's signature. A statement that the Dedication does not apply must be in the Contribution or in a record published with it; ACD-1.4 required a statement at submission but did not specify where it had to appear, leaving room to argue that a private message sufficed.

**確認例**　同時に担当者だけへ送る私信と、同時に寄稿に添えて公表する記録を比べる。旧版の時点条件を落とさない。

対象箇所 ・ §10.4 ・ §1.11

旧版との対照　1.4 §1.4 ・ 1.4 §2.6

### EVT17-0009　除外素材の収録を指示した献呈者も記す

収録の作業を第三者に任せると記録の担当者が消える。

**現在**　1.7-63. Section 10.4 [ACD-1.4 Section 2.6]. Heavier for the Dedicator. Where material is excluded only as to some persons, a Dedicator who includes it must also identify those persons, and say whether any of them is not identified. It need not reveal an identity they have kept private. It must also identify material that was sent for inclusion but is not a Contribution, for example because no notice was shown.

**提案**　1.7-63. Section 10.4 [ACD-1.4 Section 2.6]. Heavier for the Dedicator. Where material is excluded only as to some persons, a Dedicator who includes it or causes it to be included with the Work must also identify those persons, and say whether any of them is not identified. It need not reveal an identity they have kept private. It must also identify material that was sent for inclusion but is not a Contribution, for example because no notice was shown.

**確認例**　献呈者が外部ビルド担当へ収録を指示する場合と、単に既製版を渡す者を比べる。身元を明かさず投稿名で人物を区別できることも確認する。

対象箇所 ・ §10.4 ・ §1.11

旧版との対照　1.4 §1.4 ・ 1.4 §2.6

### EVT17-0010　合併後に別途適用した場合を第47項から除く

承継会社が後から自分の権限で献呈した場合まで、固有の請求項を一律に除外したように見える。

**現在**　1.7-47. Section 7.2 [ACD-1.4 Section 2.8, 5.3]. Narrower for recipients. A successor is bound as to what it acquires from the Dedicator after the Dedication is applied, and is not itself a Dedicator (Section 1.3). A company that absorbs the Dedicator therefore does not license, or covenant about, a patent it held already or later obtains for itself. ACD-1.4 bound successors "in respect of the Work" without that limit, and did not settle whether a successor's own patents were licensed. LICENSES/ACD-1.7.known-limits.md states this limit as an item of its own (a successor's own patents).

**提案**　1.7-47. Section 7.2 [ACD-1.4 Section 2.8, 5.3]. Narrower for recipients. A successor is bound as to what it acquires from the Dedicator after the Dedication is applied, and does not become a Dedicator by succession alone (Section 1.3). Merely absorbing the Dedicator creates no grant or covenant as to an independent patent the successor already held or later obtains for itself. ACD-1.4 bound successors "in respect of the Work" without that limit, and did not settle whether a successor's own patents were licensed. LICENSES/ACD-1.7.known-limits.md states this limit as an item of its own (a successor's own patents).

**確認例**　合併前からの自社特許Pと吸収先から取得したQを分ける。独自に別の献呈をした後のPはその行為で再判定する。

承継それ自体に限る。E112の維持判断に沿い、本文の範囲は変更しない。

対象箇所 ・ §7.2 ・ §1.3 ・ §1.7

旧版との対照　1.4 §1.4 ・ 1.4 §2.8 ・ 1.4 §5.3

### EVT17-0011　物の取得者を許諾成立済みの行為に限定しない

licensed act は§2.3で記述された行為と、個別の請求項について許諾が成立した行為を一つにしている。

**現在**　1.7-50. Section 7.4 [ACD-1.4 Section 5.3, 12.2]. Wider for recipients. Anyone who receives a Result, something derived from the Work, or a thing made by a licensed act may rely on every covenant and undertaking; ACD-1.4 named four Sections and those who receive the Work.

**提案**　1.7-50. Section 7.4 [ACD-1.4 Section 5.3, 12.2]. Wider for recipients. Anyone receiving a Result or something derived from the Work, or obtaining directly or indirectly a thing made by an act described in Section 2.3, may rely on every covenant and undertaking to the extent the law permits; ACD-1.4 named four Sections and those who receive the Work.

**確認例**　許諾の支配要件の立証が未了でも、規定された行為で得られた物を間接取得した者の入口を記録する。受益者の扱いから特許許諾を逆算しない。

対象箇所 ・ §7.4 ・ §2.3 ・ §2.5

旧版との対照　1.4 §1.4 ・ 1.4 §5.3 ・ 1.4 §12.2

### EVT17-0012　責任制限の外にある履行命令に undertaking を含める

第55項の要約が covenant のみを挙げ、§10.4の識別の引受けを検討から落とし得る。

**現在**　1.7-55. Section 8.2 [ACD-1.4 Section 14.1, 14.2]. Heavier for the Dedicator. Liability for death or personal injury resulting from negligence, for fraud, for wilful misconduct, and for gross negligence is outside the limit everywhere; ACD-1.4 left such heads outside only where the law does not permit them to be excluded, and did not name fraud. Also outside it are authorising or assisting another person to assert a claim in breach of the covenants, other than as the law requires, breaches of the promises of Sections 3.1, 5.1, and 7.5, and any order to perform a covenant. A liability the law does not permit to be limited is wholly outside; ACD-1.4 limited it as far as the law allows.

**提案**　1.7-55. Section 8.2 [ACD-1.4 Section 14.1, 14.2]. Heavier for the Dedicator. Liability for death or personal injury resulting from negligence, for fraud, for wilful misconduct, and for gross negligence is outside the limit everywhere; ACD-1.4 left such heads outside only where the law does not permit them to be excluded, and did not name fraud. Also outside it are authorising or assisting another person to assert a claim in breach of the covenants, other than as the law requires, breaches of the promises of Sections 3.1, 5.1, and 7.5, and any order to perform a covenant or undertaking in the Dedication. A liability the law does not permit to be limited is wholly outside; ACD-1.4 limited it as far as the law allows.

**確認例**　除外した寄稿を特定する命令と、その遅延による損害の請求を区別する。後者は§8.2(a)〜(c)の別判定に戻す。

対象箇所 ・ §8.2 ・ §7.6 ・ §10.4

旧版との対照　1.4 §1.4 ・ 1.4 §14.1 ・ 1.4 §14.2

### EVT17-0013　解釈規則の除外を人の全行為へ広げない

直前の第56項には複数の規則がある。指示語だけではどの規則を除くか、どの立場の時か不明瞭。

**現在**　1.7-57. Section 9.1 [ACD-1.4 Section 15.1]. Narrower for recipients. The rule of the item above does not apply to Section 8, so the disclaimer and the limit of liability are read without it, and it does not work in favour of a Dedicator or of a person Section 7.2 binds. ACD-1.4 had no such exceptions.

**提案**　1.7-57. Section 9.1 [ACD-1.4 Section 15.1]. Narrower for recipients. The rule preferring the reading that gives You more does not apply to Section 8. Section 9.1 does not favour a person in that person's capacity as a Dedicator or as someone Section 7.2 binds. ACD-1.4 had no such exceptions.

**確認例**　甲の作者が乙のコードを独立に利用する場合を置く。甲に関する献呈者としての立場を乙にも持ち込まない。

対象箇所 ・ §9.1 ・ §1.13 ・ §8.1

旧版との対照　1.4 §1.4 ・ 1.4 §15.1

### EVT17-0014　従前の管理委託と援助の例外に時間の条件を戻す

契約が後から変更された場合にまで当初の例外が無制限に続くように見える。

**現在**　1.7-21. Section 2.5 [ACD-1.4 Section 5.1, 5.2, 6.4, 8.6]. Narrower for recipients. Paragraph (a) does not require the Dedicator to withdraw a right it had already assigned or entrusted to a collective management organisation, or to act against that organisation, so the organisation may still claim from You. The Dedicator waives only collecting directly from You, and may go on receiving what the organisation distributes. Paragraph (b) lets the Dedicator assist the owner of a patent claim it does not own, where a contract made before the Dedication requires it; ACD-1.4 forbade such help as to a claim the Dedicator controlled. Paragraph (d) reaches a claim that treats a permitted use as wrongful, or as without legal basis, by reason of its being such a use or of what the Work contains; ACD-1.4 reached a claim that treats such a use as wrongful, or as without legal basis, and did not say by reason of what. A claim that rests on the manner or effect of a use, such as unfair competition or load on a server, or on an agreement made before the Dedication, may be read as outside paragraph (d). ACD-1.4 had none of these limits. ACD-1.4 Section 6.4 also said that no enforceable claim arises against You, under any Covered Right of the Dedicator, about a model or an output; here that is a promise in paragraph (a), which binds the Dedicator and those Section 7.2 names.

**提案**　1.7-21. Section 2.5 [ACD-1.4 Section 5.1, 5.2, 6.4, 8.6]. Narrower for recipients. Paragraph (a) excuses withdrawal or action against a collective management organisation while the prior assignment or entrustment continues on the original terms or terms changed without the Dedicator's agreement. The organisation may still claim. The Dedicator waives direct collection so far as it can. Paragraph (b) preserves assistance owed to the owner of a claim the Dedicator may enforce but does not own, only as required by a prior contract as it stood at application; ACD-1.4 forbade such help as to a claim the Dedicator controlled. Paragraph (d) reaches a claim that treats a permitted use as wrongful, or as without legal basis, by reason of its being such a use or of what the Work contains; ACD-1.4 reached a claim that treats such a use as wrongful, or as without legal basis, and did not say by reason of what. A claim that rests on the manner or effect of a use, such as unfair competition or load on a server, or on an agreement made before the Dedication, may be read as outside paragraph (d). ACD-1.4 had none of these limits. ACD-1.4 Section 6.4 also said that no enforceable claim arises against You, under any Covered Right of the Dedicator, about a model or an output; here that is a promise in paragraph (a), which binds the Dedicator and those Section 7.2 names.

**確認例**　献呈後に本人の合意で追加した援助と当初から必要だった援助を比較する。管理団体の契約変更についても合意の有無を残す。

対象箇所 ・ §2.5 ・ §6.1

旧版との対照　1.4 §1.4 ・ 1.4 §5.1 ・ 1.4 §5.2 ・ 1.4 §6.4 ・ 1.4 §8.6

### EVT17-0015　特徴が証明できる評価利用と単なる入力を分ける

評価という用途名だけで特許の対象が決まるように読まれ得る。§1.9は評価を計算利用に含める。

**現在**　1.7-18. Section 2.3 [ACD-1.4 Section 6.1, 8.1, 8.4]. Narrower for recipients. The licence reaches only claims the Dedicator controls when the Dedication is applied or at any later time (Section 1.7). A claim the Dedicator owns but may not freely license, for example because it was licensed exclusively to someone else, was licensed by the words of ACD-1.4; here it is covered only by the covenant of Section 2.5(b), which does not bind that licensee. For models and outputs, the infringing feature must be one the Work teaches or embodies, or one extracted or learned from it; a feature does not count merely because the Work was processed or was the starting point. ACD-1.4 asked only that the feature result, in whole or in part, from the content of the Work. Use of the Work only to evaluate, align, or select may be read as outside the licence for models and outputs. A combination that was not designed, documented, or reasonably to be expected is not reached, and a person who gives only Contributions licenses the combination with the project only as it stood when the Contribution went in, or when it was sent if it never went in. If ACD-1.4 reached combinations at all (errata E95), it had neither limit.

**提案**　1.7-18. Section 2.3 [ACD-1.4 Section 6.1, 8.1, 8.4]. Narrower for recipients. The licence reaches only claims the Dedicator controls when the Dedication is applied or at any later time (Section 1.7). A claim the Dedicator owns but may not freely license, for example because it was licensed exclusively to someone else, was licensed by the words of ACD-1.4; here it is covered only by the covenant of Section 2.5(b), which does not bind that licensee. For models and outputs, the infringing feature must be one the Work teaches or embodies, or one extracted or learned from it; a feature does not count merely because the Work was processed or was the starting point. ACD-1.4 asked only that the feature result, in whole or in part, from the content of the Work. Evaluation is a Computational Use. For a model or output, evaluation, alignment or selection alone need not establish the link between the infringing feature and the content of the Work required by Section 2.3(b). A combination that was not designed, documented, or reasonably to be expected is not reached, and a person who gives only Contributions licenses the combination with the project only as it stood when the Contribution went in, or when it was sent if it never went in. If ACD-1.4 reached combinations at all (errata E95), it had neither limit.

**確認例**　結果の順位を測っただけの場合と、同じ評価資料が問題の特徴を教示する場合を分ける。後者も支配や侵害要件を飛ばさない。

対象箇所 ・ §2.3 ・ §1.9 ・ §1.7

旧版との対照　1.4 §1.4 ・ 1.4 §6.1 ・ 1.4 §8.1 ・ 1.4 §8.4

### EVT17-0016　事前告知の欠落から独立した献呈まで否定しない

投稿窓口の不備によって寄稿経由の適用がないときも、本人による別の公開があり得る。

**現在**　1.7-10. Section 1.11 [ACD-1.4 Section 1.9]. Narrower for recipients. Material sent to a project is a Contribution only if a notice was shown, where it is submitted and before it is submitted, saying that what is submitted is dedicated and that this includes its patent licence. Under ACD-1.4 a notice of the Dedication on the project was enough. Material sent to a place that puts submissions under other terms is not a Contribution, and a mark that something is not a Contribution also protects the person with whose authority it was made. Patches to a project whose notice does not say that, or does not show it where patches are sent (a bare SPDX line, for example), therefore give You nothing from their authors under this Dedication.

**提案**　1.7-10. Section 1.11 [ACD-1.4 Section 1.9]. Narrower for recipients. Material sent to a project is a Contribution only if a notice was shown, where it is submitted and before it is submitted, saying that what is submitted is dedicated and that this includes its patent licence. Under ACD-1.4 a notice of the Dedication on the project was enough. Material sent to a place that puts submissions under other terms is not a Contribution, and a mark that something is not a Contribution also protects the person with whose authority it was made. Patches to a project whose notice does not say that, or does not show it where patches are sent (a bare SPDX line, for example), therefore give You nothing from those authors by submission alone. An independent application by an author under Section 10.2 remains possible.

**確認例**　窓口には識別子しかないが作者自身の公開場所で有効な通知を添えた同一差分がある。二経路を別の証拠欄に残す。

対象箇所 ・ §1.11 ・ §10.2 ・ §10.4

旧版との対照　1.4 §1.4 ・ 1.4 §1.9

### EVT17-0017　変更の評価区分に「効果同じ」を含める

第27・45・58項は効果同じと分類される。冒頭の三方向だけでは、この3項を取りこぼす。 更新前の照合記録が新しい文案まで検査済みと誤解されないよう、対象時点も限定する。

**現在**　Each item names one Section of this draft first, then, in square brackets, the Sections of ACD-1.4 it answers to, and then one direction: wider or narrower for recipients, or heavier for the person who gives or is bound. A Section whose change goes both ways has an item for each way, placed together. A word of direction says which way an item goes; it is not a check that the item is right, which is for the readers who compare the texts. Every Section of either text is named here or in the two lists at the end. The two texts are the authority. How it was checked, by 2026-12-25: every item was read against the two texts by two AI sessions other than the one that wrote it; every item of the list for ACD-1.6 was traced here, sentence by sentence; three AI models that had not seen this list listed the differences between the two texts; and a list written separately by another AI system (OpenAI Codex, 78 items) was compared with this one. What they found and the list did not say was added. Their reports, with what was not taken up and why, are in docs/architecture/acd-1.7-trials. No lawyer has checked it.

**提案**　Each item names one Section of this draft first, then, in square brackets, the corresponding Sections of ACD-1.4 or a marker for a new provision. Each item records one assessment: wider or narrower for recipients, heavier for a person who gives or is bound, or the same in effect. A Section whose change goes both ways has an item for each way, placed together. An assessment summarises the proposed reading; it is not a check that the item is right, which is for the readers who compare the texts. Every Section of either text is named here or in the two lists at the end. The two texts are the authority. Review of the list before the EVT17 edits, by 2026-12-25: Every item in that earlier list was read against the two texts by two AI sessions other than the one that wrote it; every item of the list for ACD-1.6 was traced here, sentence by sentence; three AI models that had not seen this list listed the differences between the two texts; and a list written separately by another AI system (OpenAI Codex, 78 items) was compared with this one. What they found and the list did not say was added. Their reports, with what was not taken up and why, are in docs/architecture/acd-1.7-trials. No lawyer has checked it. Later editorial proposals by OpenAI Codex (EVT17) have not undergone that review. Verify the amended entries separately before relying on them.

**確認例**　63項を再集計し、28＋22＋10＋3で全件に戻ること。旧条のない第52項も検査する。

対象箇所 ・ 1.7-27 ・ 1.7-45 ・ 1.7-52 ・ 1.7-58

### EVT17-0018　短縮前後の相互参照密度を実測で追記する

議題141後の値を足すという予告だけ残る。語が減ると参照の出現数が同じでも読み手の負担指標が上がる。

**現在**　**相互参照の密度**（開く日・2026-12-25・`ACD-1.1-SELF-AUDIT.md` §3zk と同じ道具 —— 区切り線より後、参照は `\bSections?\s+\d+(\.\d+)?`、指し先は列の形を番号ごと、語と条は草案の冒頭の This draft: と同じ数え）: 参照 76（大小文字を問わず 76）・指し先 99（2 つ以上を指す参照 16）・語 5,395・千語あたり 14.1（指し先 18.4）・条あたり 1.38・参照ゼロの条 21 / 55・自分の条を名指す参照 12（除くと千語あたり 11.9・他の条への参照ゼロの条 23 / 55）。1.6 草案の byte の写しなので 1.6 の値と同じ。議題 141 の採用の PR は、前と後の値をこの段に足す。門にはしない（閾値が無い・§3zk の逆側 2）。§3k の規律 —— 繰り返しを避けるため以外の理由で相互参照を足さない —— は 1.7 の試作にも当たる。

**提案**　**相互参照の密度**（開く日・2026-12-25・`ACD-1.1-SELF-AUDIT.md` §3zk と同じ道具 —— 区切り線より後、参照は `\bSections?\s+\d+(\.\d+)?`、指し先は列の形を番号ごと、語と条は草案の冒頭の This draft: と同じ数え）: 参照 76（大小文字を問わず 76）・指し先 99（2 つ以上を指す参照 16）・語 5,395・千語あたり 14.1（指し先 18.4）・条あたり 1.38・参照ゼロの条 21 / 55・自分の条を名指す参照 12（除くと千語あたり 11.9・他の条への参照ゼロの条 23 / 55）。1.6 草案の byte の写しなので 1.6 の値と同じ。議題 141 の文言を入れる前後で、上記の正規表現に合う参照の出現数は 76 → 76、総語数は 5,395 → 5,251、千語あたりの出現数は 14.1 → 14.5。これは列挙された指し先を個別に数える値とは異なる。門にはしない（閾値が無い・§3zk の逆側 2）。§3k の規律 —— 繰り返しを避けるため以外の理由で相互参照を足さない —— は 1.7 の試作にも当たる。

**確認例**　版説明を区切り線で除き、参照の出現数を語数で割り千倍して小数1桁にする。2つ以上の条を列挙する1か所を複数回数えない。

対象箇所

比較前 ・ 比較後

## 使う前に読む注（5 人の読みの「直し」）

元の字は直していない。使うときは、右の行のとおりに読む。全部の読みは [READINGS-3.md](READINGS-3.md)。

| 記号 | 注 |
| :-- | :-- |
| 0001〜0018 | 9 件は DELTA17 の直しと同じ所で、既に直っていた。残る 9 件を、変更の一覧に採った（本文） |
