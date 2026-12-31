---
file: LICENSES/FAQ-2.md
audience: 採用検討者, 法務, ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-30
clause-numbers: ACD-1.4
canonical-ref: LICENSES/FAQ.md (1 冊目・A1〜A21 / B / C と答えの前提) / LICENSES/ACD-1.4.txt (出す版・答えはこの本文に当てる。このリポジトリは 2026-12-25 から ACD-1.6 を適用し、2026-12-04 からその日までは ACD-1.5、2026-11-23〜12-04 は 1.4 を適用した) / LICENSES/ADOPTING.md (採用の手順) / LICENSES/ACD-1.0.jurisdictions.md (法域別の問い)
---

# ACD — 実務 FAQ（2 冊目・A22〜A35・ACD-1.4 に当てて）

> **この冊について（2026-12-01）**: 1 冊目の [`FAQ.md`](FAQ.md) が行数の予算（advisory 900）を越えたので、**A22〜A35 をここへ移した。番号・文言は無改変**で、分けたのは問いの番号の範囲であって状態ではない（errata・against の「続きは 2 冊目へ」と同じ形）。答えの前提（非規範・齟齬があれば本文が勝つ・法的助言ではない・当てる版は ACD-1.4 で条番号は特に断らない限り 1.4）、A1〜A21、B（プロセス）、C（逆引き）は 1 冊目にある。問いの番号は 1 冊目から続く。

---

## A. 使う側の疑問（続き・A22〜A35）

### A22. コード以外（画像・音声・埋め込みメタデータ）も対象か。第三者の資産はどうなるか

**媒体だけで ACD-1.4 の対象外になるわけではない。** §1.3 の "Work" は
source / object / documentation に加えて **data / metadata / audiovisual** を明示的に含む。
ただし、対象は適用通知が指す素材で、許諾が届くのは Dedicator が持つ権利までである（§2.7）。
次の画像・音声は root の `LICENSE` が対象に含める。**この表は第三者の資料を含む全ファイルの権利確認ではない。**

| 資産 | 扱い |
|---|---|
| `yuta-yokoi-ai-pm-orchestration-system.webp` | 対象。**XMP に埋め込まれた AIO メタデータも Work の一部**（§1.3 が metadata を含む） |
| `yuta-yokoi-sakura-swing-ai-generated-portfolio-bgm.mp3` | 対象。ID3 の埋め込みフィールドも同様 |
| `icon.svg` | 対象 |
| `e2e/.../homepage-baseline-chromium-linux.png` | 対象（テストの基準画像） |

**自分の声や演奏を録音したものに適用するとき**（このリポジトリの BGM は AI が生成したもので、人の実演は入っていない）: 1.4 の §1.2 は Moral Rights を著作者の権利として定義する。財産的な実演家の権利は §1.5 の Covered Rights（*"rights in performances"*）に入るが、実演家の人格権（WPPT 5 条、日本の著作権法 90 条の 2・90 条の 3 など）が、Covered Rights として手放されるのか、§12 で放棄されるのか、§1.5 が除く *"personality"* の権利としてどちらにも触れられないのかを、本文が決めていない（errata E92）。確定した ACD-1.5 は Moral Rights に実演家の権利を含めた（1.5 の 1.5・CHANGES の 2）。

**先に著作権の管理団体（GEMA・JASRAC など）へ預けた作品に適用したとき**（2026-12-30 追加・issue 22292）。英語で答える。

> **English (ACD-1.4): the author belongs to a collecting society. Can the society still charge You, or object to training?**
>
> **For rights the author had already handed over, yes. ACD-1.4 cannot give what the author no longer holds, and it does not tell
> You so (errata E107).** This matters for music, recordings, pictures and prose inside a Work. For program code we expect it to
> be rare.
>
> | When the author joined the society | What ACD-1.4 gives You |
> |---|---|
> | Before applying ACD-1.4, and the mandate is exclusive and still runs | Nothing for the rights in the mandate. Section 2.7 reaches *"only rights the Dedicator holds, now or in future"* |
> | Before, but the rights come back later | The rights that came back: Section 1.5 covers every right the Dedicator *"holds or may come to hold"* |
> | After applying ACD-1.4 | Everything Sections 3 and 4 gave. Section 2.8 binds a person to whom a Covered Right *"is transferred"*, to the fullest extent the law permits; 1.4 does not name an exclusive licensee, and a society's mandate is often one (errata E103), so whether the society is bound is not settled by the words |
> | Before, but the mandate leaves some uses to the member | Those uses only. In the EU a member may keep [*"the right to grant licences for non-commercial uses"*](rounds/2026-12-05-de-urhg-31-vgg-11-crm-directive-5-exclusive-and-cmo-snapshot.txt#L34-L34); a use for profit stays with the society |
> | Never, but a law puts a levy on devices or media | You pay the levy when You buy the device, whatever the licence says. Section 3.2 gives up the Dedicator's own claims, not the levy |
>
> Section 3.2 does say that the surrender includes *"any right to compensation, remuneration, levy, or royalty arising from any use of the
> Work"*. That sentence is about rights the Dedicator holds. It does not stop a society that holds them.
>
> **Training is the live case.** GEMA's model contract gives it the power to
> [declare a text-and-data-mining reservation](rounds/2026-12-27-de-gema-tdm-reservation-7-2-snapshot.txt#L15-L15) for its members' works, and GEMA says it
> [has done so publicly](rounds/2026-12-27-de-gema-tdm-reservation-7-2-snapshot.txt#L19-L19). Sections 6.2 and 6.3 do not remove it: a Reservation that another rightsholder made
> *"in exercise of rights of their own"* is one the Dedicator *"has no power to withdraw"*. On 11 November 2025 a Munich court of first
> instance ruled for GEMA against OpenAI over song lyrics held in a model (42 O 14139/24;
> [report by the European Audiovisual Observatory](https://merlin.obs.coe.int/article/10428), which called the judgment not yet final). We cite it
> only to show that a society does bring such claims; nothing we read says how the court would treat a work under an open licence.
>
> **Does the author break a promise by staying a member?** ACD-1.4 does not say. In Section 5.1 the Dedicator promises not to *"authorise or
> assist"* anyone to assert a Covered Right, and one can ask whether paying members do that. ACD-1.6 answers it: a mandate that
> stays on its old terms is allowed, and the Dedicator promises to name the society, the material and the rights (its Section 2.5(a)).
>
> **Is this special to ACD?** No. A song entrusted to a society and then released under MIT has the same problem. None of the 56 approved
> texts we compared mentions collecting societies ([note](rounds/2026-12-09-cc-by-4-0-s2b3-collecting-society-cc0-contrast-spdx-snapshot.txt#L15-L15)). CC BY 4.0, which OSI has not reviewed, does: it waives royalties
> [*"whether directly or through a collecting society"*](rounds/2026-12-09-cc-by-4-0-s2b3-collecting-society-cc0-contrast-spdx-snapshot.txt#L20-L20), to the extent possible.
>
> **Criterion 1 of the Open Source Definition** says that the *license* shall not require a royalty. ACD-1.4 requires none. The society's
> claim comes from a right that the person applying the licence did not have.
>
> **What people can do.** An author should leave entrusted works out, or mark them with a notice that names their own terms
> (Section 16.2; [`ADOPTING.md`](ADOPTING.md)). A user of music should look the title and the author up in the society's public catalogue, where there is one. A
> notice of ACD-1.4 alone does not show that nobody else holds the rights (Section 13.2). No lawyer has read this answer.

**なぜ足すか**: 正誤表 E107 と採用の手引きは、採る人に「預けた作品は外せ」と言う。利用者の側から「請求は来るのか」と問う審査者に、答える所が無かった。**逆側**: (1) 出す版に在る欠陥を、索引から 1 つ多く見せる。1.4 は、どの素材が預けられているかを知らせる約束も持たない。(2) ミュンヘンの判決は、今日 2026-12-30 に欧州視聴覚観測所の要約の頁で読んだだけで、判決の原文も、控訴の帰結も確かめていない。(3) JASRAC の約款は読んでいない。題に名を挙げたのは、日本の読者が最初に思い浮かべる団体だからである。(4) 後から会員になった場合に団体が服するかは、§2.8 の *"to the fullest extent the law permits"* が各国の法に預けている。米国では、署名の無い非独占の許諾が後の譲受人に勝つかが開いている（正誤表 E79）。

**埋め込みメタデータを「別扱い」にしない**のは意図的である。AIO 層は「同じ主張がどの面でも
一致していること」で成立しており、本文だけ自由でメタデータだけ許諾が違う、という状態は
その主張自体を壊す。剥がす・書き換える・別の作品へ移すことも自由で、条件は課さない
（§10 / §11 が「条件ではない」と繰り返すとおり）。ただし、Dedicator が書いた・推奨したと偽る表示は §11.3 のとおり献呈の届く外に残る（2026-11-29 に 1.4 の本文に当てて直した）。

**第三者の権利には、同梱されているかどうかにかかわらず及ばない。** このリポジトリには
`LICENSES/rounds/` に他の人の公開メッセージ等の写しがあり、root の `LICENSE` はこれを明示的に除外する。
`REUSE.toml` も同じ範囲を `NOASSERTION` とし、このリポジトリからの許諾を主張していない。
リポジトリを丸ごと複製する場合、この資料も含まれるので、ACD の通知だけで複製や再配布の可否は決まらない。
また、Web フォント（`fonts.googleapis.com` / `fonts.gstatic.com` から実行時に読み込む）は
同梱していない第三者資産であり、その利用は提供元の条件を確認する必要がある。

**確かめ方**: `git ls-files` と `index.html` の外部参照で同梱と参照を区別し、
`LICENSE`・`REUSE.toml` と個々の資料の出典で適用範囲を確認する。ファイルの一覧や媒体の種類だけでは、権利の帰属は確定しない。

**Application (ACD-1.4).** An editor dedicates the index and selection of a catalogue. Does that also dedicate each image supplied by an outside photographer? The compilation and the underlying images are separate objects of rights. Identify the material the notice covers, then identify each right the editor actually holds. A compilation-level notice supplies neither the photographer's ownership nor their consent. [§1.3](ACD-1.4.txt#L79-L82) [§2.7](ACD-1.4.txt#L184-L188)

**適用例（ACD-1.4）**　写真目録の索引と写真の選択に編集者がACDを適用しても、外部の写真家が持つ個々の写真の権利には及ばない。写真について判断するには、まず通知がどの素材を指すか（§1.3）、次にその素材について編集者が実際に持つ権利はどれか（§2.7）を確認する。目録に付けた通知は、写真家の権利の帰属も写真家の同意も与えない。

### A23. 派生物に別のライセンスを付けてよいか。逆に、他人の貢献はどう扱われるか

**受領者として、別の条件で配ってよい。** §4.5 は、Work とそれを含む翻案物・集合物を、
ACD と両立しないものを含む任意の条件で頒布することを許す。copyleft のような「同じ条件で配れ」という
要求は存在しない（§10.2）。

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `permissions.relicensingUnderAnyTerms.value` を読むとき、true を根拠に、配布条件で上流からの許諾を消去することはできない。§4.6 により、受領者には適用者がすでに与えた許諾が残る。配布者自身が適用者でもある素材には、§4.5 末文が §5 の制限を明示している。

**あなた自身が、その頒布物のある素材の Dedicator でもある場合は、その立場の約束も読む。** §4.5 の末文は、その素材について §5 が禁じることまで課すことを許さない。§10.1 の「条件を課さない」にも Dedicator としての立場の例外がある。寄与を出す人については、§1.9 の Contribution に当たり §2.6 の既定が働くかを確認する（後段）。商標・名や、写しの提供の代金、または使用の許しでないサービスの代金として合意した支払い、および自己の Work 以外の素材等に関する §5.2 の例外は A30 を参照。

ただし正確に言うと、**あなたが付けた条件は、あなたが与えるものを規律するが、Work について Dedicator が既に与えたものは狭めない**（§4.6・あなたが与えるものに ACD の部分の写しも入る、と我々は読む）。
あなたから受け取った人も、許しを行使すれば自分の権利で You になる —— あなたが派生物に条件を付けても、
**ACD の部分について Dedicator から受ける自由は減らない**（§4.6）。これは ACD に限らず、
留保しない型の instrument に共通する帰結である。

**逆方向（他人がこのリポジトリへ貢献する場合）。** CLA も DCO も要求していない。**ただし
「何も定まっていない」わけではない** —— §2.6 は、Contribution は**この Dedication の下で提出
されたものとし、提出者はその Contribution について Dedicator になる。ただし提出時に別段の
表示をした場合を除く**、と定める（*"unless they state otherwise at the time of submission"*）。つまり**既定は献呈で、外れたい人は提出時にそう言う**。
別途の証書や合意は要らない。CLA を求めるかはプロジェクトの統治の問題である（A13）。**Contribution に当たらないもの**も §1.9 が決める: 議論のためだけに送ったもの、人が Contribution でないと印したものは外れ、Contribution は、Dedicator またはリポジトリ・forum への提出で、どちらもこの Dedication の通知とともに Work を公衆または寄与を招かれた人に提供している場合に限る。

*前の版*: 受入の条件として別文書を要求してはならなかったのは 1.0 と 1.1 だけで、1.2 からはその句が無い。§1.9 の「提出先（Dedicator を含む）が通知とともに Work を提供している」という限定は 1.4 から（印による除外は 1.0 から在る）。

この既定の限界も書いておく。**ライセンスが自分の文言で第三者の行為の法的効果を決めることは
できない** —— 貢献者が拘束されるかは、その人が知らされていたか・提出をどう評価するかに
かかり、§2.6 がそう書いているからではない。しかも「黙っていたら献呈」という opt-out 構造は、
§6.2 が Dedicator の Covered Rights と特許請求項については信号を留保と読まないと述べ、§2.2 が Dedicator の沈黙は与えたものを何も留保しないと述べているのと**向きが逆**である（この緊張は
`ACD-1.0.against.md` #15 に不利な事実として記録した）。実務上は「プロジェクトが貢献者に
周知すべき既定」であって、自動的に成立する権利移転ではない。

そして
**ACD が届くのは適用者が持つ権利だけ**なので、第三者の寄与を取り込んだ場合、
その部分についてまで「権利を留保しない」と宣言できるわけではない（§2.7 が他の権利者の
権利に触れず、§6.2 が他の権利者の留保を覆さないと述べるとおり）。

**このリポジトリでも、実装コードと資料アーカイブは分けて考える。** 実装コードは
**すべて AI が生成し、人間はコードを 1 行も書いていない**（C5）。しかし、AI による実装という
制作過程は、リポジトリ内に第三者の著作物が無いことの証明ではない。
`LICENSES/rounds/` には第三者の言葉を保存しており、その権利を ACD で許諾していない（A22）。
引用・記録のための収録と、§1.9 の Contribution として献呈された素材の受入れを混同しない。

**Application (ACD-1.4).** A project invites three contributors to a private repository that offers the Work with an ACD notice. Is a patch excluded just because the public cannot see the repository? The definition includes a recipient that offers the Work to those invited to contribute. A patch sent for inclusion can qualify there. A private note offered solely for discussion is expressly excluded even if sent to the same repository. [§1.9](ACD-1.4.txt#L121-L128)

**適用例（ACD-1.4）**　提出先（Dedicator またはリポジトリ）が招待した開発者に ACD の通知付きで作品を提供している場合、その開発者が取り込みを意図して送ったパッチは、リポジトリが非公開でも §1.9 の Contribution に該当しうる。同じ場所に送った資料でも、議論だけを目的とするものや、寄与ではないと印したものは定義から除かれる。

### A24. 「無保証・免責」は、消費者保護法のある国でも本当に効くのか

**全部そのまま効くとは限らない。そう書いてある。** §14.1 は故意・重過失・死亡・人身傷害の責任を、適用法が排除を認めない場合に限って先に除き、残りを "TO THE FULLEST EXTENT PERMITTED BY APPLICABLE LAW" と条件を付けて免責する。§14.2 は「適用法が排除を認めない責任は、その法が認める最大限まで制限され、§14 の残りは効き続ける」と述べ、さらに、§2.5・§5・§8.6・§12.2 の約束に反して請求を主張し、または権利を行使した Dedicator の責任を限らない（§13.1 の無保証はこの句をどの版でも持たない —— 2026-11-24 に本文に当てて訂正。旧文は §13.1 も持つと書いていた）。
**効かない可能性を否認していない**のがこの条項群の設計である。

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `liability.accepted` を読むとき、false だけで個別の損害請求を排除できるとは判断できない。参照先の §14.1 と続く §14.2 を併読し、適用法上排除できない責任と、列挙された約束に違反して請求を主張し、または権利を行使した場合を確認する。

具体的に何が制限されうるか。

| 法域 | 制限されうる部分 |
|---|---|
| 日本 | 消費者契約法 8 条は、事業者の債務不履行・不法行為による損害賠償責任を**全部免除する**条項を無効とする（一部免除は故意・重過失で無効。3 項は、軽過失にだけ当たると明らかにしていない一部免除も無効とする —— 下の「Dedicator にとっての帰結」）。**ただし前提として「消費者契約」＝事業者と消費者の契約である必要がある** |
| EU | 不公正条項指令（93/13/EEC）が消費者契約の不当条項を拘束力なしとする。人身損害の責任排除は多くの国で無効 |
| EU（製造物責任・2026-12-09 から市場に出る製品） | 指令 (EU) 2024/2853 の第 15 条は、被害者に対する責任を契約で制限も排除もさせない。商業活動の外で出したオープンソースのソフトウェアは指令の対象外（第 2 条 2 項）だが、**事業として出せば無償でも対象に入りうる**（第 4 条 (7)）。組み込んで売る側は、部品の欠陥の責任を負いうる（前文 15）。小さな会社の求償の扱いを含む答えは [`ACD-1.0.review-responses-clauses-2.md`](ACD-1.0.review-responses-clauses-2.md) の「EU の製造物責任」の問い |
| ドイツ | BGB §309（`rounds/2026-11-16-bgb-276-307-309-521-524-gesetze-im-internet-snapshot.txt`） が約款による責任排除を強く制限し、故意・重過失は免責できない |
| 米国 | UCC は州ごとに制定され、"AS IS" の語があっても黙示保証自体を排除できない取引がある。例えば [Maine の制定法 11 M.R.S. §2-316(5)](https://legislature.maine.gov/statutes/11/title11sec2-316.html) は、消費者向け物品・サービスの売買について、商品性・特定目的適合性の黙示保証とその救済の排除・変更を認めない。州差は consequential damages の制限だけではない |

Maine の例は、主に個人・家族・家庭用に使用・購入される物品・サービスの売買についてのもの（自動車について同項の特則あり）である。ACD による無償の公の付与が、その売買に当たると結論したものではない。適用州法と取引の性質を確かめてから保証排除を評価する。

**消費者契約に当たるかは、ACD の呼び名や無償であることだけでは決まらない。** §2.3 は受け入れの行為を許しの条件にせず、§10.1 は Work について受領者に（Dedicator としての立場を除き）条件も義務も課さない。しかし、これは適用法上の契約の成立や、別に結んだ提供・サービスの契約の分類まで決める文ではない。日本では、消費者契約法 2 条 3 項の定義は消費者と事業者との間で締結される契約である（[消費者庁の第 2 条解説](https://www.caa.go.jp/policies/policy/consumer_system/consumer_contract_act/annotations/assets/consumer_system_cms203_230915_04.pdf)）。当事者の立場、提供の経緯、契約の有無を適用法に当てる必要があり、「当たらないことが多い」とする実証はない。

**同じ理由が、逆の向きにも働く（2026-11-12 に足した）。** 献呈が契約でないことは、消費者保護法が当たらない理由になりうる一方で、免責そのものが受領者を縛らない理由にもなりうる。受け入れの行為を求めない形（§2.3・1.0 から同じ）について、当時 OSI で承認の窓口だった Russell Nelson 氏は 2002 年に *"From what various legal scholars tell me, a non-contractual license (such as the GPL) cannot cause you to give up your warranty rights. Only a contract can do that."* と書き、同じ年に Rod Dixon 氏（署名に J.D., LL.M.）は同意の表示が無いことを理由に条項を争いやすいと述べ、2015 年に Lawrence Rosen 氏は *"Indeed, some courts will NOT enforce a license that has NOT been seen and approved by the licensee."* と書いた（`review-readings.md` §1.180・§1.190、`against.md` #321）。**免責は受け入れを要らない形で書かれていて、効き方は法域による** —— これがこの問いへの正確な答えである。**逆側**: GPL をはじめ同意を求めない承認済みライセンスも保証を否認しており、ACD だけの問題ではない。**2026-11-30 訂正**: [OSD 10](https://opensource.org/osd) が禁じるのは、特定の技術やインターフェースの様式に依存する条項である。[注釈](https://opensource.org/definition-annotated)は、クリック操作を扱えない非 Web の配布経路や非 GUI の実行環境も許容するよう説明するが、同意を得る手順一般の禁止ではない。承認済みの [OSL-3.0](https://opensource.org/license/OSL-3.0) と [AFL-3.0](https://opensource.org/license/AFL-3.0) の §9 は、写しの配布・伝達時に受領者の明示的同意を得る合理的努力を状況に応じて求める。ACD の §2.3 が受諾そのものを不要とするのは ACD 自身の設計であり、OSD 10 から免責の効力や新規ライセンスの承認は決まらない。

**利用者にとっては、無保証の表示とその効力を分けて考える。** §13.1 は無保証で提供する
という表示であって、その文を置けば法が認めない保証排除まで有効になるわけではない。
無保証条項や免責が効かない範囲では、適用法が認める保証・責任・救済が残りうる。重要な
用途では自分でも検証することが有用だが、それは残る法的保護を放棄することではない。

**逆に、Dedicator にとっての帰結（2026-12-24 訂正）。** §14.2 と §15.2 は、免責の一部が法に反しても残りが
効き続けるように**書いてある** —— §14.2 は排除できない責任を法の許す限度まで縮め、§15.2 は無効な条項を最小限に
改めるか、その法域でだけ切り離す。**ただし、無効な条項を縮めて残すかどうかを決めるのは法域の法で、本文ではない。
縮めずに条項ごと外す所では、免責が全体として働かないことがありうる。** 旧文は「§14.2 により条項全体が倒れるのではなく、
その責任だけが法の認める範囲に戻る」と言い切り、この場合を落としていた。

- **ドイツ（ACD が約款と読まれた場合）**: BGB 306 条 2 項は、無効な約款の条項の代わりを法律の規定に求める（[写し](rounds/2026-11-18-bgb-306-gesetze-im-internet-snapshot.txt)）。§14 が落ちれば、責任は法律の規定で決まる。贈与と読まれれば、521 条（贈与者は *"nur Vorsatz und grobe Fahrlässigkeit"* だけを負う —— [写し](rounds/2026-11-16-bgb-276-307-309-521-524-gesetze-im-internet-snapshot.txt#L36)・byte の写しではなく、取得の道具がモデルを通して返した字）が故意と重過失に限る余地がある。一方的な公開の許諾が贈与に当たるかは、法律家への問いである（`QUESTIONS-FOR-COUNSEL.md` の問い 9）。
- **日本（事業者が消費者に向けて適用し、消費者契約に当たる場合）**: 消費者契約法 8 条 3 項は、一部免除の条項のうち *「重大な過失を除く過失による行為にのみ適用されることを明らかにしていないもの」* を無効とする（[写し](rounds/2026-11-16-shohisha-keiyaku-ho-2-8-e-gov-api-snapshot.txt)）。§14.1 は故意・重過失を名指して外すが、「適用法が排除を認めない場合に」という条件が付くので、明らかにしていないと読まれる余地が残る。事業の外で適用する個人には、この法律は当たらない（2 条 2 項・3 項）。
- **OSI のリストでの指摘**: Pamela Chestek 氏は 2023-02-18 に、法の許す限度に合わせる型の条項について、自分の理解として *"the clause isn't effective in the same way in some countries and would instead be ignored altogether, leading to liability for everything"* と書いた（[写し](rounds/2023-02-license-discuss-unless-required-chestek-unwaivable-observed.txt#L61-L63)）。

**変わらないもの**: §4・§8 の許しは §14 に依存しないので、免責が落ちても受領者の自由は減らない。負担は Dedicator に寄る。
**小さくしてある分**: 1.4 の §14.1 は故意・重過失・死亡・人身傷害を名指して外すので、裸の「法の許す限り」だけの条項より
耐えると我々は読む（1.0〜1.3 には無い）。1.6 草案の 8.2(a) は、この種の責任を条件なしに外している。
**確立していないこと**: ACD が約款や消費者契約に当たるか、どの法域で §14 のどこまでが残るか。法律家は読んでいない
（[`QUESTIONS-FOR-COUNSEL.md`](QUESTIONS-FOR-COUNSEL.md) の問い 9・[`ACD-1.0.jurisdictions-2.md`](ACD-1.0.jurisdictions-2.md) §3）。事業として適用する人は、ここを自国の法律家に確かめる。

**Application (ACD-1.4).** The Dedicator asserts a covered patent contrary to §8.6 and invokes the general limitation of liability. Does §14 answer every damages question in its favour? Section 14.2 excludes liability for assertion or exercise in breach of specified covenants from the limitation, expressly listing §8.6. The carve-out removes that limitation. It does not determine breach, loss or the remedy available in a jurisdiction. [§14.2](ACD-1.4.txt#L594-L599)

**適用例（ACD-1.4）**　適用者が §8.6 の約束に反して §8.1・§8.4 が届く特許請求項を主張した場合、§14.2 により、その行使に伴う適用者の責任には §14 の責任制限が及ばない。§14.2 は、違反があったか、どんな損害が生じたか、その法域でどの救済が得られるかまでは決めない。

### A25. 研究・教育で使いたい。引用は要るのか、論文やデータセットに含めてよいか

**ACD 自体は帰属表示や学術上の引用を条件にしない。法令上の表示義務と学術の作法は別に確認する。**
次の表は、ACD の許諾が有効に及ぶ範囲で、ACD が要求することを説明している。

| したいこと | ライセンス上 | 補足 |
|---|---|---|
| 論文中で引用・図示する | 追加の許可は不要 | ACD の許諾に基づく利用。法定の引用例外を根拠にする利用は、下のとおり別に確認する |
| 学習用データセットに含める | **明示的に許諾**（§6・Dedicator の権利の範囲で） | TDM の留保をしておらず、機械学習を積極的に許している |
| 授業教材として配る・改変する | 許諾不要 | 教育目的かどうかで扱いが変わることはない（用途制限が無いため） |
| 成果物（モデル・論文・派生コード）に条件が及ぶか | **及ばない**（モデル・出力は §6.4・法の許す限り、派生コードは §4.3・§10.1） | 出力が本作品の許諾に縛られない |
| 出典を書く | **義務ではない**（§10.2） | 歓迎はする。書くなら canonical URL と `SPDX-License-Identifier: LicenseRef-ACD-1.4`（適用された版の番号。SPDX 未収録の間は `LicenseRef-` を付ける・A10） |

**出所の明示は、法令が要求する場合もある。** 例えば日本で、公表された第三者の著作物を
著作権法 32 条の引用として複製する場合、48 条 1 項 1 号は、複製の態様に応じ合理的と認められる
方法・程度で出所を明示することを要求する。48 条 2 項は、出所の明示に伴って著作者名が明らかになる場合や
無名の著作物を除き、表示されている著作者名も示すと定める
（[著作権法 32 条・48 条](https://laws.e-gov.go.jp/law/345AC0000000048)・2026-11-30 に e-Gov 法令 API の全文で照合）。
ACD の有効な許諾に基づく利用と、法定の引用例外に基づく利用を区別する。**A22 の第三者資料のように
ACD が許諾していない素材については、その権利・別の許諾・法定例外を確認する**。§10.2 は、これらの
法的要件を消したり、第三者のライセンスが課す表示条件を免除したりする条ではない。

**学術上の引用・出典表示は、これらに加えて所属機関と学術分野の規範に従う。** 法律や利用する
ライセンスが表示を要求しない場面でも、出典を示さずに他人の成果を自分のものとして提示すれば、
剽窃（plagiarism）になりうる。ACD はこの学術上の判断を変えない。

**逆に、ライセンスが届かないことの一つ**も述べておく。§11.3 は、この献呈の届く外に置くものとして「Dedicator が書いた」「Dedicator が
推奨している」など（承認・後援・関係があるという表示も含む）の**虚偽の表示**を挙げる（禁じる文ではない —— *"is outside what this Dedication reaches"*）。これはライセンスが課した条件ではなく、
虚偽表示がそれ自体として成立するという確認である（§11.3 *"This Dedication does not make a false statement true."*）。ACD が何を許諾しようと独立に成り立つ。

**他人が、この作品を「自分が書いた」と名乗ってもよいのか。（2026-12-29 追加・issue 21899）**

> **English (ACD-1.4, with what later texts change):**
>
> **No version makes the claim true, and no version forbids it as a condition. What differs is whether
> the author keeps a right to object.** The question came up on `license-review` on 2026-12-17, about
> another licence that asks for no attribution: Rob Landley raised plagiarism and wrote that
> ["A license can't make you the original author"](rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L205-L206).
>
> - *Leaving my name out* is allowed in every version (Section 10.2 of ACD-1.4).
> - *Putting your own name on it, in ACD-1.4.* Section 9.4 sends "a false claim of authorship" to
>   Section 11.3, and Section 12.5 keeps the moral-rights waiver, covenant and consent away from what
>   falls there. So where the law gives an author a right to be named, we read ACD-1.4 as leaving it
>   to the Dedicator against such a claim. The other reading is open: the falsehoods that Section 11.3
>   itself lists are all about the Dedicator, and Section 15.1 prefers the reading that gives You more.
> - *Putting your own name on it, from ACD-1.5 on* (including ACD-1.6, which this repository applies,
>   and the fixed ACD-1.7 draft). Section 6.3 keeps back only a false representation that *the
>   Dedicator* authored, endorsed, approved, sponsored or is associated with a work. So the waiver and
>   the consent in Section 2.6, and the covenant in Section 2.5(c), are not limited for a person who
>   claims to have made the Work. The author gives up that objection too, so far as the law lets an
>   author give it up. The list of changes for ACD-1.7 says so (item 1.7-44).
>
> **What such a person does not gain, in any version.** The claim gives them no right in the Work. They
> cannot take the permission away from anybody else, because the Dedicator grants it to everyone
> (Sections 1.6, 4.1 and 4.6 of ACD-1.4; Section 2.4 of ACD-1.6). Rights of other people, and the rules
> of a university, an employer or a journal, are not the Dedicator's to waive. Whether the Dedicator
> could still sue over the claim on a ground other than moral rights is not settled by the words of any
> version: it turns on whether the suit treats the *use* of the Work as wrongful or only the claim, and
> from ACD-1.5 on the exception for false statements covers only those about the Dedicator.
>
> **An approved licence draws the line the other way.** The zlib licence makes it a condition that
> "you must not claim that you wrote the original software" ([OSI's copy](https://opensource.org/license/zlib)).
> ACD imposes no conditions, so it cannot make that one. An author to whom this matters should use zlib,
> or a licence that keeps the copyright notice, such as MIT.
>
> No lawyer has read this. Moral-rights law differs by country, and a broad consent may fail in some.

**なぜこう答えるか**: 版で答えが変わるのに、変わると書いていなかった。**不利な側を先に**: 1.5 からの版は著作者に重い。取り消せない献呈なので、適用した後に気付いても戻せない。**逆側**: 0BSD・MIT-0・Unlicense も、帰属を求めず、この点に触れない（[写し](rounds/2026-12-05-no-condition-licences-disclaimer-0bsd-mit0-unlicense-spdx-snapshot.txt)）。ただし 3 本とも、人格権を放棄すると名指してはいない。zlib の文は、2026-12-28 に OSI の頁を取得の道具で読んだ引用で、byte の写しではない。

**再現性のために**: この作品を研究対象にするなら、参照すべきは特定のコミットである。
リポジトリは全履歴が公開されており、`LICENSES/FROZEN.md` の存在と Check 453 が
**`FREEZE-DATA` に列挙された凍結ファイルすべての sha256 を pin している**ので、「いつ時点のテキストを見たか」は
機械的に確定できる。主張を信じる必要がなく、確かめられる形にしてあるのは他の面と同じ。

**Application (ACD-1.4).** A publisher knows who directed generation but omits a credit line. Is the historical fact erased, or does §9.4 require publication of the person's name? The direction remains a fact. Section 9.4 sends the separate questions about a duty to say so and a false claim of authorship to §§10 and 11.3 respectively. An omission and an invented authorship statement call for different answers. [§9.4](ACD-1.4.txt#L463-L466)

**適用例（ACD-1.4）**　生成を指揮した人の名前が書籍に載っていなくても、その人が指揮したという事実は変わらない。§9.4 は、利用者に表示義務があるかを §10 に、著作者について虚偽の主張をした場合の扱いを §11.3 に委ねている。

### A26. 権利者が複数いる作品（共同著作物・多数の貢献者）に適用できるか

**適用できるが、届くのは適用した人が持つ権利までである。** §2.7 が明示している ——
「この Dedication は Dedicator が現在または将来保有する権利にのみ及ぶ。作品が他人の権利のある素材を
取り込んでいる場合、この Dedication はその権利に影響せず、影響させようともせず、その素材が
負担を負っていないという表明でもない」。§13.2 が対応する無保証を述べる。

**適用する側の実務。** §1.4 の Dedicator は「この Dedication を適用する各人または各主体」（その者が権利を持ち、または持ちうる限りで）
なので、**複数人がそれぞれ適用できる**。§1.4 は、Dedicator が複数いるとき各人について別々に働き、1 人の適用が効かなくても他の人の適用に影響しないと述べる。
ただし、**共有の持分と、その共有者が法により行使できる許諾の権限は別である**。全体を自由にしたいなら、
各権利者の適用、必要な合意、代表者の権限が、対象素材と権利を覆うことを確認する。
一部の共有者だけが適用したことから「その人の持分については自由」とも「残る全員の個別の適用が必須」とも
一律には言えない。§3 の放棄・持分の処分と §4 の非独占許諾を分け、法域と共有者間の合意に当てる（下の段）。

**受け取る側が確かめること。** リポジトリが「全貢献者が適用している」と述べているか、
述べていないなら誰が適用したのかを見る。ACD はそれを保証しない —— **保証しないことを
§2.7 と §13.2 で正面から書いている**のであって、書き忘れているのではない。

**法域による差がある（結論は書かない）。** 日本の[著作権法 65 条](https://laws.e-gov.go.jp/law/345AC0000000048) 2 項は、
共有著作権の行使に共有者全員の合意を求める。他方、4 項が準用する 64 条 3 項は代表して行使する者を
定めることを認める。全員の合意と、全員が各自の通知で適用することは同じ要件ではない
（64 条 3 項と 65 条 4 項の準用は、別の AI（PR 5124 の作者）が 2026-11-30 に e-Gov 法令 API の 64・65 条全文で照合したと書くもの。我々の写し `rounds/2026-11-29-jp-chosakukenho-65-e-gov-snapshot.txt` は 65 条だけで 64 条を含まず、64 条は我々は未照合）。
ドイツのように共同著作の持分処分に制約を置く法域もある。
米国著作権局の [PRO Licensing of Jointly Owned Works](https://www.copyright.gov/policy/pro-licensing.pdf) pp. 6–7 は
（別の AI（PR 5124 の作者）が読んだと書くもので、rounds/ に写しは無く我々は未照合）、
共有者間の別段の合意が無い場合、共同所有者が他の共同所有者への利益の精算義務を負いつつ、作品全体の
非独占許諾を行える原則を説明する。これは共有者全員の権利の放棄や、作品全体の独占許諾と同じではない。
ACD の各行為が具体的な共有関係でどこまで効くかは、これらの原則だけでは確定しない。
つまり「1 人が単独で全体を献呈できるか」は法域ごとの問いで、ここでは答えない
（`ACD-1.0.jurisdictions.md` が結論ではなく問いを置いているのと同じ姿勢）。

**人格権には別の規則がある。** 米国では、法律上の *work of visual art* に該当する共同作品につき、共同著作者の一人が作品と対象用途を特定した書面に署名して明示的に放棄すると、その用途について全員の §106A(a) の権利に効く。ただし人格権（§106A）の話で、共同著作者全員の著作財産権を献呈する効果は伴わない（[17 U.S.C. §§101, 106A(e)(1)–(2)](https://www.copyright.gov/title17/92chap1.html#106a)・§106A(e)(1) の冒頭の文は `rounds/2026-11-16-us-ucc-vara-and-eu-trademark-snapshot.txt`）。

**このリポジトリの C5 から、権利者が 1 人だとは結論しない。** AI による実装という
制作過程と、どの権利が存在して誰に帰属するかは別の問いである（§9・§13.2）。
`LICENSES/rounds/` に保存した第三者の言葉は、このリポジトリの献呈から除外している（A22・A23）。
採用者は、実装者の人数や生成方法から推測せず、対象素材ごとの権利と適用通知を確認する。

**Source boundary for the spouse question (2026-12-30; follow-up to #22315).** The primary-law rules below show why the question is real; they do not decide whether an ACD-1.4 dedication is void, voidable, or fully effective. A legal rule about community-property management, joint copyright, or the author's personal rights must be kept separate from the effect of ACD-1.4. Sections 2.7 and 13.2 do not turn a notice into proof that every right-holder consented.

> **English.** A normal case is a written consent or a separate application by every person who holds the relevant rights; the notice then covers each person's own rights, subject to applicable law. The counterexample is a single notice applied to marital or jointly owned material without the other holder's consent. The notice cannot enlarge the applying person's authority. It also does not, by itself, establish that every permission already granted by an authorized holder is automatically cancelled. Ownership, authority, recipient knowledge or reliance, and the available remedy remain jurisdiction-specific questions.

**Primary-source map.** California Family Code §1100(b) and *In re Marriage of Worth* (195 Cal.App.3d 768) are recorded with the California source; Japan Copyright Act arts. 64–65, France Intellectual Property Code art. L121-9 and Civil Code art. 1422, and Texas Family Code sections 3.102 to 3.104 are recorded in [`ACD-1.0.jurisdictions-spouse-sources.md`](ACD-1.0.jurisdictions-spouse-sources.md). The register distinguishes what each source says from what cannot be inferred about ACD. No legal opinion or OSI determination is implied.

**作者が結婚していて、配偶者は同意していないとき**（2026-12-30 追加）。夫婦の財産を共有とする法が在る所で、無償の献呈は「贈与」として取り消されうるのか。英語で答える。

> **English (ACD-1.4): the author is married, and the spouse never agreed. Can the spouse undo the Dedication?**
>
> **We found no court that has decided this for any free licence. In France the law favours You, as we read Article L121-9. In California the question is open,
> and ACD-1.4 cannot close it. A work applied by the company that owns the rights does not raise it.**
>
> Some laws treat what a couple earns during the marriage as belonging to both, and do not let one of them give it away alone. ACD-1.4 is
> given for nothing, so one can ask whether it is a gift of that kind.
>
> | Where | Who controls the copyright | Can one spouse give it away? |
> |---|---|---|
> | France | The author alone. Article L121-9 of the Intellectual Property Code keeps with the author, whatever the marriage contract says, the right to disclose the work and *"to fix the conditions of its exploitation"*; only the money earned follows the couple's property rules ([translation](https://french-business-law.com/french-legislation-art/article-l121-9-of-the-french-intellectual-property-code)) | A spouse cannot give away common property alone (Civil Code, Article 1422) (summary; no copy in rounds/), but Article L121-9 takes the decision to license out of that rule, as we read it |
> | Louisiana | The author alone. *Rodrigue v. Rodrigue*, 218 F.3d 432 (5th Cir. 2000): only the author-spouse may [*"transfer, alienate, and encumber the copyright"*](https://www.ca5.uscourts.gov/Opinions/pub/99/99-30334.cv0.wpd.pdf); the other spouse shares in the money | The case is not about gifts, and it left open what duty of care the author owes the other spouse |
> | California | A copyright on a work written during the marriage is community property (*[In re Marriage of Worth](https://law.justia.com/cases/california/court-of-appeal/3d/195/768.html)*, 1987). The court did not discuss control | **Open.** [Family Code 1100(b)](https://california.public.law/codes/ca_fam_code_section_1100) forbids a gift of community personal property *"without the written consent of the other spouse"*. Under an earlier version of the rule, such a gift was valid until the spouse acted, and could then be undone: all of it during the marriage, half of it afterwards (*[Harris v. Harris](https://scocal.stanford.edu/opinion/harris-v-harris-29854)*, 57 Cal.2d 367 (1962)) |
> | Japan | What a spouse acquires in their own name during the marriage is that spouse's own property (Civil Code, Article 762(1)) (summary; no copy in rounds/) | Yes, as we read it |
>
> **Two reasons why You may keep the licence even in California.** Neither has been tested on a free licence.
>
> 1. *Rodrigue* reasons from the federal Copyright Act, and a California court could follow it.
> 2. Even if the spouse is a co-owner, the US Copyright Office describes the general rule as follows: one co-owner may [*"grant a nonexclusive license to
>    use the entire work without the consent of other co-owners"*](https://www.copyright.gov/policy/pro-licensing.pdf), and owes them a share of what was paid.
>    Section 4 is a non-exclusive licence. The surrender in Section 3 gets no help from this rule, and does not carry Section 4 with it (Section 4.4).
>
> The author has also promised not to *"authorise or assist any other person to assert"* a Covered Right against You (Section 5.1). That
> promise binds the author, not the spouse.
>
> **What the text says about the spouse.** Nothing by name. Section 2.7 reaches *"only rights the Dedicator holds"*, so a share that belongs to
> the spouse is not given by the author's notice, and Section 13.2 does not promise that there is no such share. A spouse who receives the
> copyright later, for example in a divorce, takes it subject to the Dedication, *"to the fullest extent the law permits"* (Section 2.8). A share the spouse already held as community property was never the Dedicator's to give (Section 2.7), and Section 2.8 does not reach it.
>
> **Is this special to ACD?** No. MIT, Apache-2.0 and every other licence given for nothing by a married author meets the same rule. One thing is
> harder here: Section 3 gives the right itself away, which looks more like a gift than a licence does.
>
> **What people can do.** The spouse can sign a one-line consent, or apply the same Dedication to whatever share they have (Sections 1.4 and
> 16.3). A user need not ask: ACD-1.4 sets no such condition, and we know of no project that checks. No lawyer has read this answer.

**なぜ足すか**: 献呈は撤回できないと 8 か所で言い、贈与として読まれる場合の取り消し（忘恩・方式・債権者）には答えが在るのに、**作者の配偶者**はどの冊にも出てこなかった。**逆側**: (1) どのライセンスにも在る穴を、ACD の頁で先に見せる。(2) 判決と条文は、2026-12-30 に道具がモデルを通して返した字か要約で読んだ。写しは `rounds/` に無い。フランスの 1422 条は[解説](https://www.actu-juridique.fr/civil/nullite-dune-donation-de-bien-commun-par-un-seul-des-epoux-outrepassant-ses-pouvoirs/)が引く字、日本の 762 条 1 項は[弁護士の頁](https://www.mc-law.jp/rikon/27378/)が引く字である。(3) 「判決を見つけていない」は、英語とフランス語で数回引いた範囲のことで、無いことの証明ではない。(4) 特許は扱っていない。カリフォルニアでは特許も夫婦の財産と推定された例が在る（Enovsys v. Nextel・連邦巡回区 2010・[解説](https://ipwatchdog.com/2011/11/07/what-if-the-spouse-of-every-inventor-living-in-a-community-property-state-has-an-undivided-interest-in-an-invention/id=20257/)で読んだ）。(5) テキサス・スペイン・イタリアなど、ほかの共有制の法は当てていない。

### A27. 適用した人が亡くなったら／会社が売却・破産したら、受け取った許諾はどうなるか

**本文は、法が許す最大限まで承継人等を拘束すると書く**（どこまで効くかは法域による・A9）。 §2.8 は *"This Dedication, in respect of the Work, binds"* と、Work について Dedication 全体で **Dedicator の承継人・譲受人・相続人・遺言執行者や遺産管理人（personal representatives）**、および Covered Right や §8 が届く特許請求項の移転先を、法の許す最大限まで拘束すると述べる。移転先は *"takes subject to it to that extent, Section 6 included"* —— 法の許す限り、Reservation（学習の opt-out）を置いて取り戻すこともできない。§15.5 は *"person"* が団体（entity）を含むと定めるので、会社が売却されて権利を受け取る法人も移転先である。

*前の版*: 1.0〜1.3 の §2.8 は拘束する条を §3・§4・§6・§8 と列挙し、§7.2（データベースの抽出の許可）と §2.5（禁反言）を名指していなかった（errata E46・E49）。*person* が法人を含む規定も無かった（errata E58）。1.4 は列挙をやめ、§15.5 に *"person" includes an entity* を足した（§15.5 そのものは 1.2 から）。

**破産・管財人。** §2.9 は、この Dedication のどれも、その条項の上で Dedicator についての倒産手続や管財人の行為を条件にせず、それによって止まりも戻りもしないと述べ、管財人を §2.8 の移転先とする。未履行双務契約に当たるかは法廷地の倒産法が決め、本文は決めない（1.0 の §2.9 は *"fully performed"*・*"and so is not executory"* と分類まで言い切っていたが、欠陥として外した・errata E5・E30）。受領者に（Dedicator としての立場を除き）義務を課さない構造（§10.1）は、管財人が「履行を拒絶してライセンスを終わらせる」筋道に乗りにくくする
ことを狙っている。米国では 2019 年の最高裁判決（*Mission Product Holdings v. Tempnology*）が、倒産での
拒絶は解除ではなく違反として働き、通常の契約違反後にも存続する権利を拒絶そのもので取り消さないと判示したので、その問いは狭まった。
ただし同判決は別の法定要件を持つ否認権を区別しており、米国でどの倒産手続にも耐えるという判断ではない
（`ACD-1.0.jurisdictions.md` §5）。米国での個別の付与への否認の適用を含め、米国の外についても、**それで足りるかは我々には判断できず、法律家の確認は無い**
（`QUESTIONS-FOR-COUNSEL.md` 問 8・米国倒産法 §365(n) の保護が国をまたぐ事件で衡量に
なった *Jaffé v. Samsung* を含む）。

**当てる前から担保に入っていたとき**（2026-12-30 追加）。会社が融資を受け、著作権と特許を担保に入れた後で ACD を当てた。返せなくなって貸し手が権利を売ったら、使う人の許しは残るのか。上の売却と破産は**当てた後**の話で、これは**先に在った**権利の話である。英語で答える。

> **English (ACD-1.4): the company had already pledged the copyright and patents to a lender. If the lender forecloses, do You keep the licence?**
>
> **ACD-1.4 cannot remove a lender's earlier interest, and it does not claim to.** Section 2.7 reaches *"only rights the Dedicator holds"*, and Section 13.2
> does not promise that nobody else has a claim. In the United States a user may still keep the licence by one of the three routes below. We found no
> decision that applies any of them to a licence offered to the public, open source or not.
>
> | Route (United States) | What it needs | Where it may fail for ACD |
> |---|---|---|
> | The lender agreed | A security interest continues after a licence *"unless the secured party authorized the disposition free of the security interest"* ([UCC 9-315(a)(1)](https://www.law.cornell.edu/ucc/9/9-315)) | The loan agreement decides, and a user cannot see it |
> | Ordinary course of business | *"A licensee in ordinary course of business takes its rights under a nonexclusive license free of a security interest"* that the licensor created, *"even if the security interest is perfected and the licensee knows of its existence"* ([UCC 9-321](rounds/2026-12-05-us-ucc-9-321-licensee-ordinary-course-snapshot.txt)) | The licensor must be in the business of licensing that kind of thing, and the licence must fit usual practice. A company that often publishes open source fits better than one that gives away its only product as it fails |
> | Signed writing | For copyright, a non-exclusive licence prevails over a conflicting transfer if a signed writing shows it and it was taken in good faith before the transfer was recorded and without notice of it ([17 U.S.C. 205(e)(2)](rounds/2026-11-30-us-17-usc-205-e-snapshot.txt)). A mortgage of a copyright counts as a transfer ([17 U.S.C. 101](rounds/2026-11-19-us-title-17-35-and-dsm-2-3-7-snapshot.txt#L32)) | An ACD notice need not be signed (Section 16.2), and a lender who recorded first is not displaced |
>
> **Which rules apply depends on registration.** In the Ninth Circuit, an interest in a registered copyright is perfected at the Copyright Office, and one in an
> unregistered copyright under state law ([*World Auxiliary Power*](https://law.justia.com/cases/federal/appellate-courts/F3/303/1120/505704/), 2002). For patents the same court looked to state law
> ([*Cybernetic Services*](https://law.justia.com/cases/federal/appellate-courts/F3/252/1039/500030/), 2001). Whether the ordinary-course rule also protects a licensee of a *registered* copyright is a question we have not found answered.
>
> **What the three footings add.** Little against the lender. The second route speaks of a non-exclusive licence, which is Section 4 (and Section 8 for patents), and not of
> the surrender in Section 3. The promises in Section 5 bind the Dedicator. Section 2.8 binds a person to whom a Covered Right, or a patent claim that Section 8 reaches, is transferred only *"to the fullest
> extent the law permits"*, and a buyer at a foreclosure sale can say that the lender's interest came first.
>
> **Is this special to ACD?** No. MIT, Apache-2.0 and every other licence granted by a borrower meets the same rules, and none of them lifts a lien. One thing may be harder
> here: giving up every right looks less like ordinary licensing than a permissive licence does.
>
> **What people can do.** A borrower should read the loan agreement before applying ACD, and get the lender's written release for the Work. The lender can
> also apply the same Dedication to whatever it holds or may come to hold (Sections 1.4 and 16.3), which answers the question for its own rights. A user
> need not ask: ACD-1.4 sets no such condition (Section 2.3). No lawyer has read this answer.

**なぜ足すか**: 売却・相続・破産・後の独占の被許諾者には答えが在るのに、**ACD より先に在った担保**は、出す版の答えのどこにも無かった。**逆側**: (1) どのライセンスにも在る穴を、ACD の頁で先に見せる。(2) UCC は州ごとに採る模範の法で、字は州で違いうる。§9-315 と 2 つの判決は、2026-12-30 に道具がモデルを通して返した一部の字で読み、写しは `rounds/` に無い。(3) 「判決を見つけていない」は、英語で数回引いた範囲のことで、無いことの証明ではない。(4) 米国だけを扱う。日本（著作権法 63 条の 2 と質権の登録）、英国、ドイツの優先の規則は当てていない。(5) 上の表の「当たりにくい場面」は我々の読みである。

**それでも残る限界を書く。** 人格権（§12）は法域によって**相続され、放棄も譲渡もできない**
とされる。フランスのように人格権が強い法域では、相続人が氏名表示や同一性保持を主張する
可能性そのものは条文で消せない。§12 は放棄可能な法域では放棄し（§12.1）、それとは別に、放棄が効くかに依らずどの法域でも
**本作品に限定した不行使の約束と同意**（§12.2 *"given for every jurisdiction, whether or not Section 12.1 has effect there"*）を並べて置くが、**それが相続人に対してどこまで効くか
は法域ごとの問い**である。ここでは答えない（`ACD-1.0.jurisdictions.md` の姿勢と同じ）。

**米国の州法の例（2026-11-28 追記）**: 連邦の VARA（17 U.S.C. §106A）のほかに、州の人格権法が在る。カリフォルニア州の CAPA（Civil Code §987）の対象は、認められた質の原作の絵画・彫刻・素描・ガラス作品で、購入者の commercial use のため契約で制作された作品は除く（(b)(2)）。ここで commercial use は、広告・雑誌・新聞その他の印刷・電子媒体向けに work-for-hire の取決めで制作された美術作品をいう（(b)(7)）—— 商用利用全般の除外ではない。(c)(1) は自作を所有し、かつ占有する作者を除き、故意の物理的な毀損・切断・改変・破壊とその授権を禁じる。(c)(2) は額装・保存・修復をする者について重過失による同じ物理的行為とその授権も禁じる。氏名表示等の権利は (d)、死後 50 年までの存続は (g)(1) が定める。VARA の権利は著作者の生存期間に限られるので、死後の部分は 17 U.S.C. §301(f)(2)(C)（著作者の生存期間を超えて及ぶ権利は先占されない）により連邦法に先占されずに残る。CAPA の権利は「著作者が署名し、明示的にその旨を定めた書面」によらなければ放棄できない（§987(g)(3)）。§12.1 の包括的・無署名の放棄はこの形式を満たさないが、§12.2 の不行使の約束と同意は §12.1 と独立にどの法域でも与えられている（2026-11-29 に 1.4 の本文に当てて直した）。（CAPA の条の写しは `rounds/2026-11-29-us-ca-civil-code-987-capa-findlaw-snapshot.txt` —— 公式の頁 leginfo.legislature.ca.gov と Justia は 2026-11-29 に取得の経路で 403 で、第三者（FindLaw）の頁から取った逐語の片で、公式の写しではない。(g)(3) の放棄の条は建物に組み込まれた作品の例外（(h)(1)）で始まる。VARA と §301 は `rounds/2026-11-16-us-ucc-vara-and-eu-trademark-snapshot.txt` の範囲。）**射程の限定**: CAPA と VARA の対象は、それぞれの法定の美術作品の範囲に限られる。CAPA の対象性は上の定義で個別に確かめる。「ソフトウェア」「データ」という提供形態だけで、含まれる美術作品が保護対象か、ACD の利用への影響が小さいかは決めない。なお署名のある適用通知が、その旨（CAPA の権利を放棄すること）を明示的に定めていれば、CAPA の形式要件も満たしうる —— ACD の通知の文はそれを定めていない。

**CAPA の対象・行為の照合（2026-12-01・AI（ChatGPT））**: 上の (b)(2)・(b)(7)・(c)(1)・(c)(2) は、Petaluma 市が配布する [State of California の法文 PDF](https://storage.googleapis.com/proudcity/petalumaca/uploads/2019/12/CIV_987.pdf) の 1 頁と照合した（末尾の改正表示は Stats. 1994, Ch. 1010, Sec. 30、1995-01-01 施行）。州の現行統合本文への直接取得は今回も 403 で、この PDF を最新の公式統合版とは扱わない。美術作品というだけで全対象・全改変が同じように保護されるとは読まず、対象・行為・放棄の方式を分ける。個別の作品への適用や ACD の約束の効力を、作者本人や法律家が確認したという記録ではない。

**VARA の権利にも、施行前の著作物への例外がある。**17 U.S.C. §106A(d)(2) は、VARA の施行日（Visual Artists Rights Act of 1990 §610(a) の定める日）より前に作られ、その日までに著作者から所有権が移転されていない視覚芸術の著作物については、VARA の権利は §106 の権利と同範囲で、§106 の権利と同時に消滅するとする。すなわち施行前の著作物では、VARA の権利は著作者の生存期間ではなく §106 の権利の存続期間に連動する。§106A の逐語は https://www.law.cornell.edu/uscode/text/17/106A（別の AI（Muse）が 2026-11-29 に確かめたと書く・rounds/ に写しは無い〔2026-12-19 訂正（ドシエ・機械層の照らし）: 同じ LII の頁の §106A の写しは 2026-11-16 から `rounds/2026-11-16-us-ucc-vara-and-eu-trademark-snapshot.txt` の (2) に在る。ただし持つのは (a) の冒頭（33 行目）と (e)(1)（34 行目）だけで、この段が読む (d)(2) の語は無い〕）。

**受け取る側にとっての実務的な帰結。** 権利者の変更だけを理由に、ACD が新たな受け入れや
許可の取り直しを要求することはない（§2.3・§2.8）。ただし、これは特定の承継人に必ず対抗
できるという意味ではない。「Dedicator がその権利を持っていたか」（§2.7・§13.2）に加え、
承継人への効力・優先関係は適用法による。`ADOPTING.md` の署名・記録・後の譲受人の説明も
参照し、権利関係が争われた場合はその法域で確認する。これらは ACD が加える利用条件ではない。

**Application (ACD-1.4).** A reseller receives a copy through two intermediaries and wants to rely on a covenant. Must it show a direct transfer from the Dedicator? Section 5.3 names direct and indirect recipients and identifies the covenants covered. Reliance as an intended beneficiary depends on the effect local law gives it. Sections 3 and 4 operate in the recipient's favour independently of Section 5.3. [§5.3](ACD-1.4.txt#L324-L329)

**適用例（ACD-1.4）**　二つの仲介業者を経て複製を受け取った販売店も、§5.3 が列挙する約束について、適用法が認める範囲で受益者として援用できる。適用者から直接受け取ったことは条件に含まれない。§3 と §4 は、この受益者としての扱いとは独立して受領者にも効く。

### A28. 個人データを含む作品に適用したい／そういう作品を学習に使いたい。何を確かめればよいか

**ACD の適用だけで、個人データの処理が適法だとは判断できない。** §11.4 は、データ保護法に基づく許可を与えないと明記している。この文は Dedicator 本人のデータにも当たり、その次にある「他人の許諾を Dedicator は与えられない」という文だけに限られない。本人の privacy・publicity・personality の権利についての §5.2(d) は、不行使の約束（§11.3 の虚偽の言明と表示は除く）であり、データ保護法上の同意を与える文ではない。

**同意を撤回できることと、同意が法的根拠になることは両立する。** GDPR では、要件を満たす同意は処理の法的根拠の一つであり、撤回前に GDPR に従って行われた処理の適法性は、撤回だけでは失われない。撤回後は同意だけに依拠していた処理を止める必要がある。他の目的について適法な別の根拠に基づく処理まで、撤回だけで止まるとは限らない。ACD の権利許諾が不可撤回であることから、この同意まで不可撤回にはならない（[EDPB Guidelines 05/2020](https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_202005_consent_en.pdf) ¶¶2–5, 113, 117–118 —— 2026-12-01 に我々が PDF から字を取り出して段落を照らした: `rounds/2026-12-01-eu-edpb-guidelines-05-2020-consent-withdrawal-snapshot.txt`。指針は法そのものではない）。

*前の版*: 1.0 の §11.4 は本人が写っている場合も「与えられない」と言い、言い過ぎだった（errata E43・1.4 で他人に限った）。本人の人格的な権利を主張しない約束（§5.2(d)）は 1.2 から（errata E31）。

**したがって、確かめるべきことは 2 段に分かれる。**

| 段 | 何を確かめるか | どこで答えが出るか |
|---|---|---|
| **1 段目: ACD が与える権利** | Dedicator のどの権利について、どの利用が許されるか | 本文の範囲を確認する（§4.1・§6.1・§6.4、特許は §8.1〜§8.5）。権利保有・法的効力は別途確認が必要で、§13.2 は保証しない |
| **2 段目: ACD が与えない許可・他の法的根拠** | Dedicator 本人を含む個人データ・肖像・音声・実演について、予定する処理に必要な根拠があるか | GDPR や各国法の要件と、当該処理の目的・主体・範囲に即して確認する。別途の有効な同意が根拠になる場合もあるが、ACD の表示だけでは確認できない |

**なぜ ACD の表示だけでは 2 段目が決まらないのか。** データ保護法上の評価は、**誰が、何の目的で、どの処理を行うか**に対応する。GDPR の同意に依拠するなら、管理者は自由意思による、特定され、十分な情報を得た、明確な同意を取得したと示せなければならない。本人が必要な情報を得て別途その処理に同意する道まで否定するものではないが、ACD の著作権等の許諾はその同意を代替しない（同 EDPB 指針 ¶¶8–9, 107, 121–123）。

**適用する側への実務的な帰結。** 個人データを含む作品に ACD を適用するのは自由だが、
**それによって受領者の処理が適法になるわけではない**。適用者にできる有用なことは、
ライセンスの文言を強めることではなく、**素材の性質を記述すること** —— どのような
データが含まれるか、どこから来たか、どのような同意や法的根拠のもとで集めたか。
それは本ライセンスが要求する義務ではない（§10.1 は Work について受領者に（Dedicator としての立場を除き）何も課さない。データの来歴の記述を Dedicator に求める条も無い）が、
**受領者が 2 段目を評価するための材料の一つ**である。受領者自身の処理目的・主体・範囲と、同意等がその処理を覆うかも併せて確認する。

**使う側への実務的な帰結。** 1 段目では本文の範囲と Dedicator の権利を確かめ、2 段目では予定する処理の法的根拠を確認する。§13.2 が「使用が他者の権利を侵害しないことを保証しない」と
明示するのは、この境界を曖昧にしないためである。

**この節が言っていないこと。** 個人データを含む作品を学習に使ってよいかどうか。それは
法域と目的と根拠によって決まり、**ライセンスの読み方では決まらない**。

**Application (ACD-1.4).** A compiler applies ACD-1.4 to a training dataset and says that OSI approval of ACD would also settle who owns the photographs in it and the privacy of the people shown. It would not: approval concerns the licence text, not a particular dataset. §2.7 limits the Dedication to the Dedicator's own rights, and §11.4 leaves privacy and data-protection law outside the grant. For a given use, record the licence version, the compiler's rights, any rights others hold, and any other legal basis the use needs. (A scene from another AI's (ChatGPT's) PR 4895, checked against the 1.4 text on 2026-11-30, agenda 47.)

### A29. 作品に第三者が付けた「学習禁止」シグナルは、このライセンスで無効になるのか

**ならない。§6.3 が「撤回する」と書いているのは、Dedicator が撤回できる Reservation についてだけである。**

[ACD-1.4 の機械可読記述子](ACD-1.4.machine.json)の `reservationsAndLimits.tdmReservation.value` を読むとき、false は適用者自身の立場（§6.2）を示す。他の権利者が自らの権利に基づいて付した留保を無効と判定する値ではない。配信ヘッダーを読む際は、誰の権利を行使した留保なのかを特定する（§6.3）。

条文は 2 つの作用を持ち、**効く範囲が違う。**

| 作用 | 誰の Reservation に効くか |
|---|---|
| **撤回（withdraw）** | **Dedicator が撤回する権限を持つものだけ。** 例: 配布者として自分で付けた metadata、hosting 側の既定 robots directive のうち自分で外せるもの |
| **依拠しない宣言（disclaim reliance）** | **誰が付けたものについても成り立つ。** Dedicator は「その signal を根拠に権利主張しない」と述べているだけで、他人の権利には触れていない |

**したがって、第三者が自分の権利の行使として付けた Reservation に、ACD は触れない**（それが法の上で有効かは、その権利者と法域の法が決める）。
§6.2 の末文が *"does not purport to defeat a Reservation made by another rightsholder"* と述べ、
§2.7 が instrument 全体を「Dedicator が持つ権利」に縛っている。**届かない撤回は、届かない。**

§6.3 自身も、他の権利者が自分の権利の行使として置いた Reservation については *"the Dedicator has no power to withdraw it and Section 6.3 does not purport to give one"* と述べる。

*前の版*: 1.0 ではこの答えが 3 条（§2.7 → §6.2 → §6.3）に分かれ、1 条だけ読んだ人には「他人の signal まで剥がす」と読めた。§6.3 の「撤回する力が無い」の文は 1.1 から（`ACD-1.1-CHANGELIST.md` §1・2026-09-14）。

**利用者にとっての実務的な帰結**: **ACD の作品を学習に使う前に、第三者の Reservation が
付いていないかは自分で確かめる必要がある。** このライセンスはそれを肩代わりしない ——
§13.2（無保証）と §2.7（保有する権利にのみ及ぶ）が、その限界を条文で述べている。

**EU の法定例外と ACD の許諾を分ける**: [Directive (EU) 2019/790 Article 4(1)–(3)](https://eur-lex.europa.eu/eli/dir/2019/790/oj) の TDM 例外は、適法にアクセスできる著作物等についての複製・抽出を対象とし、権利者が適切に留保していないことを条件とする。留保が無いだけでアクセスが適法になるわけではなく、同条の例外だけから生成物の配布まで許されるとも言えない。ACD による権利者自身の明示の許諾は別の根拠であり、第三者の権利・アクセスに関する法的根拠を補うものではない。これは ACD が課す追加条件ではない。

**Application (ACD-1.4).** A hosting provider adds a default no-training header to every response. Does that alone establish a reservation by the Dedicator of the Dedicator's rights? Section 6.2 addresses the signal whoever placed it, so far as the Dedicator's Covered Rights and patent claims are concerned. The provider could separately hold a right of its own. Whether it exercised that right and whether the Dedicator can withdraw anything are separate questions. [§6.2](ACD-1.4.txt#L338-L346) [§6.3](ACD-1.4.txt#L348-L355)

**適用例（ACD-1.4）**　配信事業者が既定で付ける学習拒否ヘッダーは、§6.2 により、適用者の Covered Rights と特許請求項に関する限り、Reservation とは読まない。配信事業者が自ら持つ権利を行使して留保した場合、適用者にはそれを撤回する力が無く、§6.3 もその力を与えようとしない。依拠しない旨の宣言はこの場合も与えられる（§6.3）。

### A30. 適用した本人が、同じ作品を別のライセンス（GPL・商用ライセンス等）でも配ってよいか

**配ってよい。ただし、その別ライセンスは ACD を狭めない。** 本人（Dedicator）も、作品を
受け取って配る側としては「You」に当たり、§4.5 により好きな条件で頒布できる（ただし §4.5 の末文は、Dedicator である素材に §5 が禁じることを課すことまでは許さない）。一方 §2.2 は、
Dedicator が既に公開した写しについて「さらなる条件・制限を課すこと」を、この Dedication の何も許さない
と述べ（*"Nothing in this Dedication permits the Dedicator … to impose any further term, condition, or
restriction"* —— 禁止の文ではなく、許す根拠が無いという文・2026-11-27 に言い換えを本文に寄せた）、
約束として禁じるのは §5.2(b) である —— 契約・利用規約・クリックスルー等の付随手段で、ACD が課さない
義務を Work に課さないと約束する（商標・名と、写しの提供や使用の許しでないサービスの代金として合意した支払いは除く）。§4.5 の末文が、§5 が禁じることを Dedicator である素材に課すことまでは許さないと述べる。

**両者は次のように噛み合う。**

| 配るもの | 本人が付けた別ライセンスの効き方 |
|---|---|
| **ACD を適用した Work そのもの** | **受領者は ACD の下でも使える。** 別ライセンスの条件は、本人の権利によって Work を縛らない —— §2.2 はそれを許す根拠が無いと言い、§5.2(b) は付随の手段で課さないと約束する（商標・名と、写しや使用の許しでないサービスの代金として合意した支払いを除く） |
| **本人が新たに書き足した部分**（ACD を適用していないもの） | **別ライセンスがそのまま効く。** その部分は「Work」ではない（§1.3 は Work を「Dedicator が適用した素材」と定義する） |

**つまり二重頒布（dual distribution）は普通にできるが、商用ライセンスを買わせて ACD 部分の
利用を制限することはできない。** 有償で売れるのは、ACD を適用していない付加部分・保守・
保証・サポートである。§5.1 と §5.2(b) は *"a payment You agreed to make for providing a copy or for a service that is not permission to use the Work"* を除く —— 写しや保守・サポートの代金は取れるが、許しそのものを「サービス」と名づけた代金は取れない。

*前の版*: 1.2 と 1.3 の §5.1 第 2 肢は、この代金の請求まで主張しないと読める語だった。1.4 草案は *"a payment You agreed to make"* を例外に足し、T118 でそれを写しとサービスの代金に限って §5.2(b) にも置いた。

**⚠ この答えの大半は §4.5 の中には書かれていない**（§4.5 の末文が §5 が禁じることを Dedicator である素材に課すことまでは許さないと述べるほかは、§2.2・§5.2(b)・§1.3 に分かれている）。
2026-11-01 に外部の敵対的レビューがこの読みを問い（`ACD-1.0.against.md` #279）、
次版の草案に相互参照を足すことも検討したが、**答えは本文全体で既に出ており、足す語は
長さ（register B3）に対する費用になる**ので、本文は変えずにこの FAQ で答えることにした
（`ACD-1.4-CHANGELIST.md`「外部の AI による敵対的レビューを当てた結果（2026-11-01）」節）。
**審査者が同じ問いを立てうることは変わらない** —— 1 条だけ読む読者のために、ここに書く。

**適用した本人が、後から「公正な報酬」を請求できるか**（2026-12-30 追加）。ドイツなどの法は、著作者の報酬の請求権を前もって放棄できないとする。英語で答える。

> **English (ACD-1.4): some countries say that an author cannot give up fair pay in advance. Can the author come back and charge You?**
>
> **For software, the EU rules on fair pay leave computer programs out. For other material, EU and German law make room for an author
> who gives the work to everybody for free. The case that stays open is an author who is not the Dedicator.**
>
> **What the text does.** ACD-1.4 asks for no payment (Sections 4.1 and 10.1). The author gives up *"any right to compensation,
> remuneration, levy, or royalty arising from any use of the Work"* (Section 3.2), as far as the law allows (Section 3.1), and promises
> not to bring a claim that treats a permitted use as wrongful, with a few named exceptions (Section 5.1). Those words cannot beat a law that
> forbids giving up the claim, so the answer has to come from the law:
>
> | Law | The rule on pay | What it says about free licences |
> |---|---|---|
> | EU, Directive 2019/790 | Authors who license or transfer their exclusive rights are to receive *"appropriate and proportionate remuneration"* (Article 18), and may ask for more later (Article 20) | Recital 82: nothing in the Directive prevents *"non-exclusive free licences for the benefit of any users"*. Article 23(2): Articles 18 to 22 *"do not apply to authors of a computer program"* (copies: [18](rounds/2026-12-03-eu-dsm-2019-790-art-18-23-recitals-72-82-snapshot.txt#L14-L14), [23](rounds/2026-12-03-eu-dsm-2019-790-art-18-23-recitals-72-82-snapshot.txt#L24-L24), [82](rounds/2026-12-03-eu-dsm-2019-790-art-18-23-recitals-72-82-snapshot.txt#L30-L30)) |
> | Germany, Copyright Act | The claims to fair pay and to a further share cannot be waived in advance ([Section 32](https://www.gesetze-im-internet.de/urhg/__32.html), [Section 32a](rounds/2026-12-13-de-urhg-32a-2-3-bgb-111-snapshot.txt#L16-L16)) | Subsection 3 of both says it in the same words: the author may grant everybody a simple (non-exclusive) right of use free of charge. [Section 69a(5)](https://www.gesetze-im-internet.de/urhg/__69a.html) takes computer programs out of Sections 32 to 32g altogether |
> | India, Copyright Act | The author of a literary or musical work used in a film may not *"assign or waive the right to receive royalties"* that are shared with *"the assignee of copyright"* ([copy](rounds/2026-12-05-in-copyright-act-1957-s18-19-21-30-57-snapshot.txt#L15-L15)) | No sentence about free licences in the part we hold |
>
> The German sentence fits the licence in Section 4. It does not speak of the surrender in Section 3; Section 4 stands without it
> (Section 4.4).
>
> **Where You could still be asked to pay.** A company applies ACD-1.4 to music or text that it bought cheaply from a freelancer. In
> Germany, Section 32a(2) of the Copyright Act lets an author whose pay is strikingly low claim directly from a third party further down the licence chain who
> earned the money. The exception for free licences is about what *the author* grants, and here the author granted nothing to the public.
> The company cannot give up the author's claim (Section 2.7) and does not promise that there is none (Section 13.2). We do not know
> how a court would treat a user who got the work for free. For programs, Section 69a(5) rules out this claim.
>
> **Is this special to ACD?** No. A company that releases the same music under MIT leaves the user in the same place, and the author's own free
> licence is protected in the same way under either text.
>
> **Criterion 1 of the Open Source Definition** says that the license shall not require a royalty. ACD-1.4 requires none; a claim of this
> kind comes from a statute. Collecting societies and levies on devices are a different question. No lawyer has read this answer.

**なぜ足すか**: §3.2 は報酬の請求権まで手放すと書くので、「法が放棄を許さない国では、その文は空ではないか。作者は後から請求できるのか」と問われる。材料は日本語の記録（[`ACD-1.0.jurisdictions-2.md`](ACD-1.0.jurisdictions-2.md) §3・想定問答 meta の Q16 の追記）に在ったが、審査者が読む英語には無く、プログラムを外すドイツの 69a 条 5 項はどの冊にも無かった。**逆側**: (1) 会社が当てて作者が別に居る場面を、自分から 1 つ見せる。(2) 32 条 3 項と 69a 条 5 項は、2026-12-30 に道具がモデルを通して返した字で読んだ。写しは `rounds/` に無い。(3) 「プログラムには無い」は、指令 23 条 2 項とドイツの条文から言えることで、ほかの加盟国の国内法は 1 つずつ当てていない。前文 82 は条ではなく、裁判所を縛る字ではない。(4) インドの条文は譲り受けた人と分ける使用料の話で、無償で万人に許した場面に当たるかは確かめていない。

**Application (ACD-1.4).** A distributor wants to authorize its production contractor before the contractor receives any copy. Does ACD require every authorization to pass through the original author? The Covered Rights licence is expressly sublicensable and transferable. A recipient exercising permission can also have rights directly from the Dedicator. Identify which route is being invoked and the rights that the Dedicator held in the first place. [§4.1](ACD-1.4.txt#L222-L224)

**適用例（ACD-1.4）**　配布者が作業を委託するとき、§4.1 の Covered Rights の許諾は再許諾も移転も認めている。委託先が配布者から再許諾を受ける場合と、自ら許しを行使する者（§1.6・§4.6 の You）として適用者の許諾を直接行使する場合のどちらかを確認する。いずれも出発点は適用者が持つ権利である。

### A31. モデルの重みを営業秘密として守ってきた。ACD を付けて公開すると、営業秘密はどうなるのか

**ACD は営業秘密を名指して許諾していない。ただし受け手に営業秘密を主張しない約束は届く。そして公開した時点で、秘密は事実として失われる。**

- **許諾の面**: §1.5 の Covered Rights は著作権・実演・放送と録音録画・データベース権・不正な抽出に対する権利と
  「同様の効果を持つ権利」を挙げ、**営業秘密を名指していない**。それが「同様の効果を持つ権利」に
  含まれるかは本文が決めておらず、法域による（`ACD-1.0.against.md` #31・OpenMDW は明示的に含める）。
  §11.4 は、ACD が及ぶのは Covered Rights・§8 の特許・§12 の人格権だと述べ、続く文で *"save that the covenants in
  Section 5 are promises about the Dedicator's own conduct and are not limited by this sentence"* と §5 の約束を外す
  （2026-11-27 訂正: この行は後半を落とし「だけ」と書いていた）。**§1.5 の第 1 文は開いた類である**:
  *"every right that the Dedicator holds or may come to hold in the Work … however arising, including …"* で、
  列は例示なので、営業秘密が第 1 文の内と読む側も立つ（`ACD-1.5-UNIQUE-READING.md` の §1.6 第 1 文の行・
  確定した ACD-1.5 の 1.6 でも同じ）。
- **約束の面（有利）**: §5.1 第 2 文 *"any claim or cause of action, whether now known or unknown, that treats as
  wrongful, or as without legal basis, a use of the Work that this Dedication permits or purports to permit"* は、
  受け手の使用を営業秘密の不正使用とする Dedicator の請求にも届く（列挙された例外 —— 特許・商標と名・虚偽の言明・
  写しの提供や使用の許しでないサービスの代金として合意した支払い —— のどれでもない）。この一般の約束は 1.2 から在り、1.0・1.1 には無い。**逆側**: 約束は許諾でない
  （Chestek 氏 2024-10-05 は別の草案に「営業秘密の権利を与えない」ことを OSD の問題と書いた・`against.md` #31）。
  **相手を「第三者」と呼ぶだけでは、Dedicator の請求が残るとは言えない。** §1.6 の You は許しを行使する者で、
  §2.3 は事前の認識や受諾を求めない。§5.1 は、秘密を盗んだ人や元の雇用者という人物の類を例外にしていない。
  許された使用への請求なのか、それとは別の取得行為などへの請求なのかを、行為・時点・権利者から区別する必要があり、
  個別の請求が残るかは未確認である。§2.7 が触れないとするのは**他の権利者が持つ権利**で、Dedicator が他人に対して持つ
  請求すべてではない。営業秘密が Covered Rights の内なら §3 の放棄も問題になるが、約束だけなら相手の呼び方で
  権利が一律に保存される、という対比にはできない。
- **事実の面**: 営業秘密の保護は秘密であることに依存するので、重みを誰でも取得できる形で公開すれば、
  **許諾の有無にかかわらず**秘密としての保護は残らない。ACD を付けても付けなくても同じである。

**したがって「ACD を付けたから営業秘密を手放した」でも「営業秘密は ACD の外だから守られている」でもない。**
守りたい秘密があるなら、公開しないことだけが手段である。逆に、第三者の営業秘密を含むデータで
学習したモデルを公開する場合、その第三者に対する責任（契約・不正競争）は ACD の外に残る（§2.7 / §13.2）。

2026-11-01 の外部監査（`ACD-1.4-ADVERSARIAL-TRIAGE.md` の J-18・B-06）が、「AI 完全フリー」という
見え方がこの境界を隠すと指摘したので、使う側の問いとしてここに置いた。

### A32. 特許を持っている。その方法を説明した文書に ACD を付けてよいか

**付けてよいが、その方法の特許を手放すことに近い。** ACD-1.4 の §8.4 は、Work が教える特徴について、学習から生じたモデルと出力に特許許諾を及ぼす。

- **何が起きるか**: 誰かがあなたの文書でモデルを学習し、そのモデルが方法を実施するコードを出力すれば、その出力についてあなたの請求項は許諾されている。文書そのものは方法を実施しないので §8.1 が届くかは読みが分かれるが、§8.4 は届く。**小さなモデルを経由するだけで足りる。**
- **止められるか**: 止められない。§8.2 は条件を置かず、Dedicator がこの Dedication の下で、どんな理由でも終わらせることはできない（受領者が Dedicator や他の人に特許訴訟を起こしても）。範囲を後から狭める根拠は §2.2 が与えず、特許を主張しない約束は §8.6 に在る（2026-11-29 に 1.4 の本文に当てて直した）。
- **どうすればよいか**: その方法の特許を保ちたいなら、説明文書に ACD を付けない。**特許を持つ組織が文書に適用する前に確かめるべき最大の点である**（`against.md` #16 / #282・register B7）。
- **版**: 1.0 の §8.4 は因果の限定を持たず、もっと広い。1.1〜1.3 は読みが割れている（#282）。

**これは法律の助言ではない。** 法的レビューは受けていない。

**Application (ACD-1.4).** A company practices a patent claim in the dedicated tool and in an unrelated device. Does coverage of the first use clear the second? Section 8.3 ties coverage to the acts described by §§8.1 and 8.4. Identify the product, feature and act for each use. A claim number shared by the two examples cannot substitute for that analysis. [§8.3](ACD-1.4.txt#L407-L409)

**適用例（ACD-1.4）**　ACD を適用したツールと無関係な装置の双方で同じ特許請求項を実施しても、ツールについての許諾だけで装置の実施まで許諾されたとは判断できない。§8.3 に従い、それぞれの製品のどの機能について、どの行為が §8.1 または §8.4 に該当するかを確認する。

#### A32 の続き —— 適用したとき、特許はまだ出願中だった。登録の前の利用の分を後から請求できるのか。出願を売られたら、買った側は利用者を止められるのか（2026-12-30 追加・issue 22291）

> **English (ACD-1.4):**
>
> **If the Dedicator still holds the application when the patent is granted, the patent licence covers You from then on. A charge
> for the time before grant is not named, and we read the promises as reaching it. If the application is sold before grant, ACD-1.4
> has a gap, and we say so (errata E106).**
>
> Section 8.1 licenses *"every patent claim owned or controlled by the Dedicator, now or in future, that those acts would
> infringe"*. It does not use the word *application*. Suppose a company releases a compression library under ACD-1.4 while its
> patent application on the method is pending.
>
> | What happens next | Can You be charged or stopped? |
> |---|---|
> | The patent is granted to the company | No, for acts Sections 8.1 and 8.4 reach. A claim that comes into being later is owned *"in future"*, and nobody has to apply the Dedication again |
> | The company asks for a royalty for the months between publication of the application and grant | We read it as promised away, but no sentence names it; see below |
> | The company sells the application, and the patent is granted to the buyer | **Perhaps yes, by the buyer.** The company never owned the granted patent. Section 2.8 binds a person to whom *"a patent claim that Section 8 reaches"* is transferred, and whether a claim in an application is one already is not settled by the words |
> | The company sells the patent after grant | The buyer takes subject to the licence, *"to the fullest extent the law permits"* (Section 2.8) |
>
> **The time before grant.** Some laws give an applicant money for that period. In the United States a patent includes
> [*"the right to obtain a reasonable royalty from any person who,"*](rounds/2026-12-13-us-35-usc-154-d-provisional-rights-snapshot.txt#L14-L14) after publication and before issue, makes, uses or sells the invention with
> actual notice of the application. Japan's Patent Act has a similar claim, against a person who works the invention as a business
> after a warning or with knowledge ([Article 65(1)](rounds/2026-12-14-jp-tokkyoho-33-34-34-3-65-e-gov-api-v2-snapshot.txt#L35-L35)); it can be used only after registration ([Article 65(2)](rounds/2026-12-14-jp-tokkyoho-65-2-3-34-2-e-gov-api-v2-snapshot.txt#L15-L15)).
> Such a claim is not one for infringement, so it may fall outside Section 8.1. That is also why the second sentence of
> Section 5.1 matters. There the Dedicator promises not to assert any claim that treats a permitted use of the Work as wrongful
> *"or as without legal basis"*. What it leaves out is a claim *"for patent infringement (Section 8)"*. A claim that is not for
> infringement stays inside the promise, and Section 15.1 prefers the reading that grants more to You.
>
> The other reading is that the exception means patents as a whole, since it points to Section 8, and that a statutory payment
> does not call the use wrongful. The words do not exclude it.
>
> **The sale before grant.** This is a real gap, not only a doubtful reading. An application can be sold separately from the patent
> it may become: Article 33(1) of Japan's Patent Act and [Article 71](rounds/2026-12-13-epc-71-74-application-transfer-licence-law-applicable-snapshot.txt#L14-L14) of the European Patent Convention say so. ACD-1.4 does not make the
> Dedicator promise to sell it only subject to the Dedication. ACD-1.6 and the 1.7 draft close this part (the licence only where the Dedicator controls the claim at some time; the promise either way — known-limits #25): they count a patent
> granted on an application the Dedicator owned or controlled, and they bind the person who takes the application
> (Sections 1.7, 7.2(b) and 7.5). They leave the charge for the time before grant to each country's law.
>
> **Do approved licences say more?** Not the ones we checked for this answer. Apache-2.0, MPL-2.0 and GPL-3.0 grant patent
> licences, and none of the three mentions a patent application. One licence sent to `license-review` in 2013 did: its definition covered
> [*"all claims in issued patents or pending patent applications"*](rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt#L92-L92). It was not approved; its submitter stopped the process. In
> the messages we keep, one concern is that patent provision's
> [*"broad reach across the UC system"*](rounds/2013-10-to-12-license-review-tidepool-health-data-observed-1of2.txt#L51-L51), a university's. Nobody objected to naming applications.
>
> **The Open Source Definition.** No criterion asks a licence to bind a person who is not the licensor. The gap is a limit on what the
> grant achieves, and it is the same kind of limit as a patent held by a stranger (Section 8.5).
>
> **What people can do.** A Dedicator with an application pending can say so next to the notice, and can sell the application only
> in writing and subject to the Dedication. A recipient who cares can search published applications under the Dedicator's
> name; an application that is not yet published cannot be found. No lawyer has read this answer.

**なぜこの答えを足すか**: 特許の条を読む審査者は、「後から出てくる特許」を最初に試す。正誤表 E106 は 2026-12 に欠陥として記録したが、問いの形では、想定問答にも質問の索引にも無かった。書く途中で、E106 (ii)（補償金の請求）は §8.1 だけを当てていて、§5.1 第 2 文を当てていなかったと分かった。例外の語は「特許」ではなく「特許の侵害の請求」なので、侵害でない請求は約束の中に残る読みが立つ。同じ日に E106 へ 1 文足した。

**逆側**:

- **穴を 1 つ、審査者の索引に載せる。** 出願の売却（E106 (i)）は 1.4 では閉じず、読みでも救えない。
- **§5.1 の読みは弱い所が在る。** 「§8」と括弧で指すので、例外は特許の全部だと読む人は出る。§1.5 も特許の権利を Covered Rights の外に置き §8 へ送る。米国の実施料は発行された特許の一部とされるので、逆に §8.6 の不行使の約束が届く読みも在り（E106 の逆側）、どの道で守られるかは定まらない。
- **日本の 65 条 3 項は助けになるかもしれないが、当てていない。** 仮通常実施権を持つ者には補償金を請求できないと定める。通知だけの許諾が仮通常実施権に当たるかは確かめていない。
- 「出願」の語が無いことを確かめたのは、手元の全文 3 本（Apache-2.0・MPL-2.0・GPL-3.0）だけで、承認済みの全部ではない。
- Tidepool が提出者の側で止まったことは [`ACD-1.0.review-readings.md`](ACD-1.0.review-readings.md) §1.166 の記録による。出願の語が理由だったとは書いていない。

### A33. ACD のファイルのタグを残したまま手を入れた。自分の改変分まで ACD になるのか

> **English:** Keeping a tag that was already there is not applying the Dedication, on our reading.
> Section 16.1 speaks of placing a notice in order to apply it, and Section 1.4 (1.0: Section 1.3)
> makes a Dedicator of the person applying it. You are free to keep or remove the tag (Section 10.2).
> If your changes are under other terms, say so next to the tag. No court has tested this.

**なぜ問うか**: 有効に適用された場合、§3 の献呈と §8 の許諾には本文上の撤回・終了の仕組みがない。そのため既存のタグを残して改変版を配るときにも、誰がどの素材に適用したのかを確かめる必要がある。**SPDX のタグは REUSE などの道具が既定で残すので、誤った適用は起きやすい**（2026-12-01 に戻した文: 別の AI の訂正がこの不利な事実を落としていた）。ACD-1.4 からタグだけでも適用になるので（§16.1・`ACD-1.1-SELF-AUDIT.md` §3v）、この線がタグにも引かれる。§16.2 は、Dedicator が適用した素材に付くタグを十分な通知とし、Dedicator が置いた通知を適用とするが、誤って残しただけでも有効な適用が必ず成立し、錯誤などの法上の救済も無いとまでは定めない。成立と法上の救済は **A20** と[法律家への問い 4](QUESTIONS-FOR-COUNSEL.md)に残る。

- **読みの根拠**: §16.1 は *"To apply this Dedication, place a notice"* で、目的の語と「置く」行為の語を持つ。残すことはどちらにも当たらない。寄与の黙示の許諾（inbound=outbound）についても、Pamela Chestek 氏（OSI のライセンス委員会の委員・元委員長。委員会の判断ではない）は *"But implied licenses are narrowly construed and there is also some really weird, underinclusive case law around implied licenses in some circuits in the U.S."* と書いた（`license-discuss` 2025-12-08）—— 上流への寄与の話で、下流で改変して配る人のタグの話ではないが、「残しただけで適用」と扱う読みは黙示の側で、狭く解釈される向きに在る。 **⚠ 同じ通の後段は逆の向き**: 氏は、寄与した人は寄与するときに project の licence の条件を受け入れている（*"When I created my contribution I necessarily accepted the terms of the outbound license"*）と書き、条件を知り、寄与がその条件で許諾されると分かっていたことを、黙示の inbound=outbound と同じ仕組みと述べた。タグを残したまま改変して配る人にこの仕組みを当てれば、改変分を同じ条件で出したと読む側の材料になる（写し: `rounds/2025-12-license-discuss-contributor-clauses-chestek-express-observed.txt`）。
- **どうすればよいか**: 改変分を別の条件で出すなら、タグの隣にそう書く。書かないと次の読み手には区別できない。
- **⚠ 逆側**: これは読みであって判決ではない。残したまま配ったことを適用の表示と見る余地はある。この余地は errata E90（重さ Medium・1.4 では一部）に記録した: 1.4 の §16.2 は「Dedicator が置いた notice」に絞ったが、Dedicator は「適用する者」と定義されるので語が円を描き、この答えは本文ではなく我々の読みに頼っている。確定した ACD-1.5 は、他人の notice を*それが適用している素材と一緒に*渡す・記録すること、名を挙げることは、適用するためでない限り適用でない、と本文に足した（CHANGES の 16）。errata E90 の逆側は、notice を新しい素材へ写した人はその素材に適用している（そうでないと受け手はタグに頼れない）と読む —— 写すことは ACD-1.5 の 10.2 の除外（渡す・記録する）に当たらず、その人がその素材の Dedicator なら適用と読まれうる、までで、本文の語がそう決めるのではない。
- **本文の外の話**: 改変者の表示に依拠した受領者の主張（黙示の許諾や estoppel）は ACD の外の一般法の問題である。§2.5 は Dedicator（と、法の許す限りで §5.3 により §2.8 が名指す承継人など）の行為にしか掛からない。

**これは法律の助言ではない。** 法的レビューは受けていない。

**Application (ACD-1.4).** A maintainer includes a translation whose submitter expressly chose other terms. A mirror later redistributes the package. Who promised to identify the exception? The undertaking attaches to the Dedicator who included the material or caused its inclusion. It calls for identification accompanying the Work. Its text does not impose the undertaking on the mirror merely for receiving or redistributing the package. [§2.6](ACD-1.4.txt#L168-L182)

**適用例（ACD-1.4）**　投稿者が提出時に別条件を指定した翻訳を作品に含める場合、§2.6 で対象外の素材を識別できる表示を約束しているのは、その翻訳を含めた、または含めさせた適用者である。完成したパッケージを受け取って再配布しただけのミラーには、この約束は課されない。

### A34. 自分の作品の一部（例: `corpus/`）だけは学習に使わせたくない。opt-out の通知を置けば ACD から外れるか

> **English (ACD-1.4):** A Reservation alone does not take material out of an ACD notice's scope. Before applying the Dedication, You can identify only the material You intend to dedicate: Section 16.2 applies the notice to the material it identifies, and material outside that identified scope does not become part of the Work through that notice (Section 1.3). Within the scope of a broader notice, Section 16.2 recognises a narrower notice the Dedicator has placed that assigns material to other terms, such as another licence or a reservation of all rights (ACD-1.6, which this repository applies, and the 1.7 draft differ: a reservation of all rights that names no other terms keeps nothing out). A notice that only reserves text and data mining or training (an Article 4(3) DSM opt-out, a robots or "noai" signal) assigns nothing to other terms. So far as the Dedicator's Covered Rights and patent claims are concerned, Section 6.2 does not read it as a Reservation. Neither way of setting the scope withdraws permissions already given under the Dedication (Section 2.2).

**opt-out だけでは、ACD の通知が対象とする素材を外せない。ただし、最初の適用で対象素材を限定することと、広い通知の対象内に別条件の例外を置くことは別である。** この答えは **確定した ACD-1.4 の文**についてのもの（2026-11-23 に凍結した本文で引用を確かめた）（§16.2 の第 2・第 3 文と、2026-11-10 に足した *"a notice that is only a Reservation assigns nothing to other terms (Section 6.2)"*・`ACD-1.4-SECOND-CLARITY-TRIAL.md` §14.24 の T52）。

- **最初から対象に含めない方法**: まだ ACD を適用していないプロジェクトなら、例えば通知で「ACD-1.4 は `src/` 内の素材だけに適用する」と識別する。§16.2 はその通知が識別する素材に適用し、`corpus/` がその範囲外なら、その通知によって Work にはならない（§1.3）。範囲外に置くために、別ライセンスやすべての権利を留保する通知まで必須とはしていない。
- **広い通知の対象内に例外を置く方法**: 適用するとき、その素材の隣に別のライセンスを名指す通知か、すべての権利を留保する表示を置く（§16.2 の「狭い通知」）。学習だけを禁じる別条件を使う場合も、単に Reservation を置くことと、その素材を別の条件へ割り当てることを区別する。
- **外れない通知**: TDM や学習の留保だけを述べる通知、robots の指示、"noai" の meta、ホスティングが既定で付ける信号。どれも「他の条件への割り当て」ではなく、§6.2 は Dedicator の Covered Rights と特許請求項に関する限り、それを Reservation として読まない。§6.3 は Dedicator 自身が後から置いた Reservation も、Dedicator にできる限りで撤回する。
- **なぜこう決めたか**: 留保だけの通知で素材が外れると読めると、サイト全体に置いた robots の AI 拒否まで「狭い通知」になり、§6 の約束が通知 1 つで外れる。自動化システムが判定できない許可は、学ばれるための作品にとっては許可でない、という §6.5 の理由にも反する。
- **1.0 では**: 1.0 には「狭い通知」の文が無い。ACD-1.0 の通知が `corpus/` を含む素材に付いていれば、`corpus/` は Work で、そこに置いた opt-out は §6.2 により Reservation と読まれず、§6.3 により撤回される。通知の範囲を `corpus/` の外に限っても、§1.2 の *"in whole or in part"* により素材全体が Work と読まれうる（errata E61・1.4 草案で外した）。1.0 で `corpus/` を確実に外すには、範囲を限るだけでなく、`corpus/` が別の条件に属することを明示する（他のライセンスを名指すか、すべての権利の留保を置く）。E61 自体は害が確実だとは言っていない（*"to which"* と表示の範囲は逆を指す）ので、ここも「読まれうる」に留める（portfolio-aa の指摘で 2026-11-10 に足した）。
- **⚠ 逆側**: 有効な適用の範囲に含まれる素材については、opt-out だけを置いても本文上の除外にはならず、§2.2 は撤回の仕組みを置かない。ただし、opt-out で除外したつもりの人にも有効な適用が成立したか、錯誤について法上の救済があるかは別の問いである（**A20**・法律家への問い 4）。この項は通知の本文上の扱いを説明するもので、誤認があっても必ず撤回不能の献呈が成立するとの判断ではない。
- **適用中の ACD-1.6 と 1.7 草案では、「すべての権利を留保する表示」だけでは外れない（2026-12-26・issue 21621）**: 上の答えは出す版 1.4 のものである。ACD-1.6 §10.2 は、献呈者が置いた表示のうち *"names no other licence or terms"* のものは *"puts nothing under other terms"* と決めたので、「All rights reserved」だけのファイルは献呈に入る。「このファイルは ACD ではない」とだけ書いた場合にどうなるかは、1.6 も 1.7 草案も決めていない（`ACD-1.6.known-limits.md` の 14 番の項目）。**どの版でも確実なのは**、最初の通知に対象のファイルを書くか、外すファイルに別のライセンスか条件を名指すことである。
- **一度出した素材は戻らない**: 後から別の条件の通知を置いても、既に ACD で出した素材は戻らない（§2.2）。受領者からは、どちらの通知が先かが見えにくいことがある。

**これは法律の助言ではない。** 法的レビューは受けていない。

### A35. 不行使の約束は許諾と同じか

> **English (ACD-1.4):** In the acts and circumstances considered by these patent cases, courts treated a covenant not to sue as a licence or a public non-enforcement statement as consent. Those holdings do not make every non-enforcement promise an unlimited licence. But none of the three cases decides whether a gratuitous public promise is irrevocable. Section 8.6 is the patent covenant, tied to the claims and acts Sections 8.1 and 8.4 reach; Section 5.1 expressly excepts patent infringement from its general claim covenant. Section 2.2 states the Dedication is irrevocable, and Section 2.5 states the reliance it is made to induce. Whether a court treats that as enough, where no consideration was given, is unverified.

**これらの特許事件では、対象行為と具体的事情の範囲で許諾又は同意として扱われた。無償の公の約束の取消不能性は、どの判決も決めていない。** TransCore では和解が承認した販売と消尽、Moderna では公の言明による期間中の consent とその撤回が判断された。すべての不行使の約束を、範囲の限られない許諾と同じにする判断ではない。ACD-1.4 の特許不行使の約束は §8.6 で、§8.1・§8.4 が届く請求項と行為に対応する。§5.1 の一般の請求についての約束は特許侵害を除外して §8 を指す。§2.2 は献呈の撤回不能の表示、§2.5 は依拠の意図と禁反言の約束である。この答えは **確定した ACD-1.4 の文**についてのもの（2026-11-23 に凍結した本文で引用を確かめた）。

- **米国・特許——TransCore**: *TransCore, LP v. Electronic Transaction Consultants Corp.*, 563 F.3d 1271, 1275–76 (Fed. Cir. 2009)。[CAFC 公開の判決本文](https://www.cafc.uscourts.gov/opinions-orders/08-1430.pdf)（PDF 7〜9 頁）を、別の AI（ChatGPT）が 2026-11-30 に読んだと書き、我々は 2026-12-01 に同じ PDF から字を取り出して判示 6 文を照らした（`rounds/2026-12-01-us-transcore-v-etc-2009-fed-cir-exhaustion-covenant-snapshot.txt`・上の 3 つの引用もこの写しに在る。Justia と CourtListener は 2026-11-30 に 403 だった）。不行使の約束と非独占の特許許諾は、ともに特許権者による行為の承認として扱われるが、判決が問うのは和解が具体的にどの行為を承認したかである。この事件の広い約束が販売を含むため、販売に伴う消尽が認められた。任意の約束が全分野の許諾と同じになる、または約束の範囲が無制限になるという判示ではない（2026-11-30 に別の AI が二次的な抜粋への依存を公式本文との照合に更新し、2026-12-01 に我々が写しで照らした）。
- **米国・最高裁——De Forest**: *De Forest Radio Tel. & Telegraph Co. v. United States*, 273 U.S. 236, 241–242 (1927)。*"No formal granting of a license is necessary in order to give it effect. Any language used by the owner of the patent or any conduct on his part exhibited to another, from which that other may properly infer that the owner consents to his use of the patent in making or using it, or selling it, upon which the other acts, constitutes a license, and a defense to an action for a tort."* —— 方式は要らず、相手が依拠して行為したことが許諾の成立の要素である。無償か有償かは *"must, of course, depend upon the circumstances"* とされる（引用は `rounds/2026-11-30-us-de-forest-1927-implied-licence-snapshot.txt` の写しに当てた）。
- **英国・特許——Moderna**: *Pfizer Inc v ModernaTX Inc* [2024] EWHC 1648 (Pat)。[司法府公開の判決本文](https://www.judiciary.uk/wp-content/uploads/2024/07/Pfizer-Inc-and-another-v-Modernatx-Inc-02.07.24-1.pdf) ¶183–192・¶197 と Annex 1 を、別の AI（ChatGPT）が 2026-11-30 に読んだと書き、我々は 2026-12-01 に同じ PDF から字を取り出して ¶183・184・186〜189・191・192・197 と Annex 1 の誓約の文を照らした（`rounds/2026-12-01-uk-pfizer-v-moderna-2024-ewhc-1648-paras-183-192-197-annex1-snapshot.txt`。¶57〜182 と ¶193〜196 は読んでいない）。裁判所は、この特許不行使の言明を Patents Act 1977 s.60 の consent と扱い、2020-10-08 から 2022-03-07 までの同意を認めた一方、同意は撤回可能とし、後の言明による撤回を認めた。¶183 自体も、権利行使を控えることが常に同意に等しいわけではないと区別している。したがってこの 2024 年判決は、ACD の無償の約束やすべての不行使を取消不能の許諾と扱う根拠にはならない（2026-11-30 に別の AI が当該段落と付属の言明を公式本文で照合したと書き、2026-12-01 に我々が写しで照らした）。¶186 は *"'consent' is perfectly capable of being given and then withdrawn"*、¶192 は *"non-contractual consent … between 8 October 2020 and 7 March 2022"*。
- **⚠ 逆側——3 つの判決のいずれも、無償の公の約束が取消不能であるとは判断していない**: TransCore の約束は 450 万ドルの和解金と交換のもので、対価があった。De Forest では、許諾者は補償を後の精算に回していた（*"only postponing to subsequent settlement what reasonable compensation, if any, it might claim for its license"*）ので、無償の許諾が取消不能であることは判断されていない。Moderna では、¶186 で *"'consent' is perfectly capable of being given and then withdrawn"* とされ、2022-03-07 の言明による撤回が認められた。¶197 は、一方的契約（Unilateral Contract）があったなら、それに基づく同意は少なくとも契約がその定めに従って満了するまで取消不能だと主張する余地がある（*"it would be open to Pfizer/BioNTech to argue"*）と述べるにとどまり、¶191 は、この事件に同意を与える契約は無いとした。¶14 では、Pfizer/BioNTech は *"they advance no case to the effect that, in manufacturing a COVID-19 vaccine, they acted or relied on or were induced by the Pledge"* と、依拠して行為したとの主張を立てないと認めている（我々の写しに在る）。
- **⚠ 逆側——TransCore の系統そのものの読みにくさ**: のちに委員長になった McCoy Smith 氏（2026-01〜）は、当時 Intel で BSD+Patent を提出した立場で、*"I find the Transcore line of cases, considered together, quite murky on how one determines when, and of what scope, an implied patent license exists"* と書いた（`license-review` 2016-01-21）。論じたのは黙示の特許の許諾の範囲で、約束の撤回ではないが、上の「実質は同じ」を TransCore の 1 句だけで支えるのは強すぎるという向きの材料になる。アーカイブ全体で、Moderna の誓約の撤回や、公の特許の誓約の撤回可能性を論じた通は見つかっていない（cb の採掘・2026-11-30）。
- **英国・著作権では未確認**: 英国の著作権法で covenant not to sue が CDPA 1988 s.90(4) の「licence」に当たり、後継者を拘束するかは未確認である。Moderna は特許法 s.60 の事案で、著作権の事案ではない。
- **確定した ACD-1.5 では**: 2.5(b) が特許不行使の約束を置き、2.5(a)・(c)・(d) は別の権利・請求を扱う。2.2 が Covered Rights の許諾、2.3 が特許の許諾、2.4 が許諾を撤回不能（irrevocable）とし、7.1 が献呈そのものを撤回不能とする。TransCore の等価性の整理は、1.5 が許諾と約束を並べることの支えになる。

**これは法律の助言ではない。** 法的レビューは受けていない。
