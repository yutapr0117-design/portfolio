# EDIT27 の手書きの冊 1/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `1296593ee9a50615…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## まず決めたいこと

全件を開く　／　改訂28条の通読　／　差分の記録　／　検証範囲

### 最初の選択は、上流条件があるときに何を許諾するか

Oが画像変換器の数表を作り、Dにだけ「次の利用者も表示を残す場合に限り再許諾可」と伝えた。Rは数表を組み込んで改変版を配りたい。OからRへの別許諾はない。Dが書いた変換コード部分についてはDが全権利を持つ。これを仮例にする。

| Rの状態 | 条件ごと渡せる読み | 0001の案 |
| --- | --- | --- |
| 表示を残す | 数表の配布根拠がD経由で生じ得る | 数表についてはD経由の根拠なし |
| 表示を外す | 条件を満たさない | 数表についてはD経由の根拠なし |
| Oから別途無条件の許諾を得る | Oの許諾が使える | Oの許諾が使える |
| 数表を除き、D自身の変換コードだけを配る | Dの許諾を検討 | Dの許諾を検討 |

**推奨する方向**　0001と0014を一緒に読む。受領者の追加義務を必要とする上流の権利は、その範囲で通さない。時期をまたいで別々に成立した権限と無償性をつなぎ合わせない。上流から別に得られる権利を維持する。

**採用しない理由になり得る点**　表示を残す意思があるRでも、Oが直接許諾しない限り表を配れなくなる。上流の条件を自分で満たして他人には追加条件を課さずに済むDは区別する。第三者の権利があることを知らない受領者には依然として誤認の危険がある。第三者部品を含む採用例で、誰が誰に何を許したかを一覧にしてから判断したい。

### 併せて読む改訂

| 順番 | 読む案 | 採る理由と取りこぼし |
| --- | --- | --- |
| 1 | 0004・0013 | 改変ソースとそこから構築した実行物の同条件配布を明記。別ツールや外注先の著作権まで許諾したとは書かない。 |
| 2 | 0003・0008・0032 | 承継人の取得分と元から持つ特許を分け、合意した引渡し代金の例外を取得分にも及ぼす。既存の§5.5にあるサービス主体の問題は残る。 |
| 3 | 0002・0005・0006・0012・0031 | 誰が送信を認め、どの告知をいつ見たかを先に確認。別作品に適用しただけでは以前の寄稿の特許範囲を広げない。 |
| 4 | 0007・0016・0017・0027・0028 | 所有・支配・行使の三欄を使う。評価だけに使ったWと特徴自体を教えたW、権利者への援助とDの主張を分ける。 |
| 5 | 0009・0010・0011 | 速度、法による登録、団体の留保は実例が必要。特に0010は実際の適用法と回避できない手続を特定できないときは保留する。 |
| 6 | 0015・0022・0030 | 除外の明示、提供者の限定、解釈順は現行の広い読みより利用者に不利になり得る。範囲の縮小を許容するかを別々に決定する。 |

P0は先に採否を判断する案。全採用の推薦を表すものではない。0004と0013を片方だけ採ると、許諾と配布条件で違う言い方が残る。0001単独では時期の問題は解けない。0010を外しても、公式審査での実行可能性の説明は必要になる。

### 既存ライセンスで足りるか

**想定する一件**　通信が途切れる端末に識別用ライブラリを搭載し、端末はコードを配布する。第三者は同じ資料から得た特徴を使って、元コードを含まない別のモデルを供給する。Dはその特徴を対象にした特許請求項を自由に許諾できる。Dが持たない権利と、Dが支配しない特許はこの検証の対象から外す。

| 比較先の公表文 | 先に試す既存の経路 | この例で確認が残る差 |
| --- | --- | --- |
| [The Unlicense](https://opensource.org/license/unlicense) | パブリックドメインへの献呈と広いソフトウェア利用の許容 | 明示的な特許の対象と特徴の由来まで一つの文書に求める必要があるか |
| [MIT-0](https://opensource.org/license/mit-0) ／ [0BSD](https://opensource.org/license/0bsd) | 表示の引き継ぎを要求しない短い許可。コードの配布が主目的なら有力 | 特許の明示的な許諾と不行使の区別が要るか。黙示の許諾の有無は断定しない |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | 寄稿と組合せについて必要侵害を試す。通知を維持できる配布を先に検討 | 後発モデルの特徴に関する請求項を寄稿時の組合せで説明できるか |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | 未改変のソフトと指定したLarger Worksの特許を検討。既知の端末なら指定の可否を確かめる | 事前に特定できない別実装への適用と、元ソフトを実際にコピーする場面での表示負担を分ける |
| [Apache-2.0](https://opensource.org/license/apache-2.0) | §3の寄稿・結合・訴訟、§4の配布を確認 | 後発の特徴が寄稿又は寄稿先との組合せで必ず侵害されるか。対象訴訟時の特許許諾終了と§4.1の差も残る |

モデル単体がコードを含まない場合、コードの再配布に関する通知義務をモデルにも当然に課す比較はしない。既存の一つで足りる場合、指定した機器を列挙できる場合、特許の不行使を別の文書で確実に全受領者へ届けられる場合には、新設理由は弱くなる。例は仮説であり採用実績ではない。比較した6件だけで全承認済みライセンスに空白があるとは結論しない。

#### English discussion draft

The use case to test is a library distributed in devices and a later model that contains no copy of that library. We would like to know whether a recipient can identify a grant for a patent claim covering a feature learned from the library, even if the later implementation was unknown at release. The proposed grant still requires control of the claim and a link to the feature. Merely evaluating a pre-existing feature does not establish that link. An enforceable claim outside the grant may present a separate question under the covenant. A concrete deployment using an existing licence would be strong evidence against the need for a new one. We have not established that need by counting textual differences.

### 審査資料を仕上げるとき

[Open Source Definition](https://opensource.org/osd) と [The License Review Process](https://opensource.org/licenses/review-process) を基準にした。新規基準の番号は同ページの Standard for new licenses に対応する。下表は審査への論点整理で、適合証明ではない。

| 観点 | 検証の入口 | 残る問い |
| --- | --- | --- |
| OSD 1・2・3・4 | 0004、0008、0009、0013 | 有償での配布、改変ビルド、変更に適した形のソースへの実際の到達を別々に示せるか。許諾にソース公開義務を足すだけで済ませない。 |
| OSD 5・6・7 | 0001、0003、0010、0011、0014 | 人、目的、配布経路を変えた際にも独立の許諾をたどれるか。登録を許諾の前提にしていないか。 |
| OSD 8・9・10 | 0004、0005、0009、0015 | 単体で取り出した部品と同梱品の範囲を区別できるか。特定の投稿画面や取得技術を必須にしていないか。 |
| 新規基準1・2 | 0003、0008、0020、0021 | 別組織でも条文を変えずに使えるか。献呈者だけの責任制限がどこまで正当化されるか。 |
| 新規基準3・4・5・6 | 0001、0002、0006、0007、0010、0019 | 読みが変わると権利を失う人は誰か。すべての適用形態と実際に履行できる証拠を確かめたか。 |
| 新規基準7・8 | 上の同一事例と比較表 | 実例で既存ライセンスでは満たせない必要性を示せるか。選んだ変更を一つの完全な平文に統合できたか。 |

正式提出なら、版と一意の名称を確定し、実在する個人の提出者、管理者・連絡先、採用実績、法務確認の有無、既存の識別子があればその情報を事実どおりに記す。OSD全体、とりわけ3・5・6・9に関する明示的な適合表明は、根拠を確認した提出者が行う。法的レビュー未実施という基準草案の記録をこの資料で更新しない。審査中に本文を差し替えず、既に審査中の版を改訂する場合は公式手続を確認する。

## 改訂する28条の通読用抜粋

### §1.3　0032

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L62)　／　解釈を明記

      1.3  "Dedicator" means each person who applies this Dedication to the Work. A
           person applies this Dedication when it is applied by that person or with
           that person's authority. For each Dedicator, the Work is the material to
           which that Dedicator has applied this Dedication. This Dedication
           operates severally. One Dedicator's ineffective act does not affect
           another's. Neither succession nor being bound under Section 7.2 by
           itself makes anyone a Dedicator or brings that person's independent
           rights into the grants. Section 7.2 states the extent of the obligations
           that follow.

### §1.6　0025

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L80)　／　範囲を限定

      1.6  "Covered Rights" means every right in the Work the Dedicator holds or may
           later hold anywhere, whether or not presently known or subsisting. These
           include copyright, rights in performances, recordings and broadcasts, sui
           generis database rights, rights against unfair extraction, and any
           similar right. Covered Rights exclude title to physical objects, patent
           rights, Moral Rights, rights in trademarks and names, and data
           protection, privacy, publicity and personality rights. A right that is a
           Covered Right when the Dedicator
           applies this Dedication or at any later time remains one after the
           Dedicator ceases to hold it.

### §1.7　0027

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L90)　／　時間軸を統一

      1.7  "Patent Claims" means patent claims the Dedicator owns, alone or
           jointly, or controls at application of this Dedication or at any later
           time, including after that ownership or control ends. The term also
           includes claims later granted on applications the Dedicator owned or
           controlled at any such time. The Dedicator controls a patent claim at a
           given time if and only if it can then license it under Sections 2.3 and
           2.4 without breaching an obligation to, or incurring a payment to,
           another person. For any other right the same test applies to making the
           covenant in Section 2.5.

### §1.11　0005

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L121)　／　解釈を明記

      1.11 "Contribution" means material intentionally submitted by or on behalf of
           a person for inclusion in a Dedicator's Work or in material offered
           under a notice of this Dedication. Submission must be to a Dedicator,
           repository or forum offering that Work or material to the public or to
           invited contributors. Before submission, the submitter must be shown a
           notice at the point of submission stating that material submitted for
           inclusion is dedicated under this Dedication, including its patent
           licence. Material is
           excluded if it is marked, when it is sent, in the material or in a record
           published with it, as being for discussion only, or is submitted to a
           repository or forum that puts such submissions under other terms instead.
           A Section 5.4(d) term alone does not do so. Material that a person marks,
           when it is submitted, in the material or in a record published with it,
           as not being a Contribution is excluded as to that person, and as to any
           person with whose authority that person marks it.

### §2.1　0018

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L152)　／　解釈を選択

      2.1  Dedication. Subject to the exception that follows, the Dedicator
           irrevocably surrenders all Covered Rights, for their full terms including
           any extension, restoration or revival, and places the Work in the public
           domain wherever such an act is given effect. If surrender would pass a
           share to another co-owner, that share is excepted until each other owner
           of a share in the same right has applied this Dedication to its share or
           is bound as to it under Section 7.2. An exclusive licence alone does not
           make its holder a co-owner. Surrender transfers no rights.
           The Dedicator likewise waives any Covered Right the law permits to be
           waived but not surrendered. The surrender and the waiver include any
           right, whether it arose before or after this Dedication was applied,
           under the Covered Rights to compensation, remuneration, levy, or royalty.
           Neither reaches a right the Dedicator has under a licence.

### §2.2　0001 ・ 0013

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L165)　／　範囲を選択 ・ 明文化

      2.2  Licence. The Dedicator grants You a licence to exercise all Covered
           Rights for any purpose, in any form (including source and object code),
           by any present or future means. The licence includes any Computational
           Use of the Work. You may use, study, reverse engineer, reproduce,
           extract, re-utilise, adapt, modify, translate and arrange the Work and
           prepare derivative and collective works based on it. You may perform,
           display, broadcast, communicate to the public, publish, distribute,
           lend, rent, sell and sublicense the Work and any such adaptation,
           derivative work or collective work, including software built from
           modified source. The purpose of this Dedication is to permit every use,
           known or unknown, as fully as if no
           Covered Right subsisted. For a Covered Right the Dedicator holds under a
           licence, this Section grants only what the Dedicator can grant on the
           terms of this Dedication, without imposing any additional condition on
           You, breaching an obligation to another person or incurring a payment to
           another person, when this Section first reaches that right or at any
           later time. This does not affect any licence You have from another
           source.

### §2.3　0002 ・ 0016

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L180)　／　範囲を選択 ・ 因果の明文化

      2.3  Patent licence. The Dedicator grants You a licence under the Patent
           Claims to make any Computational Use of the Work, and to make, have made,
           use, offer, sell, lend, lease, import, export, keep, possess, and
           otherwise practise or transfer Covered Material. The licence reaches only
           a Patent Claim that the Dedicator controls when this Dedication is
           applied or at any later time, and that such an act would infringe, on any
           theory:

           (a)  as to the Work or anything derived from it, where the infringement
                is caused by subject matter in the Work, alone or combined with
                material with which it is designed, documented, or reasonably
                expected to be used; or

           (b)  as to Computational Use or a Result, where the infringing feature is
                one that the Work teaches or embodies, that is extracted from its
                content, or that is learned from its content by processing it alone
                or with other material, however much or little of the Work was used.
                Processing the Work, using it as a starting point or selecting a
                pre-existing feature by testing it against the Work does not by
                itself establish extraction or learning from the Work. A feature
                the Work teaches or embodies satisfies this test of origin even
                without extraction or learning.

           For each Contribution to which the Dedicator applies this Dedication
           solely under Section 10.4, paragraph (a) covers combinations of that
           Contribution only with its host material as it stood at first inclusion
           or, if never included, at submission. The host material is the material
           in which the submitter sought to include the Contribution. Applying this
           Dedication to other material does not lift this limit.

### §2.4　0014

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L207)　／　開始時を選択

      2.4  Terms of the licences. The licences in Sections 2.2 and 2.3 are
           worldwide, royalty-free, non-exclusive, sublicensable, and transferable.
           They are irrevocable for the full term of each Covered Right and Patent
           Claim they reach, including any extension, restoration or revival of that
           right or claim. None of these licences lapses because it is not
           exercised. Each person holds each licence directly from the Dedicator,
           regardless of supply, receipt or action. For each right or claim, the
           licence begins upon application of this Dedication or, if later, when
           all requirements for that grant first coincide.

### §2.5　0017 ・ 0028

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L216)　／　例外を限定 ・ 解釈を明記

      2.5  Covenant. The Dedicator covenants not to assert or exercise against You,
           and not to authorise or assist any other person to assert or exercise
           against You:

           (a)  any Covered Right for any use of the Work or any Result. Paragraph
                (a) does not require the Dedicator to withdraw a right from, or to
                act against, a collective management organisation to which the
                Dedicator assigned or entrusted it before applying this Dedication,
                while that assignment or entrustment continues on the terms then
                agreed or as later changed without the Dedicator's agreement. The
                Dedicator nevertheless waives, so far as it can, any right to
                collect royalties directly from You for the use of the Work. The
                Dedicator will identify, in a form that accompanies the Work, the
                organisation, the material, and the rights it so assigned or
                entrusted, when it applies this Dedication to, or includes in the
                Work, that material, so that a person or an automated system can
                determine them;

           (b)  any Patent Claim, whether or not controlled, or any other patent
                claim the Dedicator is entitled to enforce, if an act described in
                Section 2.3 would infringe it in the circumstances specified there,
                in respect of that act. The same covenant protects anyone who
                obtains, directly or indirectly, anything made by an act that
                Section 2.3 describes, in respect of that thing. For a patent claim
                the Dedicator may enforce but does not own, paragraph (b) permits
                assistance to its owner in asserting or exercising it only as
                required by a contract the Dedicator made before application to the
                material in question, on its terms at the time of that application.
                This exception does not permit the Dedicator's own assertion or
                exercise of the claim;

           (c)  any Moral Rights in the Work; or

           (d)  any other claim, known or unknown, treating a use of the Work or of
                any Result, which this Dedication permits or purports to permit, as
                wrongful, or as without legal basis, by reason of its being such a
                use or of what the Work contains, including claims under a right of
                privacy, publicity, or personality. Paragraph (d) reaches only a
                claim that the Dedicator holds or controls, or that another person
                holds through the Dedicator.

### §3.1　0011

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L276)　／　行為主体を限定

      3.1  The Dedicator makes no Reservation concerning the Work and covenants
           neither to make nor to direct one identifying it. A Reservation made
           independently by a collective management organisation is not the
           Dedicator's merely because of an earlier assignment or entrustment. No
           signal associated with the Work, whoever placed it, is to be read as a
           Reservation of Covered Rights or Patent Claims. The Dedicator withdraws
           every Reservation concerning the Work that it can withdraw, whenever
           made, and disclaims reliance on all such Reservations.

### §4.1　0003

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L294)　／　解釈を明記

      4.1  This Dedication imposes no condition, obligation or restriction on You
           as a recipient or user of Covered Material. This does not relieve You of
           duties as a Dedicator or of duties to the extent Section 7.2 binds You.
           Section 8 addresses warranties and liability. No permission given here
           terminates or narrows under this Dedication for any reason, including
           litigation by You against anyone.

### §4.3　0004

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L314)　／　明文化

      4.3  You may distribute the Work, modified or unmodified, and derivative or
           collective works based on it, in source or compiled form, on the terms
           of this Dedication or on any other terms You choose, even incompatible
           ones. Your terms govern only what You give. They do not narrow the
           Dedicator's grants. Mere distribution together imposes no terms on
           separate works. This Section does not permit anyone to impose what
           Section 5 forbids that person to impose.

### §5.1　0010

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L327)　／　例外を新設

      5.1  The Dedicator covenants not to impose by collateral means, including
           contracts, policies, access conditions or registration requirements, any
           condition, obligation or restriction beyond this Dedication on the Work,
           anything derived from it or a Result as such. In addition to the
           exceptions in Sections 5.4 and 5.5, this covenant permits a step
           specifically required of the Dedicator by mandatory law for delivery of
           a copy, but only to the extent unavoidable for that delivery. No such
           step conditions any permission under this Dedication.

### §5.2　0022

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L333)　／　受領者に縮小

      5.2  The Dedicator covenants not to assert rights concerning any technological
           measure restricting access to or use of a copy of the Work made
           available, or invoke against You any law concerning circumvention of such
           a measure. The Dedicator authorises the circumvention of any such
           measure, and the removal or alteration of any information that identifies
           the Work, its author, a holder of a right in it, or terms of its use,
           including any number or code representing that information (except an
           alteration making a false representation described in Section 6.3), in
           each case applied or attached at any time by or for the Dedicator to a
           copy made available by the Dedicator or with its authority, for the
           purpose of any use this Dedication permits or purports to permit. The
           Dedicator waives any power under such a law or a law concerning such
           information to forbid either.

### §5.4　0008

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L351)　／　拘束者に拡張

      5.4  Sections 2.5(d) and 5.1 do not reach:

           (a)  a claim for patent infringement outside what Sections 2.3 and 2.5(b)
                reach, or anything done under rights in a trademark or a name used
                as an indication of origin (other than a right of privacy,
                publicity, or personality), other than a claim that rests only on
                retaining a notice that came with the Work, on omitting attribution,
                or on nominative reference that Section 6.2 describes, or an
                obligation not to do any of those things;

           (b)  a claim for a false statement or representation described in Section
                6.3, or an obligation not to make such a false representation;

           (c)  a payment You agreed to make for a copy supplied or a service
                provided by the Dedicator or, within the scope of its obligations
                under Section 7.2, by a person bound under that Section, unless any
                part of the payment is for permission to use the Work; or

           (d)  a term, asked of the person submitting a Contribution, about that
                Contribution, other than one restricting, or imposing an obligation
                in respect of, use of the Work or of any Result.

### §5.5　0009

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L372)　／　双方向の変更

      5.5  Sections 2.5(d), 5.1, and 5.2 do not reach:

           (a)  the Dedicator's rights in material, other than the Work, that the
                Dedicator makes or makes available, including a Result; or

           (b)  terms or measures the Dedicator applies to that material or to a
                service through which the Dedicator runs the Work for others. For a
                copy of the Work the service supplies, this exception covers only
                terms or measures that limit the rate of obtaining it while leaving
                a practical means of obtaining the complete copy, without
                restricting the means of retrieval or any subsequent use.

### §5.6　0007

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L382)　／　受領者に拡張

      5.6  Section 5.5 applies even to Computational Use of that material or
           service. A copy of any part of the Work in that material remains the
           Work, and nothing in Section 5.5 lets the terms or measures it names
           restrict what may be done with that copy. Section 2 grants, surrenders,
           or covenants nothing as to a right in such material except a right in
           the Work, a Covered Right, a Patent Claim, a patent claim to the extent
           covered by Section 2.5(b), or a claim within Section 2.5(d). The
           Dedicator covenants not to assert rights in that material
           against extracting or re-utilising what is the Work. The Dedicator waives
           any power under a law on circumvention to forbid the circumvention of a
           measure it applies to that material, to the extent the circumvention is
           done in order to exercise, as to what is the Work, a permission this
           Dedication gives.

### §6.3　0023

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L410)　／　解釈を明記

      6.3  Sections 2.5(c), 2.5(d) and 2.6 do not cover a false representation of
           the Dedicator's authorship, endorsement, approval, sponsorship or
           association with any work. This exception applies to that representation
           alone. Omitting attribution or retaining a notice received with or in
           the Work is not, by itself, such a representation.

### §7.4　0026

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L458)　／　解釈を明記

      7.4  Anyone receiving Covered Material or obtaining, directly or indirectly,
           anything made by an act described in Section 2.3 may rely on each
           covenant and undertaking here as an intended beneficiary to the fullest
           extent the law permits. These receipt and acquisition tests do not
           qualify the grants in Section 2 or narrow who is protected by Section
           2.5.

### §7.5　0019

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L463)　／　解釈を明記

      7.5  The Dedicator covenants not to transfer, exclusively license or grant a
           security interest in any of the following except subject to this
           Dedication. This applies to each Covered Right and Patent Claim, each
           patent claim or enforcement right within Section 2.5(b), any application
           that may yield such a claim, any right supporting a claim within Section
           2.5(d) at the time of the transaction, and any right in other material
           to the extent Section 5.6 limits it. No transaction is required.

### §7.6　0021

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L472)　／　手続を明記

      7.6  This Dedication does not condition any licence on registration. On
           request and at the requester's expense, the Dedicator covenants to sign
           any document a public register requires to record the requester's
           licence under Section 2.2 or 2.3, unless signing would necessarily make
           public an identity the Dedicator has not made public.

### §8.1　0029

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L480)　／　免責の対象を限定

      8.1  The following disclaimer applies to the Work, including a copy within a
           Result. It does not apply to other material merely because it is a
           Result. TO THE FULLEST EXTENT THE LAW PERMITS, THE WORK IS PROVIDED "AS
           IS", WITHOUT WARRANTY OR CONDITION OF ANY KIND, EXPRESS, IMPLIED, OR
           STATUTORY, INCLUDING ANY WARRANTY OF TITLE, NON-INFRINGEMENT,
           MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE, AND THE DEDICATOR
           DOES NOT WARRANT ANY RIGHT'S EXISTENCE IN THE WORK, THE DEDICATOR'S
           HOLDING OF SUCH A RIGHT, OR ANY SECTION'S EFFECTIVENESS IN ANY
           JURISDICTION. Section 8.1 does not limit Section 5.3 or the reliance that
           Section 7.1 invites, and neither of those Sections warrants that any
           Section is effective. The Dedicator need not maintain, support, defend or
           keep available the Work.

### §8.2　0020

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L491)　／　免責範囲を選択

      8.2  TO THE FULLEST EXTENT THE LAW PERMITS, THE DEDICATOR IS NOT LIABLE, ON
           ANY LEGAL THEORY, FOR ANY LOSS OR DAMAGE ARISING OUT OF THIS DEDICATION
           OR THE USE OF THE WORK OR OF ANY RESULT, EVEN IF ADVISED OF ITS
           POSSIBILITY. Section 8.2 does not limit:

           (a)  liability for death or personal injury resulting from negligence, or
                for fraud, wilful misconduct, or gross negligence;

           (b)  any other liability that the law does not permit to be limited; or

           (c)  liability for asserting a claim or exercising a right, or, other
                than as the law requires, authorising or assisting another person to
                do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a
                breach of a covenant in Section 3.1, 5.1, or 7.5.

           This Section never limits an order to perform a covenant or undertaking.
           Failure to identify material or persons under Section 10.4, to give the
           information in Section 2.5(a) or to sign under Section 7.6 does not by
           itself fall within paragraph (c). Paragraphs (a) and (b) remain
           applicable.

### §9.1　0030

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L511)　／　解釈順を選択

      9.1  Determine what is Covered Material under Section 1 without using Section
           9.1. For that material, among readings the words allow, prefer the one
           giving You the widest permission and least obligation. No rule against
           the drafter or of narrow construction of grants against grantees applies
           to that choice. Section 9.1 does not apply to Section 8 or favour anyone
           acting as a Dedicator or in a capacity in which Section 7.2 binds them.

### §10.1　0012

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L531)　／　説明を限定

      10.1 To apply this Dedication, place with the material a notice that names
           this Dedication by name and version, or that bears the identifier
           "ACD-1.7" or "LicenseRef-ACD-1.7", for example:

               [Name or pseudonym] applies the Autonomous Commons Dedication 1.7
               (ACD-1.7) to [identified material] on [date]. It permits
               modification, redistribution and computational use. Its patent
               licence is limited by Sections 1.7 and 2.3. See Sections 5 to 8 for
               the Dedicator's commitments, limits on rights granted, disclaimers
               and liability. Other persons may hold rights. Material submitted for
               inclusion is dedicated under ACD-1.7, including its patent licence,
               as Sections 1.11 and 10.4 provide. The full text governs.
               Full text: <location of this file>
               SPDX-License-Identifier: LicenseRef-ACD-1.7

### §10.2　0015

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L549)　／　受領者に縮小

      10.2 A person applies this Dedication to material only when that person, or
           another with that person's authority, makes the material available, with
           such a notice, to the public or to someone who receives it neither on
           that person's behalf nor under an obligation of confidence, or when it is
           submitted as a Contribution under Section 10.4. Such a notice, placed by
           a Dedicator, is sufficient notice of this Dedication, whose terms apply
           in full even without an accompanying copy of this text. The Dedicator
           adopts such a notice as the Dedicator's signature, to the fullest extent
           the law permits. Neither passing on or recording another person's notice
           with the material it applies to, nor mentioning this Dedication, applies
           it to anything unless done in a way that a reasonable recipient would
           understand as applying it. Leaving in place a notice that came with
           material received, even where one adds material of one's own beside it,
           is not, by itself, making anything available with such a notice. At the
           time Section 10.2 states, a notice that a Dedicator places applies this
           Dedication to the material it identifies, whether by its words, by its
           place in a comment within a file, by a filename referring to other
           material, or by markers delimiting part of a file, and, if it identifies
           none, to the material it accompanies. A narrower notice from the
           Dedicator excludes the material it identifies if it expressly disapplies
           this Dedication or substitutes other terms. It must be in place by the
           time of application or, for a Contribution, by the time of submission
           determined under Sections 10.2 and 10.4. Subject to Section 10.4, added
           conditions, requests, a Reservation alone or a bare copyright or
           all-rights-reserved statement do not exclude material. A notice placed
           with the Dedicator's authority counts as placed by the Dedicator for
           this Section. Section 10.1 identifiers match regardless of case.

### §10.4　0006 ・ 0031

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L584)　／　時点を選択 ・ 主体を明記

      10.4 Each person authorising submission of a Contribution, including a
           submitter acting on their own behalf, applies this Dedication to it and
           becomes a Dedicator of it. This excludes material that person merely
           forwards with another's notice of this Dedication. A person may opt out
           at actual submission, personally or by an authorised representative, in
           the Contribution or a record published with it. Withholding any part of
           this Dedication opts that person out entirely, without affecting anyone
           else. The submitter adopts the submission and the notice at the place of
           submission as the submitter's
           signature, to the fullest extent the law permits. For a Contribution
           submitted under an obligation of confidence, the time of submission for
           Section 10.2 alone is when anyone first makes the material for which it
           was submitted available as Section 10.2 describes, with the Contribution
           included. Until then no dedication arises by that submission. It then
           also reaches every right the person held at actual submission, and
           Sections 7.2 and 7.5 apply from actual submission. A
           Dedicator who includes with the Work, or causes to be included with it,
           material as to which a person stated otherwise, or that Section 1.11
           excludes, or that was submitted for inclusion but is not a Contribution
           will identify that material and, where it is excluded only as to some
           persons, those persons, and whether any of them is not identified, in a
           form that accompanies the Work, so that a person or an automated system
           can determine what this Dedication does not cover. That undertaking binds
           that Dedicator, does not require the Dedicator to make public an identity
           that those persons have not made public, and imposes nothing upon anyone
           else. The Dedicator may identify those persons by the name, pseudonym, or
           other identifier under which they submitted the material. Section 10.4
           obliges no one to submit or accept anything.

### §10.5　0024

[元の草案](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L614)　／　解釈を明記

      10.5 Anyone may copy and distribute this text verbatim. Anyone may freely
           modify this text. Modified texts may be distributed under any name and
           identifier, but never under a name containing "Autonomous Commons
           Dedication" or an identifier containing "ACD-" followed by a digit, in
           either case regardless of case. Line breaks, indentation and markup are
           not modifications. The following are not modified texts and anyone may
           distribute them:

           (a)  a translation that changes no term beyond what translation
                requires, is identified as a translation and states that the
                English text prevails;

           (b)  a re-encoding identified as such and leaving the words unchanged;
                and

           (c)  a new version that the Steward publishes under a version number and
                identifier that no earlier text published by the Steward or a former
                Steward, other than a draft identified as such, has borne.

## 本文と説明の対応表
ここでの変更はすべて未採用。比較先は提出対象の1.4で、1.4から基準草案への変化と、基準草案から今回の提案への変化を別々に読む。後者だけを前者に上書きしない。

| PR案 | 元の行 | 改訂 | 語数差 | 効果 | 事例 |
| --- | --- | --- | ---: | --- | ---: |
| 0001 | [§2.2 L174–178](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L174-L178) | 上流条件を受領者へ自動で渡さない | +21 | 範囲を選択 | 53 |
| 0002 | [§2.3 L200–205](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L200-L205) | 寄稿先を限定する判定を寄稿ごとに行う | +1 | 範囲を選択 | 150 |
| 0003 | [§4.1 L294–298](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) | 受領者に関する三つの留保を分ける | +9 | 解釈を明記 | 113 |
| 0004 | [§4.3 L314–318](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) | 改変版の同条件配布と独立の同梱物を明記する | +24 | 明文化 | 68 |
| 0005 | [§1.11 L121–128](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L121-L128) | 送信時に誰へ何を示すかを一文ずつに分ける | -10 | 解釈を明記 | 60 |
| 0006 | [§10.4 L595–600](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L595-L600) | 送信日と最初の適格な提供日を別々に名指す | +7 | 時点を選択 | 83 |
| 0007 | [§5.6 L386–388](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L386-L388) | 行使できるだけの特許請求項にも不行使の約束を残す | +8 | 受領者に拡張 | 61 |
| 0008 | [§5.4 L364–366](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L364-L366) | 承継した範囲でコピー代と役務代の例外も移す | +17 | 拘束者に拡張 | 96 |
| 0009 | [§5.5 L377–380](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L377-L380) | 取得速度の限定を実質拒否や自動取得禁止から分ける | +20 | 双方向の変更 | 52 |
| 0010 | [§5.1 L327–331](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L327-L331) | 法令により不可避な引渡し手続だけを切り出す | +30 | 例外を新設 | 56 |
| 0011 | [§3.1 L276–283](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L276-L283) | 団体自身の留保と献呈者の指示を区別する | +1 | 行為主体を限定 | 38 |
| 0012 | [§10.1 L535–547](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L535-L547) | 適用通知の例から特許の無条件な断言を外す | -36 | 説明を限定 | 横断 |
| 0013 | [§2.2 L168–173](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L168-L173) | 派生物の作成から配布までを同じ目的語でつなぐ | +15 | 明文化 | 横断 |
| 0014 | [§2.4 L212–214](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L212-L214) | 後から取得した権利と直接許諾の開始日をそろえる | +11 | 開始時を選択 | 116 |
| 0015 | [§10.2 L567–578](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L567-L578) | 狭い通知による明示の除外を認める | -41 | 受領者に縮小 | 63 |
| 0016 | [§2.3 L197–198](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L197-L198) | 評価で選んだ既存機能と学習した機能を区別する | +23 | 因果の明文化 | 64 |
| 0017 | [§2.5 L240–245](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L240-L245) | 適用前の援助契約を取った時点と範囲を固定する | +8 | 例外を限定 | 86 |
| 0018 | [§2.1 L155–158](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L155-L158) | 共有者の範囲を持分の帰属で決める | +14 | 解釈を選択 | 119 |
| 0019 | [§7.5 L463–470](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L463-L470) | 譲渡を義務づけるように見える文頭を改める | -8 | 解釈を明記 | 177 |
| 0020 | [§8.2 L506–507](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L506-L507) | 履行命令と金銭責任の扱いを明確に分ける | +32 | 免責範囲を選択 | 90 |
| 0021 | [§7.6 L472–476](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L472-L476) | 署名の協力と許諾の成立を明確に切り離す | +6 | 手続を明記 | 56 |
| 0022 | [§5.2 L339–343](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L339-L343) | 技術的措置について承認対象の提供者を特定する | -1 | 受領者に縮小 | 77 |
| 0023 | [§6.3 L410–414](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L410-L414) | 虚偽の表示と氏名を省いた行為を分ける | +3 | 解釈を明記 | 114 |
| 0024 | [§10.5 L622–623](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L622-L623) | 翻訳と実質改稿の境目を明記する | +10 | 解釈を明記 | 58 |
| 0025 | [§1.6 L84–86](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L84-L86) | 媒体の所有権をCovered Rightsから外す | +4 | 範囲を限定 | 84 |
| 0026 | [§7.4 L458–461](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L458-L461) | 受益者の取得要件を許諾の前提にしない | +19 | 解釈を明記 | 66 |
| 0027 | [§1.7 L90–100](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) | 特許の所有歴と支配の判定時を整理する | -39 | 時間軸を統一 | 横断 |
| 0028 | [§2.5 L234–239](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L234-L239) | 特許の不行使を主語と対象で整理する | -17 | 解釈を明記 | 横断 |
| 0029 | [§8.1 L480–482](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L480-L482) | 別のモデルの保証まで当然に外さない | +26 | 免責の対象を限定 | 横断 |
| 0030 | [§9.1 L511–517](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L511-L517) | 対象範囲を先に決めてから受領者優先を適用する | -6 | 解釈順を選択 | 横断 |
| 0031 | [§10.4 L584–594](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L584-L594) | 送信者の署名と代理された人の適用を分ける | -35 | 主体を明記 | 横断 |
| 0032 | [§1.3 L66–68](https://github.com/yutapr0117-design/portfolio/blob/ee8e9a54d99566ced7a595f60f8f8fa4a98c8367/LICENSES/ACD-1.7-DRAFT.txt#L66-L68) | 後継会社の既存資産を承継分から分ける | +11 | 解釈を明記 | 横断 |
