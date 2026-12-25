# QC17 の手書きの冊 —— 変更一覧の案 25・既存ライセンスの比較 6（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `8ae74c53b30a6748…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。 冊の中の相対の link は元の zip の中を指す。

## 1.4と1.7の差をどう説明するか

作成者　OpenAI Codex　／　未採用の25案

[ACD-1.6-EFFECT-DIFF.md] と [ACD-1.6-GATE.md] を基にした編集メモ。1.6からの新しい変更を列挙したものではない。以下の相対リンクは各PR案を開く。

### [QC17-0001](../pairs/QC17-0001/pr.md)　承継会社の固有特許を取得分と分ける

合併前の自社特許、消滅会社からの移転分、合併後の独自出願を三列に置く。承継だけで第一列と第三列に許諾を及ぼす読みを点検する。

Under 1.4 a recipient could argue that a successor’s own patents were included. Succession alone does not make the successor a Dedicator in this draft. Section 7.2(a) binds it as to what it acquires from the Dedicator after application. That distinction may narrow recipient protection.

受領者から見た整理　**狭まり得る**　／　旧項 1.5-3 1.6-46 1.6-60　／　1.7 [§1.3] ・ [§7.2] ・ [§1.7]

### [QC17-0002](../pairs/QC17-0002/pr.md)　投稿先の一般表示では足りない場面を示す

リポジトリのトップに版名だけがある場合と、送信前に投稿者が特許を含む説明を目にする場合を比較する。

A general project notice could support the contribution route under 1.4. The draft requires notice at the point of submission, shown to the person before submission and expressly covering the patent licence. Without that notice, do not infer a grant through this route, even if the patch is merged.

受領者から見た整理　**狭まり得る**　／　旧項 1.5-20 1.6-13 1.6-39 1.6-59 1.6-68　／　1.7 [§1.11] ・ [§10.4]

### [QC17-0003](../pairs/QC17-0003/pr.md)　管理団体からの請求と本人の徴収を分ける

楽曲の権利を適用前に委ねた人が、本人名義で請求する場合と団体から分配を受ける場合を別に確認する。

Unlike 1.4, the draft expressly excuses withdrawal or action against a collecting society for qualifying prior arrangements. The recipient may still face a society bill. The direct-collection waiver does not expressly bar society distributions. The Dedicator must identify the society, material and rights.

受領者から見た整理　**狭まり得る**　／　旧項 1.6-61 1.6-69 1.6-75 1.6-83　／　1.7 [§2.5] ・ [§2.1] ・ [§6.1]

### [QC17-0004](../pairs/QC17-0004/pr.md)　免責の例外で法が許す場合を残す

免責が許されると仮定して重過失と通常の物損を比較する。投稿から献呈者になった者も当事者に含める。

Section 8.2(a) leaves fraud, wilful misconduct, gross negligence and death or personal injury resulting from negligence outside the limit even if exclusion would be lawful. This can expose a Dedicator, including a contributing Dedicator, beyond the mandatory exceptions in 1.4. It does not create liability.

献呈者から見た整理　**負担増の可能性**　／　旧項 1.6-29 1.6-57　／　1.7 [§8.2] ・ [§10.4]

### [QC17-0005](../pairs/QC17-0005/pr.md)　組み合わせの許諾を寄稿経路別に記す

公開版と組み合わせることが文書化された別部品と、投稿後に初めて追加された部品を区別する。

Compared with 1.4 the draft expressly addresses combinations designed, documented or reasonably expected for use with the Work. For a Dedicator acting solely through §10.4 the combination in §2.3(a) is confined to the host at first inclusion, or at submission if never included. Control and infringement still matter.

受領者から見た整理　**条件別**　／　旧項 1.5-5 1.6-63 1.6-92 1.6-95　／　1.7 [§2.3] ・ [§1.7] ・ [§10.4]

### [QC17-0006](../pairs/QC17-0006/pr.md)　処理の起点と特徴の由来を分離する

同じ初期データで、特徴を内容から学んだ場合と、後の工程が独立に特徴を追加した場合を照合する。

The partial-causation language in 1.4 gives way to specific links to content. Mere processing or use as a starting point does not establish learning or extraction. A recipient may lose an argument, even though no minimum amount is required. A feature taught or embodied by the Work has a separate route.

受領者から見た整理　**狭まり得る**　／　旧項 1.5-6 1.6-71　／　1.7 [§2.3] ・ [§1.8] ・ [§1.9]

### [QC17-0007](../pairs/QC17-0007/pr.md)　所有しても支配できない特許の扱いを記す

許諾に第三者への支払が常に要る権利を置く。許諾と不行使の約束を別欄にする。

Ownership was an alternative to control in the 1.4 grant. An owned claim may now meet the definition yet fail the control test for the licence. Section 2.5(b) can still bar assertion for qualifying acts. A promise by one owner does not supply every co-owner’s permission.

受領者から見た整理　**狭まり得る**　／　旧項 1.6-20 1.6-55 1.6-78　／　1.7 [§1.7] ・ [§2.3] ・ [§2.5]

### [QC17-0008](../pairs/QC17-0008/pr.md)　契約による援助の例外を正しい段落へ戻す

権利者のための契約上の援助、自らの権利行使、献呈後の追加義務を分ける。

The draft covers matching claims the Dedicator can enforce but does not own. Section 2.5(b) permits assistance to the owner as required by a pre-existing contract on its terms at application. This exception does not authorise the Dedicator’s own suit. It qualifies the protection against assistance.

受領者から見た整理　**条件別**　／　旧項 1.6-41 1.6-54 1.6-56　／　1.7 [§2.5] ・ [§8.2]

### [QC17-0009](../pairs/QC17-0009/pr.md)　取得速度だけの制限を専用端末の指定と区別する

毎分の取得数だけを制限する場合、特定ソフトを要求する場合、取得済みの写しの利用回数を制限する場合の三つを比較する。

Unlike the unlimited extraction language in 1.4, §5.5(b) leaves a term limited to the rate of obtaining a supplied copy outside §§2.5(d), 5.1 and 5.2. The exception does not mention access technology or post-delivery use. This may narrow protection at the point of collection.

受領者から見た整理　**狭まり得る**　／　旧項 1.5-32 1.6-85 1.6-88 1.6-90 1.6-91　／　1.7 [§5.5] ・ [§5.6] ・ [§5.1]

### [QC17-0010](../pairs/QC17-0010/pr.md)　黙示許諾の限定と供給から生じる余地を併記する

特許以外の権利、本文からの推論、献呈者自身の供給に法が与える効果を三つに分ける。

The new express bar concerns an implied patent licence beyond the text. It preserves licences implied by law from the Dedicator’s own supply, statutory limits and exhaustion. Do not extend that bar to every kind of grant or read it as a promise that an implied licence exists.

受領者から見た整理　**条件別**　／　旧項 1.5-15 1.6-10 1.6-43 1.6-66　／　1.7 [§6.1] ・ [§10.7]

### [QC17-0011](../pairs/QC17-0011/pr.md)　第三者の権利について例外を列挙する

関係のない人物が保有する権利と、適用後に譲り受けた人物の権利を分ける。

Where 1.4 broadly disclaimed effects on others’ rights, §6.1 now names §§2.3, 2.5(d) and 7.2 as exceptions. Check which relationship the text actually specifies. It gives no assurance that unrelated third-party rights are cleared or that an undertaking will bind every transferee.

第三者から見た整理　**条件別**　／　旧項 1.6-64 1.6-78　／　1.7 [§6.1] ・ [§7.2] ・ [§2.5] ・ [§2.3]

### [QC17-0012](../pairs/QC17-0012/pr.md)　承諾を必要とする法域で申込みの対象を示す

承諾を要すると仮定し、許諾、同意、放棄、約束を一つずつ追う。利用による承諾と第8節の関係は留保する。

The draft adds an irrevocable offer where acceptance is legally required for a licence, consent, waiver or covenant. A permitted act may accept it. Section 4.1 now refers expressly to §8. Review the possible effect of use on the liability terms without turning prior assent into a universal prerequisite.

受領者から見た整理　**条件別**　／　旧項 1.6-36 1.6-52 1.6-58 1.6-79　／　1.7 [§4.2] ・ [§4.1] ・ [§8.2]

### [QC17-0013](../pairs/QC17-0013/pr.md)　素材ごとに適用時点を記録する

本体公開の翌年に追加したファイルと、秘密保持下で先に提出された寄稿を同日扱いにしない。

The draft specifies application time for each item of material. The first release of one file does not set the clock for later files. For confidential submissions read the special timing and look-back rules in §10.4 before assigning a date.

献呈者から見た整理　**時点の明確化**　／　旧項 1.6-65 1.6-68　／　1.7 [§1.12] ・ [§10.2] ・ [§10.4]

### [QC17-0014](../pairs/QC17-0014/pr.md)　失った支配を取り戻す場合を残す

最初に支配した時点だけを記した台帳と、適用後に支配が回復した時点も記した台帳を比べる。

For the grant now tied to control, test control at application or at any later time. A later period of restored control can qualify even when the first period ended before application. Do not infer from this timing rule that a licence already given lapses upon loss of control.

受領者から見た整理　**時点の明確化**　／　旧項 1.6-20 1.6-55　／　1.7 [§1.7] ・ [§2.3] ・ [§2.4]

### [QC17-0015](../pairs/QC17-0015/pr.md)　人格権の約束と放棄で主語を分ける

共著者の人格権行使を助ける場合と、本人が自分の権利を放棄する場合を比較する。

Read §2.5(c) as addressing any Moral Rights in the Work for the Dedicator’s conduct, including assistance. Section 2.6 speaks of the Dedicator’s own rights. Keeping those objects distinct avoids describing a waiver of somebody else’s rights. Check §6.3 separately.

献呈者から見た整理　**範囲の明確化**　／　旧項 1.5-8 1.6-3　／　1.7 [§2.5] ・ [§2.6] ・ [§6.3]

### [QC17-0016](../pairs/QC17-0016/pr.md)　保証条項に残る法の上限を示す

第2.7条を隠しても第8.1条冒頭の限定が残るかを確かめる。

The warranty disclaimer now opens with its own legal-limit qualification. Section 2.7 also sets a general limit. A consolidation note should retain both locations so that no reader infers that the express qualification disappeared from §8.1.

献呈者から見た整理　**参照の訂正**　／　旧項 1.6-44 1.6-91　／　1.7 [§8.1] ・ [§2.7]

### [QC17-0017](../pairs/QC17-0017/pr.md)　私信と公開記録での留保を区別する

投稿と同時に別の私信で特許を留保した場合と、公開添付記録に書いた場合を比較する。

The draft specifies where and when to mark an exclusion or state a reservation of rights on submission. A separate private message may fail. Withholding part of the grant under §10.4 withholds the whole for the represented person, without deciding another person’s application.

寄稿者から見た整理　**負担増の可能性**　／　旧項 1.6-13 1.6-38 1.6-77 1.6-81　／　1.7 [§1.11] ・ [§10.4]

### [QC17-0018](../pairs/QC17-0018/pr.md)　フォークで引き継いだ表示の射程を限定する

上流の表示を残して追加した新しいモジュールと、追加者が明示的に対象にしたモジュールを照合する。

A notice left in a fork does not by itself apply the draft to neighbouring additions. Distinguish passing on another’s notice from an act a reasonable recipient would understand as application. An independent notice or qualifying contribution must be assessed on its own facts.

受領者から見た整理　**狭まり得る**　／　旧項 1.5-16 1.6-24 1.6-37 1.6-71　／　1.7 [§10.2] ・ [§10.4]

### [QC17-0019](../pairs/QC17-0019/pr.md)　共有持分の放棄が延期される条件を記す

放棄した持分が他の保持者へ移るという仮定を置き、全員が拘束される前と後を比較する。

The draft defers surrender of a share if surrender would pass it to another holder, until every other holder has applied the text to its share or is bound under §7.2. Test the independent licence in the meantime. This protection has a cost in delayed surrender.

受領者から見た整理　**条件別**　／　旧項 1.6-42 1.6-79　／　1.7 [§2.1] ・ [§2.2] ・ [§2.7] ・ [§7.2]

### [QC17-0020](../pairs/QC17-0020/pr.md)　借りた権利の再許諾可能部分を区切る

上流への支払なしで再許諾できる部分と、利用者ごとに支払う必要がある部分を分ける。

A right held under licence is expressly outside surrender and waiver in §2.1. Section 2.2 reaches only the portion grantable without breach or payment to another person at the stated time or later. Retain this limit even if the copyright grant is summarised broadly.

受領者から見た整理　**狭まり得る**　／　旧項 1.6-96　／　1.7 [§2.1] ・ [§2.2]

### [QC17-0021](../pairs/QC17-0021/pr.md)　特許出願の移転と登録前の請求を分ける

出願の譲渡後に登録された請求項と、登録前の行為についての補償請求を分ける。E106(ii)は保留する。

The definition now includes claims later granted on qualifying applications. Track the transfer covenant and §7.2 separately from the licence’s control test and the non-assertion covenant. The text does not expressly name compensation for acts pending grant. Keep E106(ii) open.

受領者から見た整理　**条件別**　／　旧項 1.6-90　／　1.7 [§1.7] ・ [§2.3] ・ [§2.5] ・ [§7.2] ・ [§7.5]

### [QC17-0022](../pairs/QC17-0022/pr.md)　譲渡時の約束違反と登録への協力を分離する

条件を付けずに譲渡した事例と、登録の署名依頼を拒んだ事例を対照にする。損害賠償と履行命令を分ける。

The draft adds transfer and registration undertakings. Section 8.2(c) expressly names breach of §7.5 but does not list §7.6 in that limb. Section 8.2 separately preserves orders to perform undertakings. This does not establish that damages or performance will be awarded.

献呈者から見た整理　**負担増の可能性**　／　旧項 1.6-19 1.6-51 1.6-59 1.6-91　／　1.7 [§7.5] ・ [§7.6] ・ [§8.2]

### [QC17-0023](../pairs/QC17-0023/pr.md)　名称の真実の参照と虚偽の推奨表示を分ける

由来を正しく書いた説明、既存表示の保持、架空の推奨をうたう広告を比較する。

The draft narrows the trademark and name carve-out for claims resting solely on retained notices, omitted attribution or the specified nominative use. It does not grant a mark. A separate false endorsement still engages §6.3.

受領者から見た整理　**条件別**　／　旧項 1.5-14 1.6-62 1.6-70　／　1.7 [§5.4] ・ [§6.2] ・ [§6.3]

### [QC17-0024](../pairs/QC17-0024/pr.md)　利用条件と寄稿時の確認事項を区別する

寄稿の権限を確認する条件と、作品の再利用を非商用に限る条件を比較する。

The draft distinguishes a term addressed to a submitter about that contribution from a restriction or duty concerning use of the Work or a Result. A qualifying §5.4(d) term alone does not switch the submission to a different licence. Test any actual alternative terms separately.

寄稿者から見た整理　**条件別**　／　旧項 1.6-40 1.6-70　／　1.7 [§1.11] ・ [§5.4] ・ [§5.1]

### [QC17-0025](../pairs/QC17-0025/pr.md)　保証の例示を削った効果を断定しない

誤りのないこと、非侵害、更新の三点を比較し、明記が消えたものと一般免責で検討するものに分ける。

The shorter disclaimer no longer enumerates accuracy or freedom from defects. Non-infringement remains in the list. The maintenance sentence also drops explicit references to updates and corrections. These omissions alone do not establish an affirmative warranty or support duty.

献呈者から見た整理　**列挙の変更**　／　旧項 1.5-21 1.6-25　／　1.7 [§8.1]

---

## 既存の選択肢から始める6件の対照

作成者　OpenAI Codex

[OSI審査手順]を念頭に置いた仮想事例。新規性と必要性を分ける。外部での利用実績は未確認。

### [QC17-0026](../pairs/QC17-0026/pr.md)　MIT-0

組み込み用ライブラリを無記名で製品に入れ、再許諾する。

MIT-0 permits broad reuse and sublicensing without a notice-retention condition. The draft separately describes a patent route for computing and resulting data.

無記名の再配布と再許諾だけで足り、明示の特許経路を必要としないならMIT-0を第一候補に残す。特許を支配できる主体、対象行為、内容に由来する侵害特徴の例を一つずつ示す。実例がなければ必要性は仮説に留める。

[MIT-0の掲載本文]

### [QC17-0027](../pairs/QC17-0027/pr.md)　0BSD

ソースも配布する小さな検索ツールを任意の価格で提供し、別の組織が索引に入れる。

0BSD offers short, purpose-neutral permission covering modification and distribution with or without payment. ACD also addresses the Dedicator’s treatment of mining reservations.

通常のソフトウェア利用と再配布で用が足りるなら0BSDの簡潔さが優先される。後から付いた留保信号が現実の工程を止めた証拠と、第3.1条がその発信者に及ぶ根拠を求める。

[0BSDの掲載本文]

### [QC17-0028](../pairs/QC17-0028/pr.md)　Unlicense

権利放棄の効果が不明な地域でも同じ配布物を提供する。

The Unlicense combines public-domain language with broad permission. ACD spells out independent mechanisms and addresses a co-owner’s share that would pass to another holder.

一人の著作者が一般的な公有化と利用許可を望むだけならUnlicenseで足りる可能性がある。持分の移転が問題になる実例で、どの独立の許諾を必要としたかを照合する。どちらの効力も法域ごとに断定しない。

[Unlicenseの掲載本文]

### [QC17-0029](../pairs/QC17-0029/pr.md)　BSD-2-Clause-Patent

プラグインを最初に組み込んだ後、別の版を利用したモデルに同じ機能が現れる。

BSD+Patent has notice conditions and an express patent grant tied to contributions and specified combinations. ACD also tests a content link for computational use and results. Its contribution-only host rule applies to §2.3(a).

組み込み時の組み合わせが課題で表示条件にも対応できるなら、既存の特許条項を先に評価する。同一の請求項を当て、組み込み時の組み合わせと、学習された特徴の経路で結論が変わる根拠を示す。

[BSD-2-Clause-Patentの掲載本文]

### [QC17-0030](../pairs/QC17-0030/pr.md)　Apache-2.0

配布後に受領者が当該作品の特許侵害を主張して提訴する。

Apache 2.0 §3 ends its patent licences for the Work on specified litigation. Section 4 sets redistribution duties. ACD §4.1 rules out termination under the draft for litigation and §4.2 dispenses with specified notices.

定められた訴訟での特許許諾終了と再配布義務が運用目的に合うならApache-2.0を候補に残す。非終了が必要な受領者側の理由と、その選択を受け入れられる権利者側の理由を同じ事例で求める。

[Apache-2.0の掲載本文]

### [QC17-0031](../pairs/QC17-0031/pr.md)　UPL

将来の統合先を予測できない部品について、出荷後の組み合わせと生成物を調べる。

UPL 1.0 can identify larger works through an accompanying list and requires a notice or reference with its copyright notice. ACD uses defined combination and content tests with a distinct contribution rule.

統合先を事前に特定できて通知も維持できるなら、UPLの列挙方式で課題が解消しないかを試す。未列挙の統合先について設計・文書・合理的予測の資料を確認する。ACDなら自動的に届くとは扱わない。

[UPLの掲載本文]

## 使う前に読む注（5 人の読みの「直し」）

元の字は直していない。使うときは、右の行のとおりに読む。全部の読みは [READINGS.md](READINGS.md)。

| 記号 | 注 |
| :-- | :-- |
| 0019 | *holder* は、決まった字では *co-owner*（採掘） |
