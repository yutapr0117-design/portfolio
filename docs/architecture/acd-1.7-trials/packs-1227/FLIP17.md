# FLIP17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-27）／元の zip の sha256: `1a488d19fcd0bde6…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 1.7の説明資料に対する修正文案 20件

Aは先に反例を確認する項目。Bは精度を上げる補足。英語の資料は差し替える範囲の空白を正規化して示す。各案の分類は審査の判定ではない。

### FLIP17-0001　秘密の寄与で代理受領を初回提供に数えない

優先 A　·　[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L54–54](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L54-L54)

同じ人が初日は甲の代理で、翌日は自分のために受け取る。両日とも守秘義務はない。　§10.2の二つの否定要件を保つ。最初の日を期限にすると、翌朝置かれた狭い通知を誤って遅いと扱う。

**原文**　守秘義務を負わない 1 人への交付も含む

**修正案**　提供者のために受領する者ではなく、守秘義務も負わない外部の 1 人への交付も含む

**採用を見送る理由と注意点**　現行の「10.2 の形で」から要件は復元できる。例だけを読んでも誤解しないことに価値がある。

草案 [L549-553](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L553)、[L568-570](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L568-L570)、[L595-600](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L595-L600) ／ 1.4対照表 [1.7-60](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L511-L511)、[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522-L522)　／　関連テスト FLIP17-0091 〜 FLIP17-0135

### FLIP17-0002　1.7-55 の協力行為に対応する五つの条を戻す

優先 A　·　[CHANGES-ACD-1.7.txt L465–469](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L465-L469)

同じ権利行使への協力でも、§5.6の違反と、§7.6の署名拒絶しかない場合を分ける。　§8.2(c)の列挙は二段。協力の列挙、行為を問わない三つの約束、末文の命令を一つずつ検証できる。

**原文**　Also outside it are authorising or assisting another person to assert a claim or exercise a right in breach of the covenants, other than as the law requires, breaches of the promises of Sections 3.1, 5.1, and 7.5, and any order to perform a covenant or undertaking.

**修正案**　The limit also leaves out authorising or assisting another to assert a claim or exercise a right in breach of Section 2.5, 5.1, 5.2, 5.3 or 5.6, unless the law requires that help or authorisation. Breach of a covenant in Section 3.1, 5.1 or 7.5 is separately outside the limit, as is an order to perform any covenant or undertaking.

**採用を見送る理由と注意点**　前後を通読すれば§7.6を区別できる。固定を動かすほどの問題かは別途判断する。

草案 [L491-507](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507) ／ 1.4対照表 [1.7-55](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L461-L461) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L585-L599)　／　関連テスト FLIP17-1211 〜 FLIP17-1236

### FLIP17-0003　末尾の旧§2.6要約で事前通知を十分条件にしない

優先 A　·　[CHANGES-ACD-1.7.txt L583–585](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L583-L585)

正しい通知を見せた後、本人が特許だけを留保する。別の例では秘密投稿のまま採用されない。　いずれも表示は済んでいる。「once」だけで適用を説明すると、個人単位の辞退と効力発生時点が落ちる。

**原文**　under Section 10.4 the submission applies it, once the notice of item 1.7-10 is shown

**修正案**　Section 10.4 governs application by submission, subject to the definition in Section 1.11, the exclusions and the timing in items 1.7-10, 1.7-11 and 1.7-61 and 1.7-62

**採用を見送る理由と注意点**　この段落の目的は別文書の要否の対照に限られる。要件は重ね書きせず項番に送る。

草案 [L121-135](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)、[L584-600](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L600) ／ 1.4対照表 [1.7-10](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L91-L91)、[1.7-11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L104-L104)、[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522-L522)、[1.7-62](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L535-L535)、[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L544) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　関連テスト FLIP17-0021 〜 FLIP17-0041

### FLIP17-0004　1.7-30 の申込みに含まれる四つの対象を明示する

優先 A　·　[CHANGES-ACD-1.7.txt L293–299](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L293-L299)

不行使の約束だけに受諾が必要と仮定する。逆に権利のsurrenderだけに方式を要求する法を仮定する。　§4.2はlicence、consent、waiver、covenantを列挙する。§2.1のsurrenderまで無条件に含むとの推論を防ぐ。

**原文**　Where a law requires acceptance, the Dedication is also an irrevocable offer to everyone, made on behalf of, and binding, those Section 7.2 names as well

**修正案**　To the extent acceptance is needed for a licence, consent, waiver or covenant to arise or bind, the Dedication is an irrevocable offer to everyone, made also on behalf of and binding those Section 7.2 names

**採用を見送る理由と注意点**　四語の追加であらゆる方式違反を治癒できるとはいえない。一般化が避けられる場合だけ採る。

草案 [L300-310](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L310)、[L433-452](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452) ／ 1.4対照表 [1.7-30](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L292-L292) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L149-L152)　／　関連テスト FLIP17-1786 〜 FLIP17-1851

### FLIP17-0005　1.7-36 で措置の設置者と許諾目的を分ける

優先 A　·　[CHANGES-ACD-1.7.txt L334–335](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L334-L335)

献呈者が配布したコピーに、独立した配信事業者が自らの措置を付す。献呈者の代理で付した場合と比べる。　§5.2の許可は設置主体を問う。前の文の情報の付与者だけにこの限定が掛かる読みを防ぐ。旧§5.2の306–312行とも対照できる。

**原文**　Getting past a measure is authorised for the purpose of a permitted use; ACD-1.4 authorised it where done in such a use.

**修正案**　For a measure applied by or for the Dedicator to a copy made available, the authorisation turns on the purpose of a use the Dedication permits or purports to permit. ACD-1.4 required the act to occur in such a use.

**採用を見送る理由と注意点**　不行使の約束には同一の主体限定が書かれていない。そちらまで狭める要約は採らない。

草案 [L333-345](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L333-L345) ／ 1.4対照表 [1.7-35](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L321-L321)、[1.7-36](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L326-L326) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L306-L312)　／　関連テスト FLIP17-0789 〜 FLIP17-0815

### FLIP17-0006　開示 §3 項25 で出願の保有と登録後の支配を分ける

優先 A　·　[ACD-1.7.known-limits.md L177–177](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L177-L177)

出願を譲渡し、その後に特許が成立したが、旧出願人が当該請求項の許諾権を得ない例を置く。　定義に入ることだけで許諾は成立しない。さらに出願の拘束は§7.5が指定する範囲と時点を要する。

**原文**　The draft now reaches a patent granted on an application the Dedicator owned or controlled, and binds a person to whom such an application is assigned, but it does not name

**修正案**　Section 1.7 includes claims later granted on an application the Dedicator owned or controlled at application of the Dedication or later. Section 2.3 separately tests control of the claim and the link to the act. Sections 7.2(b) and 7.5 address a later assignee of an application on which a claim within Section 2.5(b) may be granted, as far as the law permits. The draft does not name

**採用を見送る理由と注意点**　係属中の補償請求は別論点。既存の法域別の留保文に手を付けない。

草案 [L90-100](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100)、[L180-186](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L186)、[L433-445](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L445)、[L463-470](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463-L470) ／ 1.4対照表 [1.7-7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L68-L68)、[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162-L162)、[1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412-L412)、[1.7-51](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L435-L435)　／　関連テスト FLIP17-0541 〜 FLIP17-0566

### FLIP17-0007　開示 §3 項18 の情報変更に目的の限定を補う

優先 A　·　[ACD-1.7.known-limits.md L163–163](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L163-L163)

同じ識別コードの削除で、作品の許された翻訳のために行う例と、無関係な別目的だけで行う例を対照する。　§5.2のin each caseの後ろにある目的の限定は情報の削除・変更にも関係する。§3 項16の措置の扱いと揃える。

**原文**　applied or attached to a copy that has been made available, except an alteration

**修正案**　applied or attached to a copy that has been made available. The authorisation covers removal or alteration for a use the Dedication permits or purports to permit, except an alteration

**採用を見送る理由と注意点**　作品の許諾目的は広い。本文で明示されない場面の適法性まで結論にしない。

草案 [L333-345](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L333-L345)、[L410-414](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L410-L414) ／ 1.4対照表 [1.7-36](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L326-L326)、[1.7-44](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L384-L384)　／　関連テスト FLIP17-0816 〜 FLIP17-0883

### FLIP17-0008　開示 §2 項21 の outsider の意味を固定する

優先 B　·　[ACD-1.7.known-limits.md L119–119](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L119-L119)

社外の委託先が提供者のためだけに受け取り、守秘義務を負わない場合を置く。　社外という組織境界から受領者の資格は決まらない。§10.2のneitherとnorの両方を確認する。

**原文**　one outsider who owes no confidence

**修正案**　one person who receives it neither on the provider's behalf nor under a duty of confidence

**採用を見送る理由と注意点**　outsiderを代理人でない者と読む場合の結論は同じ。逐条解説の修正と合わせて判断する。

草案 [L549-553](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L553)、[L595-600](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L595-L600) ／ 1.4対照表 [1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522-L522)　／　関連テスト FLIP17-0091 〜 FLIP17-0135

### FLIP17-0009　1.7-48 で死後の行使と執行を併記する

優先 B　·　[CHANGES-ACD-1.7.txt L419–422](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L419-L422)

死後に同意を与える権限はあるが自ら提訴できない者を仮定する。　新§7.2(c)と旧§12.4はいずれもexercise or enforce。訴える資格だけで対象者を絞ると、差として読むべき解散後の扱いがぼやける。

**原文**　Those who may enforce the Dedicator's Moral Rights in the Work, or its personal interests as an author, after its dissolution as well as after its death, are bound however their entitlement arose, for Sections 2.5(c) and 2.6.

**修正案**　Those entitled to exercise or enforce the Dedicator's Moral Rights in the Work, or any protection of its personal interests as author, after its death or dissolution are bound for Sections 2.5(c) and 2.6 however that entitlement arose.

**採用を見送る理由と注意点**　enforceを広く捉える読みでは差は小さい。別PRの7.2(b)の譲渡の修正と競合する場合は一つにまとめる。

草案 [L446-449](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L446-L449)、[L247-247](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L247-L247)、[L257-265](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L257-L265) ／ 1.4対照表 [1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412-L412) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L553-L555)　／　関連テスト FLIP17-0976 〜 FLIP17-1012

### FLIP17-0010　1.7-21 で旧§6.4の二つの請求根拠を残す

優先 B　·　[CHANGES-ACD-1.7.txt L220–223](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L220-L223)

契約文書そのものを根拠にした請求と、著作権を根拠にした請求を別々に追う。　旧§6.4のunder this Dedicationとunder any Covered Rightを分ける。§2.5(a)だけで前者をすべて説明したことにしない。

**原文**　ACD-1.4 Section 6.4 also said that no enforceable claim arises against You, under any Covered Right of the Dedicator, about a model or an output; here that is a promise in paragraph (a), which binds the Dedicator and those Section 7.2 names.

**修正案**　To the extent permitted by law, ACD-1.4 Section 6.4 addressed claims under the Dedication itself and under the Dedicator's Covered Rights concerning products of Computational Use. For Covered Rights, paragraph (a) now gives a covenant about use of the Work or a Result, binding the Dedicator and, within Section 7.2, others. See also item 1.7-29 on obligations.

**採用を見送る理由と注意点**　旧条文の全範囲は旧版の原文で確認できる。要約を短くするなら第2文でCovered Rightsに限ることを優先する。

草案 [L102-106](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106)、[L220-232](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L220-L232)、[L294-298](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)、[L433-445](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L445) ／ 1.4対照表 [1.7-21](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L201-L201)、[1.7-29](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L285-L285) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L357-L364)　／　関連テスト FLIP17-0507 〜 FLIP17-0540

### FLIP17-0011　1.7-60 で狭い通知の主体・置換・期限を揃える

優先 B　·　[CHANGES-ACD-1.7.txt L516–518](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L516-L518)

外部の投稿者が無断で公開前に狭い表示を入れた場合と、献呈者本人が同時に別条件を指定した場合を比較する。　期限内という一要件だけで勝敗を決めない。§10.2の最後の代理権の文も反映できる。

**原文**　, and a narrower notice counts only if it was placed by the time the Dedication was applied or the Contribution submitted (for one sent in confidence, see Section 10.4).

**修正案**　. A narrower notice displaces the broader one only for material put under other terms instead, and only if placed by or with the authority of the Dedicator by the time of application or, for a Contribution, submission as Section 10.4 determines for Section 10.2.

**採用を見送る理由と注意点**　only ifは元から必要条件を表す。誤りの断定ではなく、誤用を避けるための補足である。

草案 [L562-578](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L562-L578) ／ 1.4対照表 [1.7-60](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L511-L511) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L648-L661)　／　関連テスト FLIP17-0244 〜 FLIP17-0304

### FLIP17-0012　1.7-61 の単なる転送を各人について判定する

優先 B　·　[CHANGES-ACD-1.7.txt L524–526](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L524-L526)

従業員と雇用者の双方が授権する。どちらが自分の素材を用い、どちらが既存の通知と共に渡しただけかを分ける。　§10.4冒頭のEach personとthe person only passed onをつなぐ。送信ボタンを押した個人だけが例外の対象との読みを避ける。

**原文**　Material the submitter only passed on with another person's notice of the Dedication is not dedicated by the submitter.

**修正案**　For each person on whose authority the submission is made, material that person merely passed on with someone else's notice of the Dedication is outside that person's application by submission.

**採用を見送る理由と注意点**　誰の行為と評価するかは法と事実による。代理関係の成立を断定しない。

草案 [L584-595](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L595) ／ 1.4対照表 [1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522-L522) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　関連テスト FLIP17-0136 〜 FLIP17-0152

### FLIP17-0013　1.7-62 で辞退の時期と代理権を同じ文に置く

優先 B　·　[CHANGES-ACD-1.7.txt L539–543](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L539-L543)

提出後に共有記録へ書き足した辞退と、本人の権限で提出時に記した辞退を分ける。　現行の後半は旧版についてだけ時期を書く。新§10.4のat submissionを明示し、秘密投稿の§10.2の擬制を移さない。

**原文**　A statement that the Dedication does not apply must be in the Contribution or in a record published with it

**修正案**　A person declining application must say so, personally or through someone authorised, at submission in the Contribution or in a record published with it

**採用を見送る理由と注意点**　1.7-61の関連説明で推測できる。前後の重複を抑えるなら時期だけを補う。

草案 [L584-600](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L600) ／ 1.4対照表 [1.7-62](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L535-L535) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　関連テスト FLIP17-0042 〜 FLIP17-0090

### FLIP17-0014　1.7-63 の開示方法に投稿時の識別子を含める

優先 B　·　[CHANGES-ACD-1.7.txt L547–550](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L547-L550)

筆名だけで投稿した一名が適用を辞退し、別の一名が適用する。照合できる筆名はあるが戸籍名は取得していない。　§10.4の例示は、履行のため必ず実名を収集するという誤解を避ける。表示は作品に伴う点も残す。

**原文**　It need not reveal an identity they have kept private.

**修正案**　It need not publicly disclose an identity those persons have kept private. It may use the identifier under which they submitted the material. The identification accompanies the Work in a form a person or automated system can use.

**採用を見送る理由と注意点**　機械判読専用の決まった様式までは求めない。識別不能の場合の表示は先行文に残す。

草案 [L600-612](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L600-L612) ／ 1.4対照表 [1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L544) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　関連テスト FLIP17-0153 〜 FLIP17-0206

### FLIP17-0015　開示 §3 項27 に独占許諾の終了後を加える

優先 B　·　[ACD-1.7.known-limits.md L181–181](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L181-L181)

以前からの独占許諾が二年後に終わり、献呈者が無償で許諾できるようになった場合を置く。　§2.3は適用時だけでなく後発の支配も対象にする。独占期間内の制約を永久的な制約と誤読させない。

**原文**　Where the Dedicator granted an exclusive patent licence before applying this Dedication, the Dedicator cannot license within its scope without breaching an obligation, so does not control those claims under Section 1.7, and the Section 2.3 licence, which *"reaches only a Patent Claim that the Dedicator controls"*, does not reach that scope; the exclusive licensee is bound neither by the Section 2.5(b) covenant nor by Section 7.2(b), which binds only later transfers, because

**修正案**　An earlier exclusive licence may prevent the Dedicator from licensing within its scope without breaching an obligation. In the absence of control at application or later, Section 2.3 does not license those claims. If control arises later, the claim and the act must be tested under Section 2.3. By virtue of the earlier licence alone, the exclusive licensee is bound neither by Section 2.5(b) nor by Section 7.2(b), which addresses transactions after application. The general rule is that

**採用を見送る理由と注意点**　後日の許諾が過去の行為まで救うかは別。遡及を約束しない。

草案 [L90-100](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100)、[L180-186](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L186)、[L234-245](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L234-L245)、[L439-445](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L439-L445) ／ 1.4対照表 [1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162-L162)、[1.7-22](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L224-L224)、[1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412-L412)　／　関連テスト FLIP17-0343 〜 FLIP17-0383

### FLIP17-0016　旧§4.5の説明で現行§4.1の三つの留保へ戻す

優先 B　·　[CHANGES-ACD-1.7.txt L589–590](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L589-L590)

単純な再配布者と、権利を取得し§7.2で拘束される再配布者を並べる。　末尾の無限定な要約と1.7-28の条件を同時に読めるようにする。§8は義務を創設しないという読みも維持する。

**原文**　and Section 4.1 imposes nothing on You

**修正案**　and Section 4.1 imposes nothing on You in respect of Covered Material subject to the qualifications in item 1.7-28

**採用を見送る理由と注意点**　1.7-31だけで解消できる場合は参照を一つ追加するだけで足りる。

草案 [L294-298](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)、[L314-318](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318)、[L433-445](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L445) ／ 1.4対照表 [1.7-28](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L279-L279)、[1.7-31](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L300-L300) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L248-L263)　／　関連テスト FLIP17-0305 〜 FLIP17-0342

### FLIP17-0017　共有持分の行き先と例外終了の二つの判定を示す

優先 B　·　[ACD-1.7-CLAUSE-REFERENCE-DRAFT.md L25–25](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L25-L25)

持分は乙に渡る。乙は適用済みで、乙以外の単なる被許諾者は未適用とする。　§2.1でholderが替わったのは二箇所。例外を終えるため、誰の適用を待つかも変わり得る。

**原文**　共有持分の例外を、行き先が共有者のときに限る

**修正案**　共有持分の例外で、持分の行き先と、例外が終わるために適用又は拘束を調べる相手の両方を、他の共有者に限る

**採用を見送る理由と注意点**　誰が共有者かは定義されていない。共同の専用権者の分類は開示項22に残す。

草案 [L152-165](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L152-L165)、[L267-272](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L267-L272) ／ 1.4対照表 [1.7-14](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L130-L130)、[1.7-15](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L138-L138)　／　関連テスト FLIP17-0585 〜 FLIP17-0628

### FLIP17-0018　1.7-44 に虚偽表示の影響が及ぶ別条を案内する

優先 B　·　[CHANGES-ACD-1.7.txt L384–388](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L384-L388)

作者名を除いただけの場合と、通知を変更して献呈者の推奨を捏造した場合を比較する。　§6.3が直接挙げる三つの保護と、そこを参照する§5.2及び§5.4(b)は役割が異なる。

**原文**　What a false representation falls outside of is named: Sections 2.5(c), 2.5(d), and 2.6, and not the whole Dedication.

**修正案**　Section 6.3 specifies the protections it sets aside for a false representation about the Dedicator in Sections 2.5(c), 2.5(d) and 2.6. See also the distinct exceptions in Sections 5.2 and 5.4(b).

**採用を見送る理由と注意点**　§6.3の列挙自体は正しい。権利全体の終了と読める言い換えは避ける。

草案 [L333-345](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L333-L345)、[L361-362](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L361-L362)、[L410-414](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L410-L414) ／ 1.4対照表 [1.7-36](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L326-L326)、[1.7-37](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L336-L336)、[1.7-44](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L384-L384) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L511-L517)　／　関連テスト FLIP17-0884 〜 FLIP17-0926

### FLIP17-0019　1.6との差で単体流出と採用元の初回提供を区別する

優先 A　·　[CHANGES-ACD-1.7-FROM-1.6.txt L27–30](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt#L27-L30)

秘密の差分だけが先に外部に渡った。採用先の製品がその差分を含んで初めて提供されるのは後日。　§10.4は対象プロジェクト側の素材に含まれた状態での提供を指定する。差分単体が出回った日を機械的に使わない。

**原文**　until the material is first made available

**修正案**　until the material it was submitted for inclusion in is first made available with that Contribution included, as Section 10.2 describes

**採用を見送る理由と注意点**　前段で§10.4に参照がある。T458の説明を単独で引用する場面を重視する場合に採る。

草案 [L549-553](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L553)、[L568-570](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L568-L570)、[L595-600](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L595-L600) ／ 1.4対照表 [1.7-60](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L511-L511)、[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522-L522)　／　関連テスト FLIP17-0091 〜 FLIP17-0135

### FLIP17-0020　1.7-43 の権利制限と法定例外を併記する

優先 B　·　[CHANGES-ACD-1.7.txt L379–381](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L379-L381)

法の定めによる権利の範囲外だが、特定の例外条項には頼らない利用を考える。　§6.1がexceptionsとlimitationsを別々に掲げる点を対照にも残し、同条の黙示許諾との区別を維持する。

**原文**　Exhaustion, statutory exceptions, and a licence the law implies from the Dedicator's own supply are expressly left as they are

**修正案**　Exhaustion, statutory exceptions, statutory limitations on rights and licences implied by law from the Dedicator's own supply are expressly preserved

**採用を見送る理由と注意点**　法定例外に権利制限を含めて読む実務では冗長になり得る。新しい許諾を生むとは主張しない。

草案 [L397-403](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403) ／ 1.4対照表 [1.7-42](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L374-L374)、[1.7-43](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L378-L378) ／ [1.4 原文](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L519-L530)　／　関連テスト FLIP17-1737 〜 FLIP17-1785

## ACD 1.7を審査基準に当てるときの確認事項

### 最初に集める証拠

**新設の必要性が残るか。** 商用利用や再配布だけなら既存文書が強い候補になる。検証する主張は、通知の転載を条件としない再配布、利用者の提訴で消えない明文の特許許諾、作品の内容に由来する機能を持つResultの扱いが一つの文書で必要になる場面が実在するか、に絞る。三つの語が同時に載るだけでは需要を示せない。

1. 候補となる一つのソフトウェアを選び、権利者・由来・入出力・再配布形態を確認する。採用者がいなければそのまま記録する。
2. 下の候補を一つずつ当てる。実際の運用で支障がない候補が見つかったら、当該用途を新設理由から外す。
3. 1.7についても§1.7の支配、§2.3の因果、§2.5(b)の相手、§6.1の第三者の権利の順に確認する。証拠が欠ける欄に仮定を代入しない。実在する特許や採用実績はこの資料からは分からない。

| 既承認文書と原文 | 代替になり得る点 | 同じ事例で比べる点 |
|---|---|---|
| [0BSD](https://opensource.org/license/0bsd) | ソフトウェアの用途を広く認め、再配布の通知条件を置かない | 明文の特許許諾を必要とする理由を示せるか。沈黙から特許許諾の存否を断定しない |
| [Unlicense](https://opensource.org/license/unlicense) | 放棄の意思と広い利用許可を示す | 著作権の処理だけで足りるか。ACDの独立の特許規定が必要な例を確認 |
| [Apache-2.0 §§3–4](https://opensource.org/license/apache-2.0) | 寄与単体と対象作品との組合せに特許許諾を置く | 必然的侵害、所定の提訴による終了、再配布時の表示。ACDでも寄与者の組合せには対象版の限定がある |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | 特許とLarger Worksに明示的な手当てがある | 列挙された対象とACDの内容由来の要件を対照し、通知の条件を確認 |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | 明文の特許許諾があり、寄与と組合せを扱う | ソース・バイナリの条件、請求項の範囲、条件違反の扱いを同じ配布経路で比べる |

**反証の例**　架空のツールが既存モデルの性能を測っただけで、争点の機能は事前に存在していたとする。評価に作品を使っても、その事実だけでは§2.3(b)の因果の裏付けに足りない。逆に機能の由来を示せても、権利者が許諾できない請求項には§2.3が届かない。どちらも特許保護の優位性を主張する証拠には使えない。関連する比較は FLIP17-1852 〜 FLIP17-1915。

### Open Source Definition の10項目

[OSIの定義本文](https://opensource.org/osd) を基準にした内部点検。条文上の許諾と個別の配布実態を分けて読む。特許保護の広さやAIへの言及だけでOSDの要件を満たしたとは扱わない。

| 項 | 1.7の条 | 確認すべき反例 | テスト範囲 |
|---|---|---|---|
| 1 再配布 | §§2.2, 4.3, 5.4(c) | 媒体提供料に利用の許諾料が混ざる場合 | FLIP17-0654 〜 FLIP17-0702 |
| 2 ソース | §§2.2, 4.2 | 変更に使うソースがなく中間形式しか入手できない配布例。許諾と実物を別々に記録 | FLIP17-1487 〜 FLIP17-1534 |
| 3 派生物 | §§2.2, 4.3 | 変更した物を同じ条件で渡せるか。編集・集合物とadaptationの読み、上流条件も調べる | FLIP17-1535 〜 FLIP17-1578 |
| 4 原著者の完全性 | §§2.2, 6.2–6.3 | 氏名の省略だけで虚偽の推奨と扱わない。改変ソースからの実行物も確認 | FLIP17-0884 〜 FLIP17-0926 |
| 5 人・集団 | §§1.4, 4.2 | 団体の属性と投稿者が権利を与える立場を混ぜない | FLIP17-1621 〜 FLIP17-1662 |
| 6 利用分野 | §§2.2, 4.2, 4.4, 5.1 | 希望事項が別の規約で強制されていないか | FLIP17-0703 〜 FLIP17-0751 |
| 7 権利の移転 | §§2.4, 4.2, 7.4 | 原許諾と、約束の受益者としての地位を別々に確認 | FLIP17-1116 〜 FLIP17-1169 |
| 8 特定製品への依存 | §§1.2, 5.6 | 独立した部分を取り出して使う場合の扱い | FLIP17-0752 〜 FLIP17-0788 |
| 9 他のソフトウェア | §§4.3, 5.4(d) | 同梱した独立ソフトや寄与者の他製品に条件が波及しないか | FLIP17-1579 〜 FLIP17-1620 |
| 10 技術中立性 | §§1.11, 4.2, 10.4 | 事前表示が投稿者への説明か、受領者に必須のUIかを分ける | FLIP17-1663 〜 FLIP17-1680 |

### 新規ライセンスに関する残りの判断

[OSIの審査手順と新規ライセンスの基準](https://opensource.org/licenses/review-process) に基づく。次の資料で支えられる範囲のみ記録する。

| 確認対象 | 判断材料 | 保留となる例 |
|---|---|---|
| 再利用可能性 | 無関係な個人・法人が§10.1–10.4を用いる二例 | 特定ホストの機能がないと採用できない |
| 立場の対称性 | 第三者が献呈者になった時にも同じ利益と負担か | 先発の管理者だけが例外を得る |
| 重要な曖昧性・明瞭さ | §9.1の適用外も含め、二つの読みで行為の可否が変わるか | §2.2の上流条件を読むとき、別途直接許諾がない受領者の結論が割れる |
| 全ての適用形態 | 寄与・単独献呈・代理・譲渡で同じ自由を確認 | 一つの経路で他ソフトに条件が及ぶ |
| 現時点の履行可能性 | §2.5(a)の団体・素材・権利、§10.4の除外者を特定できる見本 | 特定不能な場合の扱いや当時の投稿通知の証跡が欠ける |
| 既存文書で埋まらない必要 | 上の比較と実在の採用者の説明 | 文章上の違いしか確認できない |
| 完全な本文 | 正確な版の英語全文と差分説明を分離 | 要約・変更表・外付け例外だけを提出対象にしている |

**提出主体が確認する事項**　自然人の提出者、管理者と連絡先、固有名と版、実際の採用例、識別子の有無、利用可能な分類、起草経緯・法的レビューの有無を確認。OSD全体と、とくに3・5・6・9への適合を明示できる根拠を検討する。AIで作成した案やここでの機械検査を人間の法的レビューとして記録しない。公開議論と正式審査を区別し、審査中の改訂については公式手順を確認する。内部の7日ルールはリポジトリ独自の管理手順。実際の投稿は行っていない。
