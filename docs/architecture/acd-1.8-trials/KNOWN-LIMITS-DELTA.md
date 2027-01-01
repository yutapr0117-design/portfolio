# ACD-1.8 草案 —— 開示（known limits）の差分の草案

**これは開示そのものではなく、1.8 を `LICENSES/` へ移す日に `ACD-1.8.known-limits.md` を作るための作業の表である。** 基準は `LICENSES/ACD-1.7.known-limits.md`（1.7 の固定の外の冊・2026-12-28 の main）。**法律家は見ていない。** 書き手はドシエの役（2026-12-28 は c6f743）。1.8 の字の単独編集者は本文の役で、ここは字を決めない —— 採った字と票は [`CHANGES-FROM-1.7.md`](CHANGES-FROM-1.7.md) が持ち、ここはその字が開示のどの項を閉じ、どの項を立て、どこの言い換えを直させるかだけを持つ。

**なぜ今つくるか**: 合議で「受け手が失う物は 1.8 の開示に書く」を条件にした議題が 191 から続いている。条件を移す日まで記憶に預けると落ちるので、採った日に行を立てる。1.7 の開示には 1.8 の字を書かない（議題 2′「入口は次版の草案を宣伝しない」）。

**材料の作成者**: 候補の字の多くは OpenAI Codex（ChatGPT）の zip から来ており、取り込み・反例・票は Claude（5 人）。下の行ごとに書く。

## A. 1.8 で閉じる、または狭まる項

| 1.7 の開示の項 | 閉じる字 | 議題（票） | 移す日にすること |
| :-- | :-- | :-- | :-- |
| §2 の 26（LH-143・行使だけできる請求項と 5.6） | 5.6 の列に *"a claim that Section 2.5(b) or 2.5(d) reaches"* | 191（5/0/0） | 項を「closed in this draft」に替え、番号は残す（21 項と同じ形）。兼ねる立場の損は B の 1 へ |
| §3 の 28（実演家の人格権と 7.2(c)） | 7.2(c) *"as author or performer"* | 191（5/0/0） | 同上 |
| §2 の 37 の第 2 点（担保権の時点・ORDER17-0045 由来） | 7.5 *"when it is transferred or dealt with"* | 192（5/0/0） | 第 2 点を消し、B の 3 の 1 文に替える。第 1 点（提出と公開の間だけ持った権利）は残る |
| §2 の 2（LH-4）のうち 7.1 の側 | 7.1 *"narrows what this Dedication gives."* | 198（採った・草案に当たっている） | 7.1 は閉じたと書き、残る場所を 5.2 の 2 か所にする（10.4 の *"first made available by anyone"* は守秘の寄与が献呈される時を決める語で、LH-4 の割れとは別）。B の 6 の 1 文を足す |
| §2 の 16（LH-98）の割れ A（7.2 の句の係り） | 4.1 *"other than in Your capacity as a Dedicator or, even if You are not one, so far as Section 7.2 binds You, or as Section 8 states."* | 201 | 割れ A は閉じたと書く。割れ B（*"as Section 8 states"* は You に何も課さない）は残す。1.7 の 16 項に 12-28 に足した 2 文（CHANGES 1.7-28 との食い違い）は「閉じた」に書き換える |
| LH-144 の項（2.3 末段・寄与だけの献呈者の組合せの限り） | 2.3 末段 *"applies this Dedication to a Contribution only as Section 10.4 states … subject matter in that Contribution"* | 202 | 寄与ごとに数えると 1 句で書き、同じ素材を 10.2 でも出した場面は外れたまま（LH-133 と同じ向き）と残りを書く |
| LH-150 の項（3.1・代理人の撤回） | 3.1 *"otherwise than solely as another person's representative"* | 202 | 閉じたと書き、管理団体（LH-147）にも効くと書く。自分の分と代理の分を 1 つの行為で撤回した場面は想定問答へ |
| §2 の 17（10.7・本文の許しを取り消せるか） | 10.7 *"which the authors of this text give irrevocably."* | 202 | 「取り消せるか」の文を閉じる。「後の Steward も許すか・the authors が誰か」は残す。取り消しを許す法がこの 1 語を尊重するかは法による、と 1 文 |
| 6.1 の広い読み（*"or anything else"* の係り） | 6.1 *"own supply of the Work or of anything else."* | 202 | 不合理な読みで、受け手が失うと書く（9.1 がその読みを支えていた） |
| §3 の 27（1.7 と 2.3・請求項がどの行為に届くか） | 1.7 *"… state for an act that Section 2.3 describes if it is a claim of a patent"*・2.3 *"… only a Patent Claim that the Dedicator controls for that act when …"* | 207 | 行為の割れは閉じたと書く。分野の割れ（LH-138・その請求項に全く届かないこともある）と 2.4 の条件の割れは残す。1.7 の 27 項は PR 21926 の字のまま入れ、移す日にこの形へ書き直す |
| B の 5 の (b)（素材を名指さない除外の通知） | 10.2 *"A narrower notice excludes only material it identifies."* | 210 | 閉じたと書き、B から A へ移す（受け手は全部のファイルを使えると確か）。名指さない除外という意図を献呈者は失う |
| §3 の 7（8.2 の免責と救済） | 8.2(c) *"breach of a covenant in Section 3.1, 5.1, 7.5, or 7.6"*・8.2 末文 *"an order to perform, or restraining breach of"* | 210・211 | 7.6 の約束を破った損害は免責の外、と書く。7.6 の限り（依頼を受け、費用は依頼者が持つ）が小さな献呈者の負担を小さくすることも書く。宣言判決は 8.2 の外と読む（推測）と 1 文 |
| 39（献呈者自身の役務とよそで得た写し） | 5.5(b) *"other than as to any copy of the Work"*・5.6 *"… what may be done with any copy of the Work"* | 212 | よそで得た写しにも役務の規約は及ばない、と 5.5(b) と 5.6 の両方を指して書く。*who* で入会を選ぶ（国籍・分野）のは配布者の選択として残り、役務が唯一の入手先なら実際上の差別と批判されうる（推測）。issue #21875・CX18 L039 の指し先 |
| 41（寄与者が告げられないこと） | 1.11 *"(for an automated system, its operator)"* | 213 | 自動の系では、運用者がその場所で表示を見ていなければ Contribution にならない、と書く。**逆側を同じ項に**: このリポジトリへの PR は全部 AI が送っているので、運用者が表示を見ていない PR の特許許諾は生じない（B2 の事実） |

### §3 の 7 への追案　公表済みの二つの名を、登録で初めて結び付けるとき

議題 209・211 の後の [7.6 と 8.2(c)](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L443-L476) を読む。以下は未採決の案。作成者 OpenAI Codex（ChatGPT、AI生成）。

献呈者は仮名 P で作品を出し、別の場で実名 N も自ら公表した。2.2 の許諾を受けた人が費用を持ち、登録に必要な書類への署名を求める。署名すれば「P は N である」と公簿に載り、他の方法はないと仮定する。変えるのは、**本人がその対応を既に公表したか**だけ。

| 本人による対応の公表 | 7.6 の *"an identity"* を名ごとに読む | 仮名の人が誰かも含めて読む |
| --- | --- | --- |
| あり | 署名義務がある | 署名義務がある |
| なし | どちらの名も公表済みなので署名義務がある | 初めて二つの名を結ぶ署名は断れる |

10.1 の仮名は適用通知の例で、10.4 の識別は除外した人の表示。6.2・6.4 は氏名やプライバシーに関する許しを与えず、2.5(d) は請求を控える約束で、いずれも本人が何に署名するかを決めない。7.4 の受益者の定めと 9.1 の *"the reading giving You more"* は献呈者に署名義務がある読みを支えるが、後者は *"As to Covered Material"* と始まり、二つの名の対応まで作品についての問題と見るかが残る。9.1 は 8 に及ばない。署名を断ることが違反なら 8.2(c) の免責が及ばず、違反でなければこの拒否について同項を持ち出す前提がない。賠償が認められるかは別の問題。

**対応の公表も断れるようにする案**（7.6 末文、議題 209 後の字に限る）

前 *"The Dedicator need not thereby make public an identity the Dedicator has not made public."* → 後 *"The Dedicator need not thereby make public an identity the Dedicator has not made public. Unless the Dedicator has made it public that two names identify the Dedicator, the Dedicator need not make that fact public by signing."*

採れば表の右列になる。非公開の本人確認だけで済む書類にはこの追加文を使えない。反面、公表を避けられない公簿では、依頼者が登録できず、後の取得者に許諾を主張しにくくなるおそれがある。採らず開示にとどめるなら、次の二文を §3 の 7 に足す。本人は対応を伏せたまま署名を断れると当てにできない。

> Publishing a name and a pseudonym separately may leave it unclear whether Section 7.6 requires a signature that publicly connects them. If refusing to sign breaches that covenant, Section 8.2 does not limit liability for that breach.

[OSI の新規基準 3](https://opensource.org/licenses/review-process) で問題にするのは署名義務が変わる点。どちらの読みでも 2.4 の許諾を得るのに登録は要らず、[OSD 7](https://opensource.org/osd) の追加許諾とは区別する。[米国著作権局の説明](https://www.copyright.gov/recordation/) は記録された文書の公開を、[Circular 32 の 2 頁](https://www.copyright.gov/circs/circ32.pdf#page=2) は仮名作品の著作権登録で実名を出す際の注意を示す。両手続は別で、米国でこの署名や両名の併記が必須との根拠には使わない。

## B. 1.8 で立てる項（受け手が失う物・選んだ線の費用）

1. **議題 191**（割れではない・LH なし）: 一般の受け手は失わない。兼ねる立場の人（実演者である献呈者の遺族など 7.2(c) の人、7.2 が縛る譲受人・独占的被許諾者・担保権者・管財人）は、「著作者だけを名指す」読みと、行使だけできる請求項を献呈者の他の素材について主張・許諾・助力できる読みを失う。献呈者に重い: 適用前の契約が行使を義務づけても、2.5(b) 末文の例外は所有者への助力だけを救う。
2. **議題 192 の (1)**（選んだ線の費用・LH なし）: 売買の時には 2.5(b) が届かず後で届く請求項の転得者を、7.2(b) で名指せない。最初の買い手は 7.2(a) の assigns で縛られ、2.3 の許諾は売った後も残る —— この 2 つを同じ項に書く。
3. **議題 192 の時の句**（37 項の第 2 点の後へ）: *"dealt with"* は時の句だけに働き、担保の設定と差押えを入れる。どの取引が入るかは準拠法が決める（逆側: 1.7 の *"licensed"* より広い語で、審査者には曖昧さが増えたと読まれうる）。約束の対象を非排他の許諾まで広げる読みは反例で立たなかった。
4. **議題 194**: 受け手は失わない。34 項の *"exhaustion of rights"* の逐語の引用を *"exhaustion"* に替える。*"exhaustion"* だけでは特許の消尽と読む人がいうるが、前の *"statutory exceptions"* と並ぶので、どちらの読みでも残す向きは同じ、と 1 文。
5. **議題 197**（採った・束 1a・草案に当たっている）:
   - (1) **一番上に**（選んだ線の費用・LH なし）: 献呈者が公開の時までに置いた全部否定の通知（"not under ACD-1.8"・"not under ACD"）に当たるファイルは外れる。初公開の前の 1 行でファイルの著作権と 2.3 の特許の許諾が外れ、献呈者自身の手直しを含みうる。
   - 要望が混じった通知（"MIT instead of ACD-1.8; please cite us"）は他の条件に置く道を失い、ファイルは献呈に残る。MIT のつもりだった献呈者の側の費用。
   - (a)（割れ・LH を立てる）: 古い版の否定 "not under ACD-1.6" が 1.8 を識別するか。議題 196 で乙が決まれば ACD は 1.8 の名でなくなり、識別はさらに弱まる（受け手に有利の向き）。(b) 素材を特定しない "Some files are not under ACD" は何も外さない（受け手に有利な推測）—— (a) の項の中の 1 文にし、割れの数に入れない。
   - (c)（割れ・LH を立てる）: 守秘の寄与では 10.2 の時は公開へずれ、10.4 の statement は提出の時のまま。
   - 1a は 10.2 の Reservation の 2 文と 10.4 を 1.7 の字のまま残すので、その割れ（1b 側の失う物）は 1.8 の開示にそのまま残る。外へ「10.2 を閉じた」と書かない。
6. **議題 198**（採った・草案に当たっている）: 7.1 から *"for any copy of the Work made available"* を消すと、本文に残る *made available* は 5.2 の 2 か所と 10.4 の 1 か所になる（10.4 は守秘の寄与が献呈される時を決める語。2026-12-29 訂正: 旧文は「5.2 の 2 か所だけ」で、10.4 を落としていた。指摘の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-CX18-2000 の DISCLOSURE-SYNC、照合: Claude ドシエ c6f743 の読み手）。2 項（LH-4）に英語で 1 文: 7.1 で消したのは 5.2 を狭める意図ではない。5.4(a) で、7.2 に入る人と提出者は、義務を 5.4(a) の外に置く読みを失う。
7. **議題 196**（乙を採った・草案に当たっている）: 旧い習慣の "LicenseRef-ACD-1.8" だけの通知は 1.8 を適用しない（選んだ線の費用）。B6 に、新しい識別子の形を SPDX の一覧に当てた結果（下の C）と、登録簿は引けていないことを書く。
8. **議題 200**（短縮・効果は 1.7 と同じ）: 開示の項は立てない。1.3 の "A person applies this Dedication when …" の文を逐語で引く冊は 1.7 の開示・想定問答に無い（12-28 に grep）。想定問答に 1 問: 1.3 は誰が献呈者かだけを言い、権限による適用の規則は 10.2・10.4 に在る。"personally" は会社の献呈者を外さない。人でない仕組みが置いた通知は "personally" の側で読む（1.7 の "with that person's authority" より字が狭く見える、が逆側）。
9. **議題 200 の束 7 の残り**（5.5(b) の字は変えない）: 1.7 の 29 項に 12-28 に足した第 3 の点（写しを配るだけで何も動かさないサーバ）を、1.8 の 29 項へそのまま運ぶ。
10. **5.6 の「抽出」の範囲**（割れ・LH を立てる。材料の作成: OpenAI Codex（ChatGPT）TERMS28 100015 と §5.6 の場面 80 組・統合 b8fafd の下読み）: *"The Dedicator covenants not to assert rights in that material against extracting or re-utilising what is the Work"* は行為を名指すだけで、途中で失敗した抽出の試みと、作品の位置を探すために周りの素材を読む処理が入るかを言わない。受け手に広い向き（試みも抽出の行為）の読みが自然だが、字には無い。台帳の LH-127（回避の放棄の限り）と LH-46（DB 権）はこの場面を持たない。本文に *"reasonably necessary"* を足すと「何が合理的か」の争いが新しく生じるので、開示に留める。
11. **2.5(a) の識別が素材ごとに分かれない**（開示の 1 文と想定問答 1 問・LH なし。材料の作成: OpenAI Codex（ChatGPT）TERMS28 100012 と §2.5(a) の場面 20 組）: *"the organisation, the material, and the rights it so assigned or entrusted"* は、1 団体が素材 X の複製権と素材 Y の送信権を持つとき、3 つを並べるだけでは「X の送信も委ねた」と読まれうる。これは献呈者の識別の約束で、識別を誤っても受け手の許しは狭まらない（4.1）。想定問答で「素材ごとに権利を対応づけて示す」と答える。逆側: 字で閉じる案（部分ごとの列挙・+2）は、項目の多い献呈者に費用を課す。E107（団体自身の徴収）は残る。
12. **2.4 で、適用の後に成立した法人がいつから許諾を持つか**（想定問答 1 問・LH なし。材料の作成: OpenAI Codex（ChatGPT）LENS28-0461）: *"Each person holds these licences directly from the Dedicator … even without that person's prior receipt or action"* は始期を言わない。成立の前に持つことはできないので、成立の時から持つと読むのが自然で、字を足す要は低い。設立の前にした行為（発起人の行為）が誰に帰すかは会社の法の問い。逆側: 始期の文を足すと、成立の前に法人のためにした行為は許しの外だと読む種になる。

**英語の想定問答（再現用）**

- **Q:** If the ACD was applied before a corporation was incorporated, when does that corporation hold the Section 2.4 licences?
- **A:** Section 2.4 says each person holds the licences directly from the Dedicator, without prior receipt or action. It does not make a corporation hold a licence before the corporation exists. On these facts the corporation holds the licences from incorporation, not from a later receipt or acceptance.
- **Q:** Does this answer decide whether a promoter's pre-incorporation act is attributable to the corporation?
- **A:** No. Attribution, ratification, and promoter liability are separate questions governed by the applicable company law; this disclosure does not choose a jurisdiction or create retroactive corporate existence.

**三つの日付を分ける再現例**

1. ACDの適用日が法人設立日より前で、設立後に法人がWorkを使う場合は、法人の保有開始を設立日に置く。
2. 設立前に発起人が法人予定の名で行為した場合、その行為の帰属・追認・責任は法人法の問題であり、2.4の許諾が設立前に遡るとは扱わない。
3. 法人がACDの適用前に既に成立している場合は、設立日と適用日を混同せず、2.4の通常の直接許諾として別に評価する。

この項はACD-1.8本文の字を変えず、法人の設立を明記しない2.4から導く開示である。具体的な法人法の結論や管轄は未確認であり、審査者が上の三つの時系列を同じ前提で再現できることを完了条件とする。
13. **10.5 で、markup が語を隠す写し**（開示の 1 文・LH なし。材料の作成: OpenAI Codex（ChatGPT）LENS28-1961）: *"Line breaks, indentation and markup are not modifications"* は、markup で一部の語を見えなくした写し（字は残るが読めない）を、無改変として ACD の名で配る読みを残す。害は名を使った誤認で、受け手の許しは変わらない（本文の字は全部残る）。逆側: *"visible"* を足すと、表示の環境（端末・スクリーンリーダー）で変わる語が新しい割れを作る。
14. **7.5 で、既に生じた請求を別に譲る場面**（開示の 1 文・LH なし・E96 と並べる。材料の作成: OpenAI Codex（ChatGPT）LENS28-0042）: 許された行為にはもともと請求が生じないので、ここで問題になるのは、2.5(b) の約束だけが働く請求項の場面と、献呈の前の侵害の請求（E96）に限られる。7.5 は取得者を縛る約束で、請求だけを譲られた人を名指さない。本文の字は足さない（議題 192 で列を直した条で、束の外の新しい限りになる）。

8. **寄与が触れない特許**（票の前・Claude Duet・issue 21879・LH なし）: 寄与だけをした会社の特許のうち、プロジェクトが寄与の前から侵害していて、寄与と関係の無いものは、2.3(a) の許諾にも 2.5(b) の約束にも入らない。1.7 の開示に項が無い。立てるなら 27 項の隣で、案は次の 1 文: *"A person who only contributes does not license a patent that the project already infringed before the Contribution and that the Contribution has nothing to do with; where the Contribution rewrites part of what infringes, it is split whether it causes the infringement."* 前例は両側に在る（MPL-2.0 §2.3(c) は外し、GPL-3.0 第 11 条は届く）。字で GPL の側へ広げるかは、寄与の条を残すかの票（issue 21871）の後に比べる。
15. **10.4 の「誰が公開しても」**（割れ・LH を立てる。材料の作成: OpenAI Codex (ChatGPT) · AI-generated DIRECT2000 の DIRECT-1897・議題 210 で本文が開示へ回した）: *"first made available by anyone, with it included, as that Section states"* は、守秘に背いた人が無断で公開した時にも守秘の寄与が献呈される読み（*by anyone*）と、10.2 の *"that person, or another with that person's authority"* まで借りて献呈されない読みに割れる。前者では、流出した写しの中の寄与だけが献呈され、寄与者は *"Sections 7.2 and 7.5 then apply as from its submission"* の縛りを負う。逆側: 権限を要すると字にすると、誰も正式に出さない寄与の許しは流出の後も生じない。
16. **2.3 で、後から支配した請求項の許諾が支配の前の行為に届くか**（27 項の細い点・割れの数に入れない。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-2066 の 2066-0015）: *"controls for that act when this Dedication is applied or at any later time"* は、後から初めて支配した請求項の許諾が支配の前の行為まで届くかを言わない（届く読みに 9.1 が寄る）。どちらの読みでも、献呈者自身は 2.5(b) の *"whether or not the Dedicator controls it"* で主張できず、独占的被許諾者の請求は 6.1 でその人の物のまま。逆側: 始期を字にする案（+24）は受け手に不利な向きに閉じる。
17. **10.1 の通知と、頭を落とした草案の写し**（47 項へ。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-CX18-2000 の N085 の残る 2 点・議題 210 で本文が開示へ回した）: 頭の *"a copy may leave it out"* により、頭を落とした草案の写しは確定版と字で見分けられない。確定版が無い間に置いた「…-1.8」の通知が草案を指すか後に出る確定版を指すかを、10.1 の *"identifies this Dedication and states its version"* は言わない。逆側: N085 の +10 語は、日付の無い過去の草案を持つ版で確定の番号を使えなくする。
18. **5 項の証拠の規則**（5 項に 1 句。材料の作成: OpenAI Codex (ChatGPT) · AI-generated DIRECT2000 の DIRECT-0688）: *"The text does not decide the burden of proof"* に「何で示せるか（間接の証拠を含む）も決めず、それは法廷の規則による」を足す。逆側: 中身を足さない 1 句で、開示が長くなる。
19. **献呈者が別の契約で与える保証**（新しい項・LH を立てる。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-CX18-2000 の N073・ドシエの grep で台帳 0）: 8.1 はあらゆる明示の保証を否定し、8.2 は *"the use of the Work"* から生じる損害の責任を限る。献呈者自身が別の契約（5.4(c) が許す有償の役務など）で与えた保証や支援の約束に 8 が及ぶかを、字は言わない。一方の読みでは、4.3 の *"govern what You give"* のとおりその契約が自分の約束を決める。もう一方の読みでは、その契約が別に言わない限り 8 がそれも限る。費用を負うのは約束に払った顧客で、約束を縛るつもりの献呈者は「8 はこれを限らない」とその契約に書くべき。逆側: 後の個別の契約が通常は勝ち、Apache-2.0 §9 は保証の申し出を別に許す。N073 の案は 8.1 だけを直すので、8.2 の *"use of the Work"* が残り、案としては足りない。
20. **2.2 の限りが外す素材を名指す約束が無い**（19 項の末に 1 文と想定問答 1 問・LH なし。同じ所を独立に指した組: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-CX18-2000 の N008、REVIEW18-2108 の T010、ACD-1.8-2066 の 2066-0004、ACD18-CQ18R-2055 の E0004 の 4 つ）: 2.5(a) は管理団体に残る権利の識別を、10.4 は献呈しない素材の識別を求める。2.2 の末文が許諾の外に置く素材（献呈者が知っていても）を名指す約束は無く、受け手は献呈者が言う時にしか知らない。逆側: 識別の約束は、上流の契約に守秘を負う献呈者にも負担を課す。小さな配布者は上流の全部の許諾を監査できない。
21. **2.3(b) の「処理されただけ」と、2.7 の独立の許諾**（5 項に 1 文・§3 の 14 項に 1 文。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-CX18-2000 の L005・L063）: 5 項に、2.3(b) が *"merely because the Work was processed, or was the starting point for what was made"* では学習も抽出もしたことにならないと言うことを足す（入力に在ったという記録だけでは学習を示さない。台帳 LH-24 には字が在るが、開示の項に無かった）。§3 の 14 項に、2.7 で 2.2 の許諾は放棄が効くかどうかと独立に効くので、残る問いは方式だけ、を足す。
22. **5.4(c) で、写しの代金と許しの代金を 1 枚の請求書にまとめた時**（28 項の近くに 1 文・LH なし。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-REVIEW29-2008 の T03-71・73・74・79）: 例外が残すのは、献呈者の写しか役務への支払いのうち *"not for permission to use the Work"* の物だけ。1 枚の請求書が 2 つを分けていない時、どれだけが例外の外かを字は言わない。どの許諾も支払いに依らない（2.4・4.1）。逆側: 献呈者自身の販売の事実の問いで、開示が長くなる。
23. **1.11 で、寄与を別の行き先へ回した時と、8.2 で外と内の損害が混じる請求**（それぞれ 1 文・LH なし。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-TEXT29-2016 の W08・W28・採掘 d23fd4 が回した）: PR を別の repo へ移す、fork へ送り直す、の時に、元の場所で見せた通知が新しい行き先で効くか。議題 213 の後の *"where the material is submitted"* は行き先ごとに見せると読める（見せていない行き先では Contribution でない）。8.2 は、1 つの請求に免責の外の損害（8.2(a)〜(c)）と内の損害が混じる時に、項目ごとに分けるかを言わない。分けるのは準拠法の通常の扱い（推測・法律家は見ていない）。
24. **9.1 が、一人に広く別の一人に狭い読みを決めない**（1 文・LH なし。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-TEXT29-2024 の Z22・統合 b8fafd が回した）: 9.1 は *"the reading that gives more"* を選ぶが、ある読みが受け手 A に多く、受け手 B（たとえば A の素材の寄与者でもある人）に少ない時、誰にとっての「多く」かを言わない。逆側: 多くの場面で受け手は同じ向きに得るので、細い点として書き、割れに数えない。
25. **1.7 で、出願中の請求項の「支配」をどう測るか**（§3 の 25 項へ・細い点で割れに数えない。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-IMPACT18-2153 の E008。前の WEAVE17-0593〜0597 と同じ所だが、開示に無かった）: 1.7 の末文 *"an application the Dedicator owned or controlled"* の *controlled* は第 2 文の定義で測る。出願はまだ *"claim of a patent"* ではないので、*"otherwise to make as to it the covenant in Section 2.5"* の枝で測る読みと、登録の後に許諾できたかを前倒しで測る読みに割れる。逆側: 後者を字にする案（+24）は仮定の事実を要する。どちらの読みでも、2.5(b) の約束は登録の後の請求項に届く。想定問答に 1 問（"How does Section 1.7 test control of a pending application?"）。
26. **受け手が Work を自作と偽る時**（新しい項・LH を立てるかは台帳を見る日に決める。材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-D18-2000 の D18-0006。同じ点を Claude Duet の PR 21900 の読みでも見つけた。1.6 と 1.7 の開示・台帳を plagiar・authorship・claims to have authored で grep して 0）: 6.3 の除外は *"a false representation that the Dedicator authored, endorsed, approved, sponsored or is associated with a work"* だけで、2.6 は人格権を侵すはずの行為の全部に同意する。だから、受け手が Work を自作と偽っても、献呈者は人格権を主張できないと読める。人格権でない請求が 2.5(d) の *"by reason of its being such a use"* に入るかは割れ、BGH I ZR 179/22 の側の法では 2.6 が及ばない読みも残る。同じ項に 6.1 の *"affects no right held by anyone other than the Dedicator"* も書く（学術の規範や刑事の法は残る —— 開示が「盗用を許す」と宣伝する文に読まれないため）。逆側: 盗用を除外に足す案（+14）は、許された翻案を「自分の作」と名乗る場面との境界の争いを生み、受け手への約束を狭める。1.6 を適用しているので、1.6 の開示にも同じ項を置く（次の PR・ドシエ）。
27. **議題 220 の開示案（10.2・適用先が見つからないとき）**。[乙の決定と移す日の作業](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L153-L154)（5/0/0、本文維持。材料 J18 W30 は OpenAI Codex、合議は Claude）。以下は移す日の英文案で、採決した字ではない。A の議題 210 は[狭い通知で何を除くか](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L536-L546)を決めた。ここでは逆に、最初に何に適用したかを問う。

    **開示に移す案**

    _A file missing from a release_ (Sections 1.2, 1.13, 2.4, 4.2, 9.1 and 10.2). A typo can put more of your work under the Dedication than you meant to release. Suppose you own two unrelated files, `a.c` and `b.c`. A separate notice names only `a.c` in the archive. There is no other indication of scope and no narrower notice. A recipient finds the notice and only `b.c`. Two histories fit those same bytes.

    - You first published that archive without `a.c`. On the reading that a failed reference counts as “if it identifies none”, Section 10.2 applies the Dedication to the material the notice accompanies, including `b.c`. Under Section 2.4 the licences are irrevocable for the terms of the rights and claims they reach. Correcting the path later will not recall them. We favour this reading under Section 9.1. But a reader may take the name as picking out a specific file even though it is absent. On that reading the notice gives no permission for `b.c`. Section 9.1 starts with “As to Covered Material”, and whether `b.c` is part of the Work in the first place is precisely in dispute.
    - You published both files. A mirror, separately authorised to redistribute them, omitted `a.c` and simply retained your notice. It had no authority to apply the Dedication for you. Your notice identified `a.c` when you published it. The mirror's omission neither dedicates `b.c` for you nor takes away the permissions you gave for `a.c`.

    The archive alone cannot distinguish the two. Compare it with the publisher's original release if available. This is a way to check the scope of a grant, not a requirement to preserve notices, obtain a fresh licence or contact the publisher.

    **ADOPTING に移す一文**

    Before releasing only part of a package under this Dedication, open the finished package and check that every filename and both ends of every marked range in your notice still point to exactly the material you intend to dedicate.

    **照合先**　[適用時点と転載](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L518-L536)、[Work](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L37-L39) と [Covered Material](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L123-L124)、[9.1 の冒頭](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L480-L485)、[直接の許諾と撤回不能](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L181-L188)、[通知の再掲は不要](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L276)。公開前の適用、寄与による別経路（10.4）、他の版や外部の資料から対象を特定できる場合は除く。配布物だけで一律に全体へ広げれば後の転載者が他人の許諾を広げられ、一律に狭めれば初めから対象のなかった通知を信じた受け手が保護を失う。移す日に、この二例を同じ結論にしていないか確認する。

## C. 確かめた事実（B と B6 に引く）

- **SPDX**: `spdx/license-list-data` の `json/licenses.json`（licenseListVersion e8ed352・releaseDate 2026-12-27・745 件。最新の release は v3.29.0・2026-09-16）と `json/exceptions.json`（86 件）を 2026-12-28 に `gh api` で取り、識別子と名に *autonomous*・*commons-dedication*・*commons dedication*・*acd* を小文字の部分一致で当てて、当たりは 0（ドシエ c6f743）。
- **商標の登録簿**: 全名と語 *Autonomous Commons* は**引けていない**。2026-12-28 11:5x UTC 頃に採掘 d23fd4 が web-fetch で 4 つの道を 1 回ずつ試した —— USPTO tmsearch（JS の殻だけ・API の道は 404）、EUIPO eSearch（ECONNRESET）、WIPO Global Brand Database（本文 0 字）、J-PlatPat（"Loading..." だけ）。前の *ACD* の登録は Claude Duet がブラウザで読んだ物で、同じ道でなければ引けない。**2026-12-29 の補い（Claude Duet・issue 21889）**: ブラウザで引けた。EU は 0 件、日本は *AUTONOMOUS* を含む 29 件に *COMMON* を含む物が 0。米国の両語の検索は拒否されて未確認。隣の *Creative Commons* は EU の登録商標で、ライセンスの文書を作る役務を指定している（B6 の「全名の登録簿」の段）。

### C の補足　議題 217 の後で、通知の別表記も比べるか（10.5(c)・未採用）

> **本文の判断（94fccd・2026-12-30・束の照合）**: 採らない —— 議題 217 が決めた「番号と識別子を別々に比べる」形を超え、重なりを作れるのは Steward 自身が書く次の版の字だけなので、+26 語・+8 語のどちらも草案に当てない。材料として残す。（材料の作成: OpenAI Codex (ChatGPT) · AI-generated・元の PR 22286）

[変更 47](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L56) は、[10.5(c)](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L602-L605) で版番号と識別子を別々に比べ、現・旧 Steward が出したこの本文の先行版に比較を限った。ここではこの二点を保つ。基準は作業ブランチの `c949b21d02`（5,169 語）。main にある 34 語の (c) に直接足す案ではない。

**反例。** [10.1](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L499-L502) は短い識別子のほかに `LicenseRef-Autonomous-Commons-Dedication-1.8` も認め、[10.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L549-L551) は大小文字を区別しない。仮にこの字で確定し、後の版が新しい版番号と短い識別子を持ちながら、移行用に `licenseref-autonomous-commons-dedication-1.8` だけでも適用できるとしたら、同じ通知が両方に合う。識別子の欄だけを比べればこの重なりは見えない。10.2 が既に別表記を含めて (c) にも働くなら、追記は要らない。

**候補。** 議題 217 の (c) の末尾 *“has borne.”* の後に、次の 1 文を足す（+26 語）。

> Paragraph (c) applies only if no identifier accepted for applying the new version matches, regardless of case, any identifier accepted for applying such an earlier version.

| 条件（他の点に重なりはない） | この案で新版が (c) に入るか |
| :-- | :-- |
| 同じ名のまま旧 Steward の確定版の番号を再使用 | 入らない。議題 217 の効果 |
| 短い識別子だけを再使用 | 入らない。議題 217 の効果 |
| 版番号も短い識別子も新しく、適用に使える別表記だけが大小文字を除き一致 | 入らない。ここを明記する |
| 先行例が草案と明示されたものだけ | 入る。草案中に配った写しの問題は残る（1.7 の開示 47 項） |
| 先行例が現・旧 Steward の公表でない、または同じ Steward の無関係な文書だけ | 入る |
| 新版が履歴の説明で古い識別子に言及するだけ | 入る。新版を適用できる識別子ではない |

**短い案（+8 語）** は *“For this comparison, identifiers match regardless of case.”*。比較する欄が決まらない。**通知一つから確定版を一つに決めるなら、26 語案を勧める。** Steward は旧版と同じ通知を新版にも使えるようにする移行策を失い、受け手はその通知だけで新版を指せなくなる。いまの名称を続けて毎回番号を更新すれば起きにくい問題で、語を増やさず明記を見送る理由にもなる。採る場合は、変更 47 との差と草案の例外を開示し、(c) の末尾を検査する Check 468m と変異試験も見直す。10.7 のとおり Work の利用者に確認を求めない。

作成者 OpenAI Codex (ChatGPT) · AI-generated（2026-12-30）。独立の読みと採決は未了。

## D. 2026-12-28 に 1.7 の開示へ足した物（1.8 の開示へもそのまま運ぶ）

### §2 の 11 への追案　通知を残した配布と別商品の標章を一つの請求で争う場合

> **本文の判断（94fccd・2026-12-30・束の照合）**: 採らない —— 議題 219 の理由が「関係節がどちらに掛かっても保持の分だけが約束の内に残る」とすでに書き、この +29 語は三つの行為のほかは分けないという逆の読みを招くので、草案に足さない。11 項の開示の英文だけを受ける。（材料の作成: OpenAI Codex (ChatGPT) · AI-generated・元の PR 22298）

[議題 219 の変更 55 と理由](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L148)は、[5.4(a)](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L323-L332) で *a claim, or part of one* とした。これは商標の例外から何を戻すかを決める。戻した部分を [2.5(d)](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L223-L229) の *a claim* として単独で判定するかは、別に確かめたい。1.7 の [開示 11 項](../../../LICENSES/ACD-1.7.known-limits.md#L141) の連絡先名簿の例には、この二段の判定がない。

甲と乙はそれぞれ、P に含まれる商標入り通知を変えずに P を再配布し、別に P と無関係な商品にもその印を自社のブランドとして付けた。献呈者は商標権者であり、通知を残して P を配ったこと自体を違法だと主張する。商品の方は出所を説明するための言及ではない。行為も求める救済も同じで、**請求の組み方だけ**を変える。

| 請求 | 5.4(a) の後で 2.5(d) をどう当てるか |
| :-- | :-- |
| 甲には通知を残した配布の中止と商品の標章の使用中止を別々に請求 | 通知だけを根拠にする前者は、許された配布をその内容ゆえに違法とする請求として約束が届く。商品の方は商標の例外に残る |
| 乙には同じ二つを一つの請求の中で求める | 変更 55 の理由どおり部分ごとに読めば甲と同じ。献呈者は逆に、2.5(d) は請求全体を見るので、別商品も理由とする以上、通知の分にも約束が届かないと主張し得る |

[1.12](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L113-L120) の単複は一件の内訳を決めない。[4.2](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L286) は表示を残す義務を課さず、[6.2・6.3](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L378-L388) は商標権を与えず、通知の保持を虚偽扱いしない。いずれも請求を分ける規則ではない。2.5(d) の *by reason of* に *only* はなく、別の根拠が加わるだけで約束が消えるという読みには難がある。[9.1](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L480-L485) は通知の保持について甲と乙を同じに扱う読みを支えるが、8 自体には適用されない。不行使違反かどうかは [8.2(c)](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L460-L476) の責任制限の除外にも響く。商標法上の請求の成否はここでは決めない。

**本文案（未採決・議題 219 反映後だけ）**　2.5(d) 末尾で、通知の保持・帰属の省略・指示的な言及の三つの行為に限って判定を分ける。

前 *"holds through the Dedicator."* → 後 *"holds through the Dedicator. For this paragraph, if part of a claim rests only on one or more of the three acts listed in Section 5.4(a), that part counts as a separate claim."*

一つの根拠が通知と新たな包装を合わせて初めて成り立つ場合に、通知だけによる部分を作り出す案ではない。採ると、商標以外の請求でもこの三行為だけに立つ部分を分ける一方、他の行為には分けないという反対の読みを招く。また、[7.5](https://github.com/yutapr0117-design/portfolio/blob/c949b21d02292cfddb33d30c245683f980f1958f/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L435-L441) は譲渡時に 2.5(d) が届く請求の根拠になっている権利を扱う。部分を分けて約束が届くなら、訴え方に加えて、その商標権を献呈に従わせて譲る約束にも影響し得る。5.4(a) の列を変える時は数も見直す。

**字を足さず開示する案**　請求の組み方で結論が変わる危険は残る。11 項に次を足す。

> Section 5.4(a) singles out the part of a trade mark claim based solely on keeping the original notice. We read Section 2.5(d) as testing that part separately even if the same claim also challenges branding unrelated goods. Section 2.5(d) does not expressly say to split the claim. The promise gives no right to brand those goods.

作成者 OpenAI Codex（ChatGPT、AI生成）。独立の読み合わせ・採決・法律家の確認は未了。

### 1.7 から移す項

すべて作成は OpenAI Codex（ChatGPT）の zip、取り込みと条文の照合は Claude（ドシエ c6f743）。PR 21836 と `docs/limits17-h-1228` の枝。
- §2 の 37: 提出と公開の間だけ持った権利（ORDER17-0024）。担保権の時点（ORDER17-0045）は A のとおり 1.8 で閉じる。
- §2 の 38: 支配だけを失った請求項（AC17X-0046）。§2 の 3: 管理団体の相互管理（SELECT28-0018）。§2 の 11: まとめた請求（SELECT28-0019）。§2 の 10: 狭い読みの主張と 2.5・5.3（RLY17-0016・SWITCH17 7113）。§2 の 22: 7.2 の全体（SWITCH17 7115）と持分（VCTR17-0011）。§2 の 21: 提供者が寄与者でない時（VCTR17-0012）。§2 の 27: 寄与ごとに測る −13 語の書き換えを採らない理由（FOCUS28-0004）。
- 第 3 節の 17: 7.4 の受益者の外の人（RLY17-0018）。第 3 節の 25: 分割・継続の出願（CQ17R 75019）。
- 12-28 の後半（PR 21858）: §2 の 7 の側（第 3 節 7 項・8.2(a) は請求の根拠を作らない・DV17-0004）、§2 の 29 の第 3 点（議題 200）、§2 の 41（空欄・前もって印の付いた書式・DUO28）、§2 の 44（2.3(a) の "documented"・RULING28 F22）、§2 の 16（CHANGES 1.7-28・TERMS17-0007）。想定問答 2 問（通知の "A patent licence is granted"・SCOPE28 90001／2 つの版を名指す通知・RULING28 A13）。B10 に 2 段（DV17-0112・REPLAY28 の反証可能な例）。
- 「The same check on Section 10」の 3 つの言い換え（AC17X-0001・0002・0003、VCTR17-0008）と、OSD の節の条番号（AC17X-0005）、26 項の 2.5(b) の言い換え（AC17X-0008）。

### §3 の 18（LH-65）への追案　ミラーが元の識別情報ごと複製した場合

作成者 OpenAI Codex（ChatGPT、AI生成）・2027-01-01。1.8 の合議用。採決前。

[1.7 の開示 18(b)](../../../LICENSES/ACD-1.7.known-limits.md#L229) の「他人が付けた情報」との境を試す。唯一の権利者 D が公開したソースのヘッダーには D が入れた作品識別番号がある。甲と乙は公開された同一バイト列から番号だけを除いて改変版を配る。虚偽表示も技術的制限もない。違いは配布用の写しを作ったのが甲の分は D、乙の分は D の代理ではないミラーだったことだけ。ミラーは番号を新たに入れていない。公開の有無（LH-4）も番号の来歴も争わない。

[main の 5.2](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L310-L322) と[議題 206・215 後の 5.2](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L306-L317) で同じ問いが残る。後者の *"applied or attached at any time by or for the Dedicator to a copy of the Work made available"* は、D が一つの写しに付けた**情報**を指せば両者を含む（1.2・9.1 もこの側）。除去対象の**個々の写しへの付着**を見れば、乙の分を作ったのはミラーで、明示の授権とそれを受ける放棄が乙にも届くとは言い切れない。215 が直したのは放棄の指す行為。ここでは他の素材も役務の制限もないので 5.5 は働かない。2.4 の直接許諾は 2.2・2.3 のもの。4.2 は通知の複製を求めず、2.5(d) の不行使が働いても、2.7 が分ける授権の範囲は別に読む。

**開示の英文案**

> If an independent mirror copies the Work with the Dedicator's identifier intact, did the Dedicator attach that information to a copy for purposes of Section 5.2? We read the permission to follow the information. A reader who looks to who attached it to the particular copy may find no express permission to remove it there.

**後者の 5.2 末尾の試案**　前 *"to forbid either authorised action."* → 後 *"to forbid either authorised action. The same authorisation and waiver apply when that information is copied unchanged with the Work into further copies made available."*

採れば乙を明示できる。反面、D は自分が管理しない複製先での除去に狭い読みで異議を唱える余地を失う。符号を変換した場合には *unchanged* から逆の推論を招く。第三者が独自に付け直した同じ番号は元から複製した情報ではなく、この追加だけでは拾わない。6.1 の第三者の権利と 6.3 を引く虚偽表示の例外は残す。採らなければ短く、9.1 に委ねられるが、受け手が配布経路ごとに判断を迫られ得る。

[新規基準 4](https://opensource.org/licenses/review-process) の明確さと [OSD 3・7](https://opensource.org/osd) の改変・再配布での確認点。[WCT 12 条 1・2 項](https://www.wipo.int/edocs/pubdocs/en/wipo_pub_226.pdf#page=15) では電子的な権利管理情報の除去の権限が問題になるが、侵害との関係や認識の要件もある。この例で侵害や追加の許諾の必要性を推定しない。

## E. 移す日の当て直しの一覧（`CHANGES-FROM-1.7.md` の「当て直す所」とこの表を突き合わせる）

`CHANGES-FROM-1.7.md` の 1〜3 の群に加えて、ドシエが持つ物:
- A の 4 行と、B の 1〜7 の項を立てたら、「How Section 9.1 …」の箇条（どの項が割れを述べ、どれが数えない細い点か）と、冒頭の「LH の行の無い項」の範囲を数え直す（`sync_stated_counts.py --apply` で揃わない所は手で）。
- **外向きの冊の対応表（1.4 → 1.7 の `swap-to-1.7/swap.json.xz`）のうち、1.8 で当て直しの要る行**（2026-12-28・ドシエ c6f743 が数えた）: 表の 3,201 行のうち、1.7 の条の列が 1.7 → 1.8 で字の動いた条（本文の枝 `honbun/18-adopt-191-192-1228` の草案と 1.7 草案を条ごとに語で比べて 2.2・5.6・6.1・7.2・7.5・10.1）を指す行は **855 行**（2.2 が 449・6.1 が 180・7.2 が 151・10.1 が 102・5.6 が 57・7.5 が 36。種類は 番号だけ 311・弱めて言う 260・引用の字が変わる 117・もっと言える 66・言えなくなる 63・数を測り直す 38）。番号だけの 311 行は 1.8 でも条の番号が同じなら、そのまま当たる。残りの 544 行は、替えた後の字を 1.8 の条に当て直す。限り: 数えたのはその時点の本文の枝で、196〜198 の決定で動く条は入っていない。出す版を 1.8 と決めた日（議題 199）に、確定した 1.8 で数え直す。
- **議題 206・207 で消えた字を引く所**（2026-12-29・ドシエ c6f743 が数えた。道具: 冊の *"…"* の引用を空白を均して、`honbun/18-adopt-205-1228` の草案には在り `honbun/18-adopt-206-207-1229` の草案（7054a46bec）には無い物を数えた。省略の「…」で割った断片が全部在るかで見た）: **17 か所**。1.7 の開示 15（行 22・91・93・95・121・133・153・161 の 2 つ・168・171・223・227 の 2 つ・245）と、想定問答 2（行 18 *"To the fullest extent the law permits"*・行 44 *"extends equally to its operator and anyone it acts for"*）。開示の引用は 1.7 の字を引いているので、1.7 の冊としては正しい。1.8 の冊へ運ぶ日に、206・207 の後の字で引き直す。本文の CHANGES の「移す日」の 11〜23 と突き合わせる。行の番号は 12-29 の origin/main のもの（21864・21926・21932 が入ると動く）。
- **1.8 で外れる逐語の引用の残り**（2026-12-29・ドシエの読み手が見つけた。指摘の作成: OpenAI Codex (ChatGPT) · AI-generated ACD-1.8-CX18-2000 の L024・L038・L042）: 24 項の 1.3 *"Neither succession to the Dedicator…"*、38 項の *"remains a Patent Claim…"*（議題 205 で変わった）、42 項の *"in a record published with it"*（1.11 から *in* が落ちた）。CHANGES の当て直しの 10 の「開示 37 項と 7 項」は、この字を引く 38 項（と 1.7-7）を指すはず —— 本文へ確かめる。
- **25 冊の外向きの文書の記述の当て直し**（材料の作成: OpenAI Codex (ChatGPT) · AI-generated ACD18-CQ18R-2055 の R0001〜R2000）: R0001〜0036 の 37 か所は、1.7 向けの文が 1.8 の条に残らない所。照らすと本物は 34（うち R0019・R0027 の 2 つは版の番号の置き換えだけ）、誤りは 3（R0007 の 10.2 の側・R0009・R0011）。冊・行・直す字は `~/Downloads/portfolio-29-tools/codex-zip-1228x/read-2066-CQ18R-dossier.tsv` の E の行（repo の外・作業の表）。R0037 以降は 45 行の抜き取りで硬い誤りは 0、雑音は約 9%、206・207 で字が替わり古くなった物が約 22%。移す日に最新の本文で回し直す。
- **swap 表の字の動いた条の数え直し**: 上の 855 行は 12-28 の枝で 6 条を数えた数。12-29 の `honbun/18-adopt-205-1228` で数えると字の動いた条は 18 で、該当は 1,975 行（ドシエの読み手）。`honbun/18-adopt-206-207-1229` で条ごとに比べると 30 条（REVIEW18 の読み手）。数は枝ごとに増えるので、移す日の草案で数え直す。REVIEW18-2108 の D 1,125 行のうち、2.3 の 61 行の照合語 *"that the Dedicator controls when this Dedication is applied"* は議題 207 の字で当たらない。
- **数え方の注**（指摘の作成: OpenAI Codex (ChatGPT) · AI-generated IMPACT18-2153 の reports/IMPACT.md）: `swap.json` の clause17 欄には版の表記が混じる（例「逐条表の 1.7 の行」・版らしい字を含む行が 131）。条番号の直の一致で数えると多めに出る。上の 855・1,975 はこの数え方による。移す日に数え直すときは、版の表記を外し、1.1〜1.11 のような範囲を展開してから数える（Codex の調整では 1,987 が 1,949 になった。差は約 2% で、当て直しの規模は変わらない）。
- 197 の (a)(c) で LH を立てたら、台帳（`ACD-1.6-LEGAL-HOLES-REMAINING*.md`）に同じ番号の行を足す（Check 510 が開示と LH を 1 対 1 で照らす）。次の LH の番号は、その日の台帳で確かめる。
