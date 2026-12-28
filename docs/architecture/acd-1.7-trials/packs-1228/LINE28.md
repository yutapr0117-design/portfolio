# LINE28 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `c09b606097572fc9…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-D.md](READINGS-D.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 先に読みたい20案

OpenAI Codex (ChatGPT)　·　全体の案内　·　条文別の索引

冒頭の6案は、同じ論点に対して範囲の狭い文言や異なる立場を採用できるよう、個別パッチも残しています。選択肢を併用する場合は同じ条の変更を先に統合してください。

- 優先する6案をまとめた差分　0001・0002・0004・0006・0009・0011
- 20案をまとめた差分　上記6案も含みます。

各案で示す旧案のIDは論点別に選びました。機械的な語句の近さを記録した comparison.csv とは選び方が異なります。

### 0001　§3.1　集中管理団体の留保を会員に帰属させる根拠を定める

委託団体が自らの名前で留保しただけでも、第3.1条の冒頭の約束に会員が違反したように読める。

委託関係そのものを越え、作品を特定した指図か、明示の承認を要する。撤回可能な過去の留保を撤回する文は残す。

**現行**

> to make none that identifies the Work.

**改稿案**

> to make none that identifies the Work. For purposes of the first sentence, a Reservation made by a collective management organisation under a prior arrangement described in Section 2.5(a) counts as the Dedicator's own only if the Dedicator directs or expressly adopts it for the Work.

**残る問題**　授権が黙示だった場合の責任は狭まる。団体の行為を会員に帰属させるには、指図または明示の承認を示す必要がある。

比較対象 RT27-0015　団体の行為を献呈者に帰属させる条件を「指図・明示の承認」に絞る。撤回権の所在だけでは結論が出ない場合を扱う。

Issue　｜　PR　｜　差分　｜　[§3.1　277–283行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L277-L283)　｜　[関連する開示 §2・30](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L153)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0002　§5.1　登録の強制が及ぶ経路だけを切り出す

法令に従って一つの窓口で登録を求めたら、提供者の責任制限が外れるのか。

法がその窓口で要求する最小限に限り提供者自身の条件から外す。権利取得に登録を要求する余地は与えない。

**現行**

> a condition, obligation, or restriction that this Dedication does not itself impose.

**改稿案**

> a condition, obligation, or restriction that this Dedication does not itself impose. For a particular delivery, the Dedicator may require only such registration as the law compels the Dedicator to require for that delivery. No grant under this Dedication depends on registration.

**残る問題**　他の提供経路も同じ法の対象かは別途確認が要る。自主判断による本人確認には使えない。

比較対象 RT27-0035　公簿への許諾の記録とは別に、ダウンロード窓口の法定登録を対象とする。登録制度が必要な取引の限界を本文に置く。

Issue　｜　PR　｜　差分　｜　[§5.1　330–331行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L330-L331)　｜　[関連する開示 §2・31](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L154)　｜　[N6　現時点で履行できるか](https://opensource.org/licenses/review-process)

### 0004　§2.3　評価による選抜と特徴の学習を分ける

ベンチマークにより既存モデルを選択しただけで、もともとある特徴まで学習したことになるか。

選抜単独の扱いを明記する。評価に基づいて後から特徴を変えた場合、教示や具現が別にある場合は残す。

**現行**

> merely because the Work was processed, or was the starting point for what was made.

**改稿案**

> merely because the Work was processed, was a starting point, or was used only to select a pre-existing implementation of that feature.

**残る問題**　選抜自体が技術的特徴の一部になる例では、何を特徴と呼ぶのかがなお重要になる。

比較対象 RT27-0004　寄与と組合せの問題から離れ、既存実装の選抜が侵害特徴の由来に与える効果を扱う。

Issue　｜　PR　｜　差分　｜　[§2.3　197–198行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L197-L198)　｜　[関連する開示 §2・5](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L110)　｜　[N7　既存の許諾で足りない具体的な範囲はどこか](https://opensource.org/licenses/review-process)

### 0006　§1.11　複数の投稿の一括送信で議論用の印を局所化する

一括投稿の一部分だけが議論用のとき、他の独立した変更まで対象外になると受領者の判断がぶれる。

印が特定した部分だけを除く。全体を議論用と明示した場合は全体を除く。

**現行**

> as being for discussion only, or is submitted to a repository

**改稿案**

> as being for discussion only (the mark excludes only the material it identifies), or is submitted to a repository

**残る問題**　どの部分か特定できない曖昧な印をどう扱うかは残る。投稿側が誤って権利を失わないかを優先して見る。

比較対象 RT27-0009　拒否・守秘などの類型の中で、議論用の印が同一送信中の無印の素材に及ぶかを決める。

Issue　｜　PR　｜　差分　｜　[§1.11　130–132行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L130-L132)　｜　[関連する開示 §2・25](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L148)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0009　§7.2　死後の実演家の利益を著作者と並べる

定義は実演家を含めるが、死後の人格的利益の後半だけが著作者を挙げている。

人格権以外の死後保護にも実演家を含め、誰が行使するかは適用法に残す。

**現行**

> the Dedicator's personal interests as an author; and

**改稿案**

> the Dedicator's personal interests as an author or performer; and

**残る問題**　相続人等が拘束され得る範囲を広げる。独立した第三者固有の権利を処分できるとは言えない。

比較対象 RT27-0006　死後の人格的利益について実演家を明記する。承継時に一般の例外が残るかという問題とは独立する。

Issue　｜　PR　｜　差分　｜　[§7.2　449–449行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L449-L449)　｜　[関連する開示 §3・28](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L212)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0011　§6.1　法定の留保を著作権と特許の両方に明示する

特許の含意についての文と権利消尽の文が接続され、法定例外まで特許に限るように見える。

特許の含意の上限を独立した文にし、法定の権利制限を権利種類にかかわらず明示する。

**現行**

> beyond what its words give, and leaves exhaustion of rights, statutory exceptions and statutory limitations on rights intact.

**改稿案**

> beyond what its words give. Exhaustion, statutory exceptions and statutory limitations remain available for every kind of right.

**残る問題**　消尽が成立するかは各法域の事実に依存する。独立の権原を新たに付与する文にはしない。

比較対象 RT27-0030　権利者の別による限定から離れ、消尽と法定例外の対象となる権利の種類を明記する。

Issue　｜　PR　｜　差分　｜　[§6.1　397–399行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L397-L399)　｜　[N4　文意と構文を明確にできるか](https://opensource.org/licenses/review-process)

### 0003　§2.5　団体への旧委託の例外を更新前後で区切る

本人の同意で委託範囲を増やす場合、変更があっただけで古い委託対象全部が例外から外れるのか。

本人の同意を伴う追加部分に限って例外を外す。もともとの対象は委託が続く間だけ保護する。

**現行**

> while that assignment or entrustment continues on the terms then agreed or as later changed without the Dedicator's agreement.

**改稿案**

> while that arrangement continues, but only to its original extent as modified by changes made without the Dedicator's agreement. An extension agreed by the Dedicator does not protect the added rights or period.

**残る問題**　条件の変更で全体を失う従来の読みより会員側に有利。権利別に旧条件を保存できるかを確認する。

比較対象 RT27-0011　専用許諾後の援助から離れ、旧委託の更新で増えた対象と期間だけを例外から外す。

Issue　｜　PR　｜　差分　｜　[§2.5　224–230行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L224-L230)　｜　[関連する開示 §2・30](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L153)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0005　§2.3　部分採用された寄与を採用日ごとに扱う

一つの投稿を複数の版に分けて取り込むと、最後まで未採用の断片にも最初の組合せが及ぶかが揺れる。

部分ごとの初採用時を基準とし、採用されない部分だけは送信時に戻す。

**現行**

> taken as it stood at that Contribution's first inclusion in it or, if never included in it, at that Contribution's submission.

**改稿案**

> as it stood when the relevant part of the Contribution was first included in it or, for a part never included, when the Contribution was submitted.

**残る問題**　処理単位が細かくなり、分割によって基準版が動く。単一の変更が複数部分にまたがる場合の証拠を要する。

比較対象 RT27-0004　寄与全体に一つの版を対応させる方法から、部分ごとに採用版がずれる扱いへ移す。

Issue　｜　PR　｜　差分　｜　[§2.3　203–205行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L203-L205)　｜　[関連する開示 §2・27](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L150)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0007　§10.4　拒否した人の範囲と拒否した素材の範囲を分ける

一つの投稿内で一つのファイルの特許だけを留保した場合、同じ人が出した無関係のファイルにまで全面拒否が広がるか。

一部の権利だけを残す変種を作らず、指定した素材に限ってその人からの付与を全て止める。

**現行**

> withholds all of it for the person on whose behalf it is made, and does not affect another person's application of this Dedication.

**改稿案**

> withholds all of it for the person represented. This applies to the material identified in the statement or, if none is identified, to the entire Contribution. No other person's application is affected.

**残る問題**　素材を指定しなかった場合には当人の投稿全体が対象。提出者が全体の拒否を意図したときに齟齬を招き得る。

比較対象 RT27-0050　拒否の時期・公開方法には触れず、拒否の客体を指定素材と人の組で定める。

Issue　｜　PR　｜　差分　｜　[§10.4　591–593行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L591-L593)　｜　[関連する開示 §2・25](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L148)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0008　§2.5　権利者を手伝える範囲を旧契約上の最小義務で止める

旧契約で情報提供だけを義務づけられた場合に、追加の提訴支援まで許される余地がある。

契約上避けられない行為の限度に絞る。適用後の契約変更で協力範囲を広げない。

**現行**

> as required by a contract the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication;

**改稿案**

> but only to the extent necessary to comply with a contract the Dedicator made before application, on the terms in force at application;

**残る問題**　何が履行に必要だったかの事実確認は増える。法令による強制は第8.2条の別問題として残る。

比較対象 RT27-0011　旧契約上の義務がある場面に絞り、そこからはみ出す任意の援助を区切る。

Issue　｜　PR　｜　差分　｜　[§2.5　243–245行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L243-L245)　｜　[関連する開示 §2・26](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L149)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0010　§1.7　出願時の支配と登録後の許諾権限を別の時点で問う

出願を保有していただけで、売却後に成立した請求項を許諾したと読まれやすい。

定義に入ることと第2.3条の支配を別に問う。第2.5(b)の約束は変えない。

**現行**

> controlled at such a time is a Patent Claim.

**改稿案**

> controlled at such a time is a Patent Claim. Inclusion by reason of an application does not of itself establish control of the granted claim under Section 2.3.

**残る問題**　別々の根拠を示す費用が増える。将来の請求項を拘束する権限を実際に持っていた場合を排除しない。

比較対象 RT27-0012　出願が特許に変わる時間差を扱い、定義上の包含から登録後の支配を当然には推定させない。

Issue　｜　PR　｜　差分　｜　[§1.7　100–100行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L100-L100)　｜　[関連する開示 §3・25](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L206)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0012　§4.2　権利の移転後に再承諾を求めない

新しい権利者が現れた日に、承諾済みの人にまで申込みをし直す義務が生じるのか。

承諾を終えた人に移転だけを理由とした再承諾を求めない。まだ承諾していない人への申込みは残す。

**現行**

> A response that proposes different terms does not end the offer.

**改稿案**

> A counteroffer does not end the offer. Under this Dedication, a transfer of rights does not require renewed acceptance by an existing licensee.

**残る問題**　承継が実際に成立したかは別途確認する。強行法による方式を免除できるとは限らない。

比較対象 RT27-0017　既に成立した承諾が権利移転でやり直しになるかに限定する。

Issue　｜　PR　｜　差分　｜　[§4.2　309–310行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L309-L310)　｜　[関連する開示 §3・22](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L200)　｜　[OSD7　再配布先が追加契約なしに得る権利](https://opensource.org/osd)

### 0013　§5.4　許諾料を含む一括請求を金額別に判定する

同じ請求に複製代金と許諾の対価が混じると、一方の名目で他方を請求し得る。

目的で代金を分け、複製や役務に対応する分だけを例外に残す。

**現行**

> a payment You agreed to make for a copy that the Dedicator provides or for a service of the Dedicator, in either case not for permission to use the Work; or

**改稿案**

> the portion of an agreed payment attributable to a copy supplied by the Dedicator or a service of the Dedicator, excluding any amount for permission to use the Work; or

**残る問題**　一括請求の按分根拠を要する。無償提供を義務づける文にしない。

比較対象 EVID17-0004　料金を取る人が交代しない場合でも、一つの請求額を目的別に分ける規則を置く。

Issue　｜　PR　｜　差分　｜　[§5.4　364–366行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L364-L366)　｜　[関連する開示 §2・28](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L151)　｜　[OSD1　有償・無償の再配布](https://opensource.org/osd)

### 0014　§5.3　失効を示唆する第三者への指図も約束に含める

本人自身は方式違反を主張しなくても、販売店に同じ主張を行わせ得る。

裏から指図する場合を本人の約束に含める。他の人の独立の見解表明は残す。

**現行**

> The Dedicator covenants not to assert that, for want of consideration or formality, this Dedication is revocable or ineffective.

**改稿案**

> The Dedicator covenants neither to assert nor to direct another person to assert that lack of consideration or formality makes this Dedication revocable or ineffective.

**残る問題**　指図の事実を誰が示せるかは残る。法令に従う情報提供とは区別が必要。

比較対象 RT27-0011　契約に基づく特許の援助とは別に、方式の欠如を理由とする失効主張の指図を扱う。

Issue　｜　PR　｜　差分　｜　[§5.3　347–349行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L347-L349)　｜　[関連する開示 §3・6](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L168)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0015　§8.2　協力が法で強制された場合だけを括り直す

第(c)号の途中の挿入句が、献呈者自身の自発的な権利行使をも免責するように読める。

本人による主張とそれ以外の援助を別の文に分け、法による強制は後者だけに置く。

**現行**

> liability for asserting a claim or exercising a right, or, other than as the law requires, authorising or assisting another person to do either, in breach of Section 2.5, 5.1, 5.2, 5.3, or 5.6, or for a breach of a covenant in Section 3.1, 5.1, or 7.5.

**改稿案**

> liability for asserting a claim or exercising a right in breach of Section 2.5, 5.1, 5.2, 5.3 or 5.6. Nor does Section 8.2 limit liability for authorising or assisting another to do either in breach of those Sections, except to the extent the law requires that authorisation or assistance. Liability for breach of a covenant in Section 3.1, 5.1 or 7.5 is also outside this limit.

**残る問題**　法が手続に関与させた場合の射程が変わり得る。別の不履行まで責任が無制限になる読みを避ける。

比較対象 RT27-0037　違反の類型を追加せず、法が強いる授権・援助だけを責任制限の例外から差し引く。

Issue　｜　PR　｜　差分　｜　[§8.2　501–504行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L501-L504)　｜　[関連する開示 §2・20](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L140)　｜　[N4　文意と構文を明確にできるか](https://opensource.org/licenses/review-process)

### 0016　§9.2　条項の一部だけが直せない時に残る範囲を決める

代名詞が節全体を指すと、独立して効力を持てる別の許諾まで切り落とし得る。

修正できない最小の独立部分をその地域だけで除く順序にする。

**現行**

> If it cannot be reformed, it is treated as severed there only. The rest remains fully effective everywhere.

**改稿案**

> If reformation fails, sever there only the smallest independently severable provision that must be removed. The remainder stays effective everywhere.

**残る問題**　各地の裁判所に分離を強制できるとは限らない。目的の維持が可能かが残る。

比較対象 RT27-0025　独立して効く付与を確認する前に、修正不能な部分をどの単位で除くか決める。

Issue　｜　PR　｜　差分　｜　[§9.2　523–524行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L523-L524)　｜　[N3　解釈の違いで適用結果が動くか](https://opensource.org/licenses/review-process)

### 0017　§9.3　翻訳の食い違いを版ごとに解消する

後年の英語版を見て旧版の翻訳を上書きすると、改訂で権利の範囲まで変えられたように見える。

優先する英語本文を当該適用版に限定する。後継版への自動更新を防ぐ。

**現行**

> This English text prevails over translations.

**改稿案**

> For each application, the English text of the version applied prevails over translations of that version. A later version does not replace it.

**残る問題**　どの通知が有効か自体をこの条で決めない。外国語での取引に関する強行法は残る。

比較対象 RT27-0040　翻訳資料を頒布できる範囲から離れ、優先させる英語版の時点を固定する。

Issue　｜　PR　｜　差分　｜　[§9.3　526–527行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L526-L527)　｜　[関連する開示 §3・10](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L176)　｜　[N4　文意と構文を明確にできるか](https://opensource.org/licenses/review-process)

### 0018　§10.6　管理者の地位が重ねて譲渡された場合の順序を定める

最後の譲受人という文のままでは、既に地位を手放した人からの二度目の譲渡に頼る余地がある。

現在の保有者だけが次に移せることを明示し、有効な移転が連続している限りで特定する。

**現行**

> "The Steward" means the person who first published this text under its name and identifier or, following assignment, the role's last assignee from the role's holder.

**改稿案**

> "The Steward" initially means the person who first published this text under its name and identifier. On each valid assignment by the current Steward, the assignee replaces the assignor as the Steward.

**残る問題**　有効な譲渡の証明がないと後継者が不明な問題は残る。原著者の許諾主体は変えない。

比較対象 RT27-0041　文書の利用権の存続から離れ、次の管理者を有効に指定できる人を絞る。

Issue　｜　PR　｜　差分　｜　[§10.6　632–634行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L632-L634)　｜　[関連する開示 §2・17](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md#L134)　｜　[N1　他の提供者も同じ条件で使えるか](https://opensource.org/licenses/review-process)

### 0019　§10.3　共同で適用する人の相互承認を不要にする

文書の作者への連絡が不要でも、別の提供者の許しまで必要と読まれると再使用を妨げる。

別の献呈者がその立場だけで拒否できないことを明示する。共同権利者として必要な別の同意は残す。

**現行**

> without permission from or notice to the authors of this Dedication.

**改稿案**

> without permission from or notice to its authors. No other Dedicator has a veto merely by being a Dedicator. This Section does not supply anyone else's authority.

**残る問題**　共同権利の処分に必要な同意まで免除する文にしない。本人の授権と権原の確認は要る。

比較対象 RT27-0018　複数の献呈者がそれぞれ適用するとき、他の献呈者に拒否権があるかを扱う。

Issue　｜　PR　｜　差分　｜　[§10.3　581–582行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L581-L582)　｜　[N1　他の提供者も同じ条件で使えるか](https://opensource.org/licenses/review-process)

### 0020　§1.12　法令の改訂と本文の自動更新を切り分ける

参照法の後継法を含む点が、この文書自身の改訂にも及ぶと誤解され得る。

動的な参照は法令に限ることを明記する。個別の適用時点を動かさない。

**現行**

> Laws include their amended and replacement versions.

**改稿案**

> A reference to a law includes its amendments and replacements. References to Sections in this Dedication do not incorporate amendments to those Sections in a later version.

**残る問題**　法改正で有効性や救済自体が変わる場合は残る。後の版を独立に適用する自由も残す。

比較対象 RT27-0041　管理者が交代しなくても起こる問題として、参照法令の更新と条番号の版を切り分ける。

Issue　｜　PR　｜　差分　｜　[§1.12　141–145行](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt#L141-L145)　｜　[N4　文意と構文を明確にできるか](https://opensource.org/licenses/review-process)
