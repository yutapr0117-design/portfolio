---
file: LICENSES/ACD-1.0.review-readings-6.md
audience: OSI license-review / license-discuss participants, licence reviewers, 監査人
last-updated: 2026-12-03
reachable-via: ACD-1.0.review-readings.md
canonical-ref: LICENSES/ACD-1.0.review-readings.md / LICENSES/ACD-1.0.review-readings-2.md / LICENSES/READ-THREADS.txt / LICENSES/AS-OF.md
---

# 未読のスレッドを読んだ記録（節 1.450 から・2002〜2003 と 2009〜2010 のスレッド）

2026-11-15、オーナーの依頼「未読の OSI スレッドを 5 人で無くして、反映して」で、census の未読 285 本を年の帯で 5 人に分けた（30 の割り振り・2f の書き場所の案）。この文書は 2002〜2003 と 2009〜2010 に始まるスレッドの記録で、節番号は 1.450 から使う（帯を分けたので、番号は文書をまたいで重ならない・Check 500 が重複を止める）。書き方は `ACD-1.0.review-readings-2.md` と同じである: 原文を引き、発言者と日付を書き、ACD への当たり方と逆側を同じ表に置き、最後に「この節が establish しないこと」を書く。論点の無い会話は節を作らず、`record_read.py --log-only` で読了だけを記録する。

## 1.450 ライセンスについて書いた物は、前文でも別の解説でも、条文の解釈に使われる —— だから最良の本文を書いて、あとは黙れ、と Nelson 氏は書いた（"Static v. Dynamic Linking -- redux"・2002-03）（2026-11-15）

"Static v. Dynamic Linking -- redux"（`license-discuss` 2002-03・13 通）を通読し、1 通を置いた（`rounds/2002-03-license-discuss-static-dynamic-nelson-interpret-observed.txt`）。静的リンクと動的リンクのどちらが二次的著作物を作るかを Lawrence Rosen 氏が論じた会話で、裁判官が意図をどう読むかに話が移った。Russell Nelson 氏は当時の理事で、同じ年の別の会話で「今日の理事会でこの件を出す」と書いている（"OpenE License"・2002-02-27）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"In a lawsuit, the judge will interpret the license to try to divine your intention. That is why anything you write in or about a license -- even if it's "just" a preamble and postamble, or in a separate commentary -- is used to interpret the terms of the license."* | Russell Nelson 氏 2002-03-16（同じ通の冒頭で [*"Again, I must stress that this is not based on experience, but instead on learning."*](rounds/2002-03-license-discuss-static-dynamic-nelson-interpret-observed.txt#L21-L22) と断っている） | **不利な面（B13・`against.md` #124 の逆側）。** #124 は Pamela Chestek 氏 2026-09-01 の、本文の外の文を裁判所が考慮する義務は無い、という文を引き（逐語は #124 に在る）、ドシエの説明は本文の曖昧さを直さない、と記録した。Nelson 氏の読みはその反対の向きで、本文の外に書いた物も意図を探る材料になる。**2 つは両立する**: 外の説明は本文を直す力を約束されず（Chestek 氏）、しかも読まれうる（Nelson 氏）。ACD のドシエは本文の約 100 倍の語数があり（`REVIEWERS.md` 冒頭の実測・2026-11-15）、`against.md` は ACD の文の不利な読みを自分で書いている。裁判官がそれを Dedicator の意図として読むと、我々が「こう読まれうる」と書いた不利な読みが、意図の証拠として働く向きがある |
| [*"That's why you do best to write the best license you can, and then shut up about it."*](rounds/2002-03-license-discuss-static-dynamic-nelson-interpret-observed.txt#L31-L32) | Russell Nelson 氏 2002-03-16 | **不利な面（B3・B13）。** ACD の本文は §6.5・§8.2・§8.3 で理由を述べ、ドシエは本文の約 100 倍ある（同じ実測）。「黙れ」の反対側に立っている |

**読み。** 2002 年の理事は、ライセンスについて書いた物は（本文の外の解説も）意図を探る材料として使われる、と書いた。2026 年の元委員長は、本文の外の説明を裁判所が考慮する義務は無い、と書いた。決める側の 2 人の読みは向きが逆で、どちらも「外の説明で本文の曖昧さを直す」ことは当てにできない、という点で一致する。

**逆側。** Nelson 氏は法律家ではなく、自分で「経験ではなく学んだこと」と断っている。ACD の本文（1.4 草案）は §15.1 で、読みが分かれるときは受け手に多く与える読みが勝つと定め、§15.6 で起草者に不利に解する原則と付与を狭く解する原則の両方を外している。ドシエの不利な読みが意図の証拠として持ち出されても、本文の §15.1 がその向きを受け手に有利な側へ倒す。ただし §15.1 が裁判所を拘束するかは、それ自体が本文の外の法の問いで、ここでは決まらない（B1）。

**この節が establish しないこと。** 2002 年の米国で、ライセンスの外の解説が実際に解釈に使われた判決を、この会話は挙げていない。ACD のドシエが解釈に使われた事例は無い（ACD を争った訴訟は無い）。

**2026-11-16 の当て直し（全文で読み直した）。** 最初の読みは決める側の通を 220 語で切っていた（30 と 2f が見つけた穴の一般形・§1.456 の冒頭）。全文で読み直すと、逆側に頼った §15.1 そのものに当たる問いが 2003 年に在った —— 同じ Rosen 氏が、契約でないと名乗る著作権の許諾の解釈の文が受け手を縛るかを問うている（§1.456）。

**反映**: against #124（逆側の補強 —— 外の説明は直す力を約束されず、しかも読まれうる・30 へ）/ B13（ドシエの不利な読みが意図の証拠として働く向き・`QUESTIONS-FOR-COUNSEL.md` に問いとして足す候補・30 へ）。本文は変えない（1.4 草案の §15.1・§15.6 が既にその向きを扱う）。

## 1.451 「コピーを持っているなら、それで何をしてもよい」と OSD は言うべきだった —— 使用に条件を付けるライセンスを、理事は意図して承認したことが無いと書いた（"Advertising Clauses in Licenses"・2002-01〜02、"NCSA Open Source License"・2002-01）（2026-11-15）

"Advertising Clauses in Licenses"（`license-discuss` 2002-01〜02・39 通）と "NCSA Open Source License"（`license-discuss` 2002-01・19 通）を通読し、3 通を置いた（`rounds/2002-02-license-discuss-advertising-nelson-use-observed.txt`・`rounds/2002-01-license-discuss-advertising-perens-run-observed.txt`・`rounds/2002-01-license-discuss-ncsa-rosen-no-opinion-observed.txt`）。広告条項（バッジウェア）を OSD がどう扱うかの会話で、Bruce Perens 氏が OSD に「使用への負担」を禁じる文を足すことを提案した。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"One of the goals of the OSD was to have software that the user could run without having to read the license or take any special action."* | Bruce Perens 氏 2002-01-20（OSD の起草者） | **有利な面（B10）。** ACD の §10.1〜§10.4 は、受け手に条件・義務・制限を課さず、何も知らせなくてよいと定める。OSD の起草者が述べた目標を、条件を持つライセンスより文字どおりに満たす |
| *"Unfortunately, the OSD is not very well written. For example, it says nothing about use, so multiple parties have tried to say "Yeah, you can copy this software, but in order to use it, you have to license it from us." We squashed them using #7 (fortunately!), but the OSD really ought to say "If you have a copy of this software, you can do anything you want with it.""* | Russell Nelson 氏 2002-02-13（当時の理事） | **有利な面（B10・B4）。** ACD の §3 と §6.1 は、コピーを持つ者が何をしてもよいことを、使用を含めて書いている。理事が「OSD が言うべきだった」とした文の形に、ACD の本文は近い |
| *"The OSI board of directors approves licenses if they are consistent with the OSD. The board renders no opinion about the validity or enforceability of specific clauses in specific licenses."* | Lawrence Rosen 氏 2002-01-20（当時の OSI の法律顧問） | **有利な面と不利な面（B1）。** 承認は OSD との整合で決まり、条項の有効性の意見ではない —— B1（法的レビューが無い）は承認の基準そのものではない、という読みを支える。ただし同時に、承認は ACD の §3 や §4 が各国で有効だとは言わない。審査者が有効性を論じないなら、ACD の有効性の問いは承認の後も残る |

**読み。** 2002 年の決める側の 3 人は、使用に条件を付けないことを OSD の目標（Perens 氏）、OSD に書かれるべきだった原則（Nelson 氏）として述べ、承認は条項の有効性の意見ではない（Rosen 氏）とした。ACD の「条件を一切課さない」設計は、この 3 つの文と同じ向きにある。

**逆側。** 同じ会話で Nelson 氏は *"We've never intentionally approved use-restricted licenses before."* と書いたが（"OSD modification regarding what license can require of user"・2002-03-16）、それは条件を持つライセンスの話で、条件を持たないライセンスが承認に有利だとは言っていない。条件が無いことは OSD の下限を越えるだけで、B10（既存の許容的なライセンスで足りるのでは、という問い）には答えない —— MIT や 0BSD も使用に条件を付けない。また Rosen 氏の文は 2002 年の理事会の運用で、2026 年の Licensing Committee が条項の有効性を論じる例（`against.md` #124 など）とは時代が違う。

**この節が establish しないこと。** Perens 氏が提案した OSD の追加の文が採られたかは、この会話の範囲では確かめていない。

**2026-11-16 の当て直し（全文で読み直した）。** 最初の読みは決める側の通を 220 語で切り、長い会話の前半を見ていなかった。全文で読むと、この節の有利な読みには、同じ会話の中に逆側が 2 つ在った。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"It is very tempting to ask for the OSD to say "no requirements connected with use, whatsoever". But I don't believe that's what we should do."* | Bruce Perens 氏 2002-03-13（OSD の改定を任された最初の通・`rounds/2002-03-license-discuss-osd-modification-perens-not-no-use-observed.txt`） | **逆側（B10）。** 同じ OSD の起草者は、使用への要件を一切禁じることには反対した（GPL の将来の版や、免責の補償を求める条を認めるため）。この節の 1 行目「ライセンスを読まずに使える」は目標であって、「使用に要件を付けないこと」を OSD の原則にせよという主張ではない |
| *"The individuals and communities who create free and open source software deserve to receive credit for their contributions."* / *"All-in-all, I praise the advertising clause and encourage it to be used."* | Lawrence Rosen 氏 2002-01-20（同じ会話の最初の通・`rounds/2002-01-license-discuss-advertising-rosen-praise-observed.txt`） | **不利な面（`against.md` #277 の先例）。** 当時の OSI の法律顧問は、帰属表示を求める条を称えた。ACD の §10.2 は帰属表示を求めない。「条件が無いこと」は、決める側にとって無条件に良いことではなかった |
| *"Right now, people can by and large ignore open source licenses *unless* they intend to modify *and* redistribute. That's an awfully nice aspect that would be a shame to lose."* | Brian Behlendorf 氏 2002-08-06（当時の理事・`rounds/2002-08-license-discuss-click-through-behlendorf-ignore-observed.txt`） | **有利な面（B10）。** 利用者がライセンスを気にせずに使えることを、理事が手放したくない良さとして書いた。ACD は改変して再配布する者にも何も求めないので、この良さをさらに広げる |

**反映**: B10（有利な面 —— 決める側が 2002 年に「使用に条件を付けない」を OSD の目標と原則として述べた・逆側は MIT と 0BSD も同じ・30 へ）/ B1（Rosen 氏 2002 —— 承認は条項の有効性の意見ではない・有利と不利の両面・30 へ）/ 入口（「条件を一切課さない」の説明に OSD の起草者の目標を引く候補・50 へ）。本文は変えない。

## 1.452 議論が止んだことは承認を意味しない、議論の参加者はボランティアだ —— そして冗長なライセンスでも、勧めに反して求めるなら承認する、と同じ理事が書いた（eNetwizard のライセンス・2002-10）（2026-11-15）

"Moral Rights"（`license-discuss` 2002-10・9 通を通読）と "Modified Artistic License (eNetwizard Content Application Server)"（`license-discuss` 2002-10・4 通を通読）は、同じ提出（Robert Samuel White 氏のライセンス）の承認をめぐる会話である。3 通を置いた（`rounds/2002-10-license-discuss-moral-rights-nelson-volunteers-observed.txt`・`rounds/2002-10-license-discuss-enetwizard-nelson-redundant-observed.txt`・`rounds/2002-10-license-discuss-moral-rights-rosen-attorney-observed.txt`）。提出者は `license-discuss` で指摘を受けて直し、指摘が止んだので承認されると考えていた。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Here's the problem: Robert worked with the people on license-discuss to fix the problems in his license. He thought that, when they stopped suggesting changes, that that meant that his license would be approved. The people on license-discuss are volunteers. Their contributions are valuable and valued. Unfortunately, you can't beat up volunteers to get them to contribute more."* | Russell Nelson 氏 2002-10-07（当時の理事） | **ACD の沈黙の読みへの先例（`against.md` #109・#228）。** ACD は 2026-08-26 に `license-discuss` へ出し、アーカイブに返信は無い。我々は「沈黙を支持と読ませない」と決めている（`REVISION-PROTOCOL.md` §3.6 分岐 B）。2002 年の理事が、議論が止んだことを承認と読んだ提出者を、その誤りとして名指した記録で、我々の決めごとと同じ向きにある。**不利な面も同じ文に在る**: 議論の参加者はボランティアで、議論を引き出すことはできない —— 沈黙が続くことは提出者には変えられない |
| *"Is not having your name on the license sufficient reason for us to approve a redundant license?"* | Russell Nelson 氏 2002-10-07 | **不利な面（B10・B2）。** 既存のライセンスで得られないものが「自分の名前」だけなら、冗長なライセンスだ、という問い。ACD が答えるべき問いは、既存のどのライセンスでも得られないものは何か、である（B10 の表がその答えの試み） |
| *"How is the world served by Yet Another Not Very Different License? The answer: it isn't."* / *"I'd really, really like you to consider using an existing license. Consider it *hard*. If, in the end, against best advice, you want your own license approved, you'll get it."* | Russell Nelson 氏 2002-10-03 | **両面（B10）。** 不利な面: 冗長さへの強い反対。有利な面: それでも 2002 年の運用では、OSD に合えば、勧めに反しても承認した。**逆側**: 2026 年の委員会は冗長さ（proliferation）を却下の理由に挙げうる（`against.md` に在る 2026-09-24 の議事録の 4 本の却下）。2002 年の「求めるなら承認する」は、今の基準ではない |
| *"We've all said many times that, if RSW's license is OSD-compatible, it will be approved. I do recommend, however, that RSW seek an attorney's advice. I recommend that to everyone who wants to "roll his own" license."* | Lawrence Rosen 氏 2002-10-06（当時の OSI の法律顧問・事務局長） | **両面（B1）。** 承認の基準は OSD で、弁護士の助言は勧めであって条件ではない（有利）。ただし決める側の法律家は、自作のライセンスを出す全員に弁護士の助言を勧めた（不利 —— ACD は受けていない） |

**読み。** 2002 年の決める側は、(1) 議論が止んだことは承認を意味しないと書き、(2) 冗長なライセンスに強く反対しながら、OSD に合えば承認するのが運用だと書き、(3) 弁護士の助言を条件ではなく勧めとした。(1) は ACD の沈黙の読みと同じ向きで、(3) は B1 の「要件ではない」の読みを支える。

**逆側。** (2) の「求めるなら承認する」は 2002 年の運用で、いまの委員会は冗長さを理由に却下しうる。ACD に有利な先例として引くなら、時代の違いを同じ場所に書く必要がある。(1) は我々の決めごとを支えるが、沈黙を変える手段を与えない —— 議論の参加者に議論を求めることはできない、とまで書かれている。

**この節が establish しないこと。** eNetwizard のライセンスが最終的に承認されたかは、この 2 つの会話の範囲では確かめていない。

**反映**: against #109（沈黙の読み・決める側の 2002 年の先例を足す・30 へ）/ B10（冗長さへの反対と、2002 年の「求めるなら承認する」・時代の違いを逆側に・30 へ）/ B1（弁護士の助言は勧めで条件ではない・同時に全員に勧めた・30 へ）。本文は変えない。

## 1.453 ソフトウェアの人格権をライセンスで守ると「名誉と声望」をめぐる訴訟の箱を開けるのでは、と OSI の法律顧問が問うた —— ACD は放棄し、偽の著者表示だけを外に置く（"Moral Rights"・2002-10）（2026-11-15）

同じ "Moral Rights"（`license-discuss` 2002-10）から、Lawrence Rosen 氏の最初の通を置いた（`rounds/2002-10-license-discuss-moral-rights-rosen-question-observed.txt`）。著者の「芸術的な管理」を求める 2 つのプロジェクトの声を受け、人格権を OSD に合う形でどう扱うかを、提出者と Bruce Perens 氏らに問うた通である。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"to prevent the use of his or her name as the author of any work which he or she did not create;"* | Lawrence Rosen 氏 2002-10-03（人格権として守るべきものの 2 つ目に挙げた） | **有利な面（B8）。** ACD の 1.4 草案は §11.3 で、作っていない作品を Dedicator が書いたと偽ることを、この文書が届く範囲の外に置き（1.0〜1.3 は理由を *"it was never the Dedicator's to permit"* と述べた。2026-11-16 の T77 で 1.4 草案はこの理由の文を外し、*"This Dedication does not make a false statement true"* と範囲の外であることの述べ方は残した）、§12.5 で人格権の放棄と不行使の約束がそこへ及ばないとする。Rosen 氏が挙げた 2 つ目の利益を、ACD は放棄の外に残している |
| *"Do we really want to go down such a path in open source licenses, opening up a whole pandora's box of litigation about what constitutes "honor or reputation" in the sofware arena?"* | Lawrence Rosen 氏 2002-10-03 | **両面（B8）。** 有利な面: ACD は名誉と声望を守る条を置かず、人格権を放棄し、放棄できない所では行使しないと約束する（1.4 草案の §12.1・§12.2）。Rosen 氏が避けたがった訴訟の箱を、ACD は開けない向きにある。不利な面: B8 は同じ §12 を「gap」とも「mission creep」とも呼ばれた記録を持ち、ライセンスが人格権を扱うこと自体を、2002 年の法律顧問は問いとして立てた —— 扱わない方がよいという読みも、この問いから出る |

**読み。** 2002 年の OSI の法律顧問は、人格権をオープンソースのライセンスで守る道に慎重で、名誉と声望の訴訟を避けたいと書いた。同時に、作っていない作品に名前を使われない利益は、守るべきものとして挙げた。ACD の 1.4 草案は、前者を放棄と不行使の約束で閉じ、後者を §11.3 と §12.5 で放棄の外に残す。2 つの扱いが、Rosen 氏の問いの 2 つの側にそれぞれ当たる。

**逆側。** Rosen 氏の問いは、ライセンスで人格権を *守る* 条（著者の側）についてで、ACD の §12 は人格権を *放棄する* 条（受け手の側）である。向きが逆の条について、同じ慎重さが当たるとは限らない。また Rosen 氏は自分で *"I actually know very little about the law pertaining to moral rights in other countries."* と書いており、放棄できない法域での不行使の約束（§12.2）の効きは、この通からは何も言えない（B1・B8）。

**この節が establish しないこと。** OSI がこの後、人格権について方針を定めたかは、この会話の範囲では確かめていない。

**反映**: B8（2002 年の法律顧問の問い —— 名誉と声望の訴訟を避ける向きと、偽の著者表示を守る向きの両方が ACD の 1.4 草案の §12 と §11.3 に当たる・逆側は「守る条」と「放棄する条」の向きの違い・30 へ）。本文は変えない。

## 1.454 OSI は法律の観点からライセンスを評価しない、承認を法的な祝福と扱うな、と OSI の法律顧問が書いた —— 同じ会話で、議論の多いライセンスに注意を早く向ける案が出た（"time frame between request for approval and acknowledgement of request?"・2002-11）（2026-11-15）

"time frame between request for approval and acknowledgement of request?"（`license-discuss` 2002-11・9 通を通読）を読み、3 通を置いた（`rounds/2002-11-license-discuss-time-frame-rosen-no-legal-blessing-observed.txt`・`rounds/2002-11-license-discuss-time-frame-rosen-buzz-observed.txt`・`rounds/2002-11-license-discuss-time-frame-nelson-pre-vet-observed.txt`）。提出者が、承認の請求への受領の知らせが来るまでの時間を尋ねた会話である。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"please everyone remember that OSI does not evaluate licenses from a legal perspective. Some licenses are written by lawyers and others are not. Only your own lawyer can evaluate a license for you. So don't treat approval by OSI as if there is a legal blessing upon the license."* | Lawrence Rosen 氏 2002-11-21（署名は "General Counsel, OSI"） | **両面（B1）。** 有利な面: 承認は法律の評価ではなく、法律家が書いたライセンスもそうでないものもある —— 法的レビューの不在（B1）は、承認の基準の外にある、という読みを支える。不利な面: 同じ文が、承認は利用者に法的な保証を与えないと言う。ACD を採る人が「OSI が承認したから法的に安全だ」と読むことはできず、B2（利用者）の側の費用は承認の後も残る |
| *"Should we go with the "squeeky wheel" process: The license that gets the most conversation and comment ("buzz") on license-discuss gets expedited attention from the OSI board?"* | Lawrence Rosen 氏 2002-11-20（理事会が戦略の問題に追われ、承認が止まっていると書いた同じ通で） | **不利な面（`against.md` #109・§1.452）。** 議論の多さで注意の順を決める案で、2002 年の運用の案である。ACD の `license-discuss` への投稿には返信が無く、この案の下では後回しになる側に立つ |
| *"The problem with license submittals is that I try to pre-vet them, so that the license-discuss people don't have to waste their time with licenses that are obviously unacceptable."* | Russell Nelson 氏 2002-11-20（当時の理事） | **観測（手続き）。** 2002 年には、理事が提出を list へ回す前に下見した。いまの手続き（`license-review` への提出と委員会の審査）とは違う。ACD の手続きの読みには、いまの process ページが効く（`REVISION-PROTOCOL.md`） |

**読み。** 2002 年の OSI の法律顧問は、承認は法律の評価ではないと書いた。これは B1 の「法的レビューは要件ではない」を支え、同時に「承認は利用者に法的な保証を与えない」を述べる。同じ会話で、議論の多いライセンスを先に見る案が出ており、沈黙の続く ACD には不利な向きの運用の案である。

**逆側。** Rosen 氏の文は 2002 年の運用で、いまの Licensing Committee は条項の効き方を論じることがある（`against.md` #124 など）。「法律の観点から評価しない」がいまも同じかは、この会話からは言えない。「squeaky wheel」は案で、採られたかはこの会話の範囲では確かめていない。

**この節が establish しないこと。** この会話の提出者のライセンスが承認されたかは確かめていない。

**反映**: B1（2002 年の法律顧問「承認は法律の評価ではない・法的な祝福と扱うな」—— 要件ではないことの支えと、利用者の側の費用が残ることの両面・30 へ）/ against #109（議論の多さで注意を向ける 2002 年の案 —— 沈黙の費用の補強・30 へ）。本文は変えない。

## 1.455 法的には要らないと思うが念のため、使用の許可を明文で足した —— 承認された OSL 1.1 の起草者が書いた。同じ起草者は、前文は自分の言葉の解釈に聞こえるので書かないとした（"Right to Use"・2002-10、"Approval Requested for AFL 1.2 and OSL 1.1"・2002-11）（2026-11-15）

"Right to Use"（`license-discuss` 2002-10・10 通・決める側の通と最初の通を読んだ）と "Approval Requested for AFL 1.2 and OSL 1.1"（`license-discuss` 2002-11・27 通・決める側の通と最初の通を読んだ）から 3 通を置いた（`rounds/2002-10-license-discuss-right-to-use-rosen-observed.txt`・`rounds/2002-11-license-discuss-afl-osl-rosen-no-preamble-observed.txt`・`rounds/2002-11-license-discuss-afl-osl-rosen-country-neutral-observed.txt`）。Lawrence Rosen 氏が自分の起草した OSL と AFL の改訂版を出し、承認を求めた会話である。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I don't actually believe that this provision is legally necessary in many jurisdictions but, just in case, I wanted to express the understanding of the open source community about the *use* of software."* | Lawrence Rosen 氏 2002-10-29（OSL 1.1 に "Right to Use" の条を足したと告げた通） | **有利な面（B13・B3）。** ACD-1.4 の §6.5 は *"Section 6 operates on its own footing (Section 2.4) and also states expressly what Sections 3 to 5 and 8 would in any event permit."* と書き、§6 を独立の足場としつつ、他の条が既に許すことを明文で言い直している（2026-11-23 に確定した 1.4 の語へ直した —— 節を書いた時点の引用は T108 の前の草案の語だった・5e の指摘）。法律家の起草者が、要らないと思う条を念のため足した記録で、言い直しそのものは異例ではない。ACD の長さ（B3）の一部は、この種の明文化である |
| *"I'm reluctant to write a preamble, as such, because it might sound too much like interpreting my own words."* | Lawrence Rosen 氏 2002-11-06 | **前文と FAQ の区別（§1.450・`against.md` #124・B13）。** **2026-12-01 訂正:** [同じ通](https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2002-November/006152.html)の直前で、Rosen 氏は Nelson 氏・Mallett 氏と、別のスレッドで良い FAQ を集める計画を相談していると述べ、他者の案と寄稿も招いている。避けたいと述べたのは、自分の語を解釈するように聞こえる前文である。外部の解説一般を避けた記録として、ACD のドシエに当てることはできない（本文と外部 FAQ の役割の比較は下の読み） |
| *"Almost every license on the OSI approved list specifies a US jurisdiction. The OSL is specifically intended to be country neutral in that respect."* | Lawrence Rosen 氏 2002-11-06 | **有利な面（B10 の周辺）。** ACD の 1.4 草案の §15.3 は準拠法と裁判地を定めない。2002 年の法律顧問は、米国の裁判地を定めない国に中立なライセンスを意図して書いた。ACD の §15.3 はその線にある。**逆側**: 同じ会話で Rosen 氏は、OSL の下では許諾者が裁判地を決め、利用者は許諾者の所在で権利を求められる、と書いており（2002-11-06・2002-11-17 の通）、「定めない」とは違う。ACD の「定めない」が国に中立と読まれるかは、この会話からは言えない |

**読み。** 承認された OSL 1.1 の起草者（法律家・当時の OSI の法律顧問）は、要らないと思う使用の許可を念のため明文で足し、同時に、前文で自分の言葉を解釈することは避けた。ACD の §6.5 の明文化は前者との比較材料になる。後者は「解説を書かない」という一般方針ではない。同じ通の FAQ 計画を含めると、比較するのは説明の有無だけでなく、前文と外部資料のどちらへ何を置くかである。

**逆側。** Rosen 氏の「念のため」の条は 1 文で、ACD の §6 は 5 つの項（1.4 草案）である。明文化の量は比べられていない。また、前文への懸念と FAQ を集める案は起草者自身の判断で、OSI の基準ではない。FAQ を計画した事実は、本文の欠陥を外部の説明で治せることも、ACD の資料の量が適切であることも示さない（`against.md` #124）。

**この節が establish しないこと。** AFL 1.2 と OSL 1.1 がこの会話の後に承認されたかは、この会話の範囲では確かめていない（§1.240 は OSL と AFL の複数の版が承認されたと Rosen 氏 2013 が書いたことを記録している）。

**反映**: B13（承認されたライセンスの起草者が、要らないと思う条を念のため明文で足した —— §6.5 の明文化の先例・30 へ）/ against #124（Rosen 氏の前文への懸念を外部 FAQ の拒否へ広げない。同じ通の FAQ 計画を含め、本文と外部説明の役割を区別する）/ 1c（§15.3 の「定めない」と OSL の「国に中立」の違いを、逐条の §15.3 の逆側に足す候補）。本文は変えない。

## 1.456 ライセンスの本当の読み手は法律家だ、だから著作権法の語を使う —— そして、契約でないと名乗る著作権の許諾の解釈の文が受け手を縛れるか、と同じ起草者が問うた（2002-11・2003-01）（2026-11-16）

9b の帯の 31 本を、決める側の通を 170〜220 語で切って読んでいたことが分かった（30 の確認の依頼・2026-11-16）。切れていた決める側の通と最初の通は 39 通、出力の末尾しか見ていなかった長い会話が 5 本あった。全文で読み直し、§1.450・§1.451 に当て直しの段を足し、新しい論点をこの節に置いた。2 通を置いた（`rounds/2002-11-license-discuss-afl-osl-rosen-real-reader-observed.txt`・`rounds/2003-01-license-discuss-derivative-work-rosen-interpretive-observed.txt`）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"But the real reader of an open source license is another lawyer who is going to advise his client what that word means."* / *"I'm using language from the Copyright Act on purpose."* | Lawrence Rosen 氏 2002-11-06（OSL 1.1 と AFL 1.2 の承認を求めた会話・同じ通の追伸で *"The license has been submitted to several companies' attorneys for review"* と書いた） | **不利な面（B1・B13）。** 承認された OSL の起草者は、読み手を法律家と置き、法令の語を意図して使い、複数の企業の弁護士の審査も経た。ACD は "Covered Rights" などの自前の定義語で書かれ、弁護士の審査を経ていない。**逆側**: 同じ起草者は「承認は法的な祝福ではない」とも書いた（§1.454）—— 法律家の起草は承認の要件ではない |
| *"But when a license purports NOT to be a contract and intends to be interpreted in the same way worldwide under copyright law alone, then I don't understand how you can go beyond what that law provides."* / *"How can a licensee be bound to interpretive language in a *mere* copyright license?"* | Lawrence Rosen 氏 2003-01-14（GPL の "work based on the Program" の読みをめぐる会話） | **不利な面（§1.450 の逆側への問い・B1）。** §1.450 は、ドシエの不利な読みが意図の証拠として持ち出されても、1.4 草案の §15.1（受け手に多く与える読みが勝つ）と §15.6 がその向きを倒す、と書いた。Rosen 氏の問いは、その種の解釈の文が契約でない許諾の中で効くかに向いている。**逆側**: Rosen 氏の問いは *受け手を* 解釈の文で縛ることについてで、ACD の §15.1 は Dedicator の側を縛る向き（受け手に多く与える）である。許諾者が自分に不利な読みを自分で約束する形は、受け手に義務を負わせる形とは違う。どちらが効くかは法の問いで、ここでは決まらない（B1） |
| *"In particular, your claim that your license is not a contract is legal hogwash."* | Lawrence Rosen 氏 2002-10-27（BXAPL の提出者への返信・同じ通で、改変者に著作権の譲渡を課す条は受け入れられないと書いた・`rounds/2002-10-license-discuss-bxapl-rosen-not-a-contract-observed.txt`・2f の全文の当て直しで拾った） | **両面（`against.md` #321・B1）。** 有利な面: BXAPL は義務（著作権の譲渡）を課しながら「契約でない」と名乗った。ACD は義務を課さず、自らを契約でないとも名乗らない（1.4 草案の §2.3 は受諾が要らないと述べるだけ）。批判の的は「契約なしの義務」で、「義務の無い許諾」ではない。不利な面: 法的性質についての言い切りは、法律家が最初に突く場所である。ACD の入口には、法律家の確認の無い法的性質の言い切りが在る（`FAQ.md` の未履行双務契約の行・50 が限定を見る） |

**読み。** 2002〜2003 年の OSI の法律顧問は、ライセンスを法律家に読まれる文書として書き、契約でない許諾の解釈の文の効きを疑った。ACD は自前の定義語で書かれ、§15 の解釈の規則に頼る部分がある。どちらも B1 の「法律家の読み」の問いに戻る。

**逆側。** 同じ起草者は、法律家の起草が承認の要件ではないこと（§1.454）と、要らないと思う条を念のため明文で足すこと（§1.455）も書いた。ACD の §15.1 が受け手を縛らず Dedicator を縛る向きであることは、Rosen 氏の問いの的を外れる読みを支える。

**この節が establish しないこと。** Rosen 氏の問いに裁判所がどう答えたかは、この会話からは分からない。ACD の §15.1 が効くかは確かめていない（B1）。

**反映**: B1（承認されたライセンスの起草者は読み手を法律家と置き、企業の弁護士の審査を経た・30 へ）/ B13（自前の定義語と法令の語・1c へ種）/ against #124（§1.450 の逆側が頼る §15.1 に、契約でない許諾の解釈の文の効きという問いが当たる・30 へ）/ against #321（BXAPL の「契約でないという主張は戯言」—— 30 が PR 3336 で入れた・入口の法的性質の言い切りは 50 へ）。本文は変えない。


## 1.457 受け手が実行してよいと OSD が明記していればもっと安心だ —— 理事の「適法に受け取ったコピーは使うのが自由だ」を引いた参加者の通（"Subscription/Service Fees - OSD Intent"・2001-03）（2026-11-16）

census の外の 31 本（Ian Lance Taylor 氏が多く書いた会話・Taylor 氏は OSI の役を一次資料で確かめられていないので DECIDERS に入れていない・50 の判断）のうち、9b が 1999〜2001 の 14 本を全文で読んだ。13 本は GPL・LGPL の一般論で、ACD に当たる新しい論点は無かった（READ-THREADS-LOG）。この節は残る 1 本で、2 通を置いた（`rounds/2001-03-license-discuss-subscription-fees-taylor-nelson-quote-observed.txt`・`rounds/2001-03-license-discuss-subscription-fees-taylor-run-observed.txt`）。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"If you have legally received a copy of a program (and OSD #1 guarantees the right of the person giving you a copy to do so), you are free to use it or not, as you wish. Copyright law only restricts copying. You could only restrict the activities of a *recipient* if you could require them to execute a license, but OSD #7 prohibits that."* | Russell Nelson 氏（当時の理事）の文を、Ian Lance Taylor 氏が 2001-03-28 の通で引いた（*"Russ Nelson (who is on the OSI board) said this"*。元の通は未特定） | **有利な面（B10・§1.451 と同じ線）。** 理事は、受け手の使用を縛る手段が OSD の下では無いと書いた。ACD は使用を縛らず、1.4 草案の §3・§4・§6.1 で使用の許可を明文で述べる |
| *"I myself am uncertain, which is why I would be happier if the OSD had an explicit statement that a recipient of a program was permitted to run it."* | Ian Lance Taylor 氏 2001-03-28（決める側とは確かめられていない参加者） | **有利な面（B13・§1.455 と同じ線）。** 使用の許可を明文で書くことへの求めは、承認された OSL の起草者（§1.455）だけでなく、参加者の側にも在った。ACD の §6.5 の「他の条が既に許すことを明文で言い直す」理由と同じ向き |

**読み。** 2001 年の list で、受け手が使ってよいことは OSD から導けるが明文ではない、という不安が書かれ、理事の「使用を縛る手段は無い」が引かれた。ACD はそれを明文で書く側に在る。

**逆側。** Taylor 氏は決める側と確かめられていないので、この節の重みは §1.451・§1.455 より低い。Nelson 氏の文は Taylor 氏の引用で、元の通をこの節では特定していない。明文化は長さ（B3）の費用を持つ。

**この節が establish しないこと。** OSD が後に実行の明文を足したかは、この会話からは分からない。

**反映**: B10（§1.451 の有利な面の補強 —— 理事の「使用を縛る手段は無い」を参加者が引いた・重みは低い・30 へ）/ B13（§6.5 の明文化の求めは参加者の側にも在った・1c へ種）。本文は変えない。

## 1.458 違反のしようが無いライセンスは存在理由が無く、OSI が承認する理由も無い —— WTFPL の不承認のときの委員長の理由（2009）。同じ委員長は 1 年前、バイナリで表示を求めない Boost の承認を勧めていた（2008）（2026-11-16）

census の `unquoted-decider`（候補の外の会話のうち、決める側の通でドシエが 1 文も引いていない通・`census_decision_statements.py threads`）の 1999〜2016 年分 484 通を、9b が読んだ（2017〜2023 年は portfolio-2f・§1.257）。手順は §1.257 と同じで、各通を切らずに論点の語で点数づけし、点の付いた通を上から全文で読んだ（5 点以上 171 通のうち上位 100 通。通は写しの file 名と Message-ID で引き、484 通すべてを引けた・PR 3419）。8 通を `rounds/` に置いた。下の表のほか、IPA Font（2009・Perens 氏と Tiemann 氏がフォントの source と binary の区別を論じた）と Open Source Hardware License（2007・取り下げ）は B15 の材料として読み、新しい論点は無かった。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"The only (ONLY) reason to write a license rather than putting your software into the public domain is because you plan to sue at least one of your users eventually."* / *"The WTFPL is impossible to violate"* … *"Thus, it is a license with no reason to exist, and a license which the OSI has no reason to approve."* | Russ Nelson 氏 2009-03-14（委員長・WTFPL の審査・`rounds/2009-03-license-review-wtfpl-nelson-no-reason-to-exist-observed.txt`） | **不利な面（B4・B10）。** ACD は §10.1 で受け手に条件を課さない。この基準では ACD も「違反のしようが無い」ので、存在理由が問われる。不承認後の委員長自身の説明である。理事会の最終動議が採用した理由は Fair License との重複で、先の委員会の推奨と同一視しない（`board-decisions.md` §8.1・2026-11-30 訂正） |
| Boost について *"The license is closest to the MIT license, but gives the additional release from needing to include the copyright notice in binaries."* / *"Recommend: Approval"*。同じ報告で別の提出に *"Rosen suggests that this license is worthless because it is too simple."* | Nelson 氏 2008-01-09（委員長の委員会報告・`rounds/2008-01-license-discuss-committee-report-nelson-boost-observed.txt`） | **有利な面（§10.2・#326）。** 表示の義務を MIT から外したライセンスを、同じ委員長が承認へ勧めた。ACD の §10.2 はすべての形で表示を求めない。外したのはバイナリの表示だけなので、ACD ほど遠くはない。**両面（B3）**: 短すぎることも欠点として挙がった |
| *"the discernable record of purported provenance and copyright ownership in most open source codebases is generally inaccurate and gets decreasingly accurate over time. I don't actually think this is a problem, in practice"* | Richard Fontana 氏 2015-10-13（委員長・FPL 1.0.0（0BSD）の報告への Moen 氏の異議への答え・`rounds/2015-10-license-review-committee-report-fontana-provenance-observed.txt`） | **有利な面（§10.2・#326 の補強）。** `review-readings.md` §1.216 の報告の続きで、写しから出所が消えることを問題としない理由を述べた |
| *"Conforming to the OSD is a necessary but not sufficient condition."* / 「好きにしてよい」が文字どおりなら *"it offers nothing over public domain"*、国際的な同等物が要るなら CC0 | Ernest Prabhakar 氏 2009-03-31（理事会オブザーバーと署名・`rounds/2009-04-license-review-committee-report-prabhakar-net-benefit-observed.txt`） | **不利な面（B10・B4）。** 承認は共同体への利益で量られ、考慮は *"proliferation, validity, and comprehensibility"* だと書いた。ACD には「CC0 で足りるのでは」が向く |
| *"the world does not have an intrinsic need for any more open source licenses"* / 求めるのは *"a license that is visibly better than any other license"* | Nelson 氏 2004-12-01（German Free Software License・`rounds/2004-12-license-discuss-gfsl-nelson-intrinsic-need-observed.txt`） | **不利な面（B10）。** 新しいライセンスは既存より目に見えて良いことを示す側に負担がある |
| *"These days I believe the OSI Board is also interested in reasons why a proposed license is a good idea in addition to meeting the OSD."* | Simon Phipps 氏 2008-12-15（TGPPL・後の理事と会長。2008-12 は理事でない（議事録 minutes20081210 に名は無い）・`rounds/2008-12-license-review-tgppl-phipps-reasons-beyond-osd-observed.txt`） | **不利な面（B10）。** OSD への適合の外に、なぜ良い考えかの理由が要る |
| MPL 2.0 について、増殖への扉を開く条項は *"not in itself grounds for rejection"* | Karl Fogel 氏 2011-12-15（理事会へ勧告を送ると書いた・`rounds/2011-12-license-review-mpl2-fogel-proliferation-not-grounds-observed.txt`） | **有利な面（B10）。** 増殖のおそれは、それだけでは却下の理由にならない |
| NOSA 2.0 は振り返れば *"outright reject it as being way too complex with a number of likely or actual fatal problems"* が良かった / 直した版は *"generally been prepared by the license steward rather than that task being taken on by the OSI itself"* | Fontana 氏 2016-08-20（ARL OSL の会話・`rounds/2016-08-license-discuss-arl-fontana-nosa-too-complex-observed.txt`） | **不利な面（B3）・両面（B1）。** 複雑さそのものが却下の理由になりうる（`board-decisions.md` §8.2 の NOSA 2.0 の決議と同じ向き）。直すのは提出者の仕事で、OSI は起草を引き受けない |

**読み。** 2004〜2016 年の決める側の通は、新しいライセンスに「OSD への適合の外の理由」を求めた（Nelson 氏・Prabhakar 氏・Phipps 氏）。最も鋭いのは Nelson 氏の WTFPL への理由で、条件を課さないこと自体を存在理由の欠如と読んだ。ACD の中心の設計（§10.1）にそのまま当たる。

**逆側。** Nelson 氏の基準は、その後の承認で方針にならなかった。理事会は 2015 年に FPL 1.0.0（0BSD）を *"Essentially the same as the WTFPL license"* と言われながら 8 対 0 で承認し（`board-decisions.md` §8.6）、2020 年に MIT-0 も承認した。どちらも違反のしようが無い。同じ Nelson 氏は 2008 年に、表示を求めない Boost を承認へ勧めていた。Fogel 氏は増殖のおそれだけでは却下しないと書いた。ただし Prabhakar 氏の「CC0 で足りるのでは」は、ACD がなぜ CC0 でないかを示す側の負担として残る（B10 の差の主張）。

**この節が establish しないこと。** Nelson 氏の理由が 2009 年の理事会の決定の理由と同じだったか（決定の文は「パブリックドメインへの献呈と違わない」）。Prabhakar 氏の通がどのライセンスの審査か（件名は委員会報告への返信）。Phipps 氏の 2008 年の役。

**反映**: B10（Nelson 氏 2004・Prabhakar 氏 2009・Phipps 氏 2008 の「適合の外の理由」を不利な側に、Fogel 氏 2011 を有利な側に・30 へ）/ B4（Nelson 氏 2009 の WTFPL の理由を `board-decisions.md` §8.1 の決定の文の隣に置くか・逆側の 0BSD と MIT-0 と同じ段に・30 へ）/ B3（Fontana 氏 2016 の「複雑すぎるので却下が良かった」と、Nelson 氏 2008 の報告の「短すぎて無価値」を同じ段に・30 へ）/ 入口（§10.2 の説明に Boost の承認の勧めと Fontana 氏の出所の文を足せるか・#326 の行・50 へ）。本文は変えない。


## 1.459 準拠法を定めさせない方がよい（Perens 氏 2008）、誰でも使えるライセンスを推してきた（Nelson 氏 2004）、商標は「権利を与えない」の告知の形で足りた（Behlendorf 氏 2004）—— ACD-1.4 の §15.3・§16.3・§11.1 の形に当たる。WTFPL の不承認の委員長の理由には、ライセンスにできる 3 つのことが並んでいた（Nelson 氏 2009-03-19）（2026-11-23）

§1.458 の続き。9b は census の `unquoted-decider` の 1999〜2016 年分 476 通（2026-11-23 の実行。§1.458 の時点は 484 通）のうち、論点の語に当たる 171 通の上位 100 通を読んだ。portfolio-d7（採掘の役）は、同じ `B_TOPICS` の語の当たりの数で 171 通を並べ直し、9b が読んだ上位の外の 78 通（当たりが 1 回の通。順位の境の同点を含めるため 71 通より多く取った）を、写しの file 名と Message-ID で引いて全文で読んだ。写しは 2026-11-23 00:35 JST に `fetch_osi_watch.py --to-cache` で今月と先月を取り直したもので、census は 828 本のうち 828 本を読了・未読 0 のまま（11-22 の写しから byte は変わっていない）。6 通を `rounds/` に置いた。当たりが 0 回の通（305 通）は読んでいない。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Would it be approvable? No.  It serves no purpose.  Yes, a license CAN be used to disclaim warranty, but this one does not.  Yes, a license CAN be used to deny use of a trademark, but this one does not.  Yes, a license can require that you keep its terms constant, but this one does not."* / *"This license does nothing to protect the licensor, and gives the licensees all permissions."* | Russ Nelson 氏 2009-03-19（委員長・WTFPL の不承認の後・`rounds/2009-03-license-review-wtfpl-nelson-three-things-a-license-can-do-observed.txt`） | **両面（B4）。** §1.458 の 03-14 の通（「違反のしようが無いライセンスは存在理由が無い」）より具体的な理由で、ライセンスにできることを 3 つ挙げた。ACD-1.4 は 2 つを持つ —— 保証の否認（§13・責任の制限は §14）と、商標の権利を与えないこと（§11.1）。3 つ目（条項を一定に保つ）は、改変した文をその名で配ってはならないとする §16.4 で、WTFPL と同じ「名を変えれば改変してよい」の型である。**逆側**: 「受け手にすべての許可を与える」は ACD にもそのまま当たり（§10.1）、Nelson 氏の結論の半分は残る |
| *"the WTFPL was written in Europe where you don't seem to be able to put something into the public domain.  So you need a license that effectively does the same."* | Martin Michlmayr 氏 2009-03-16（同じ会話・理事 —— minutes20090304 に Director） | **有利な面（B4）。** パブリックドメインに置けない法域のために、同じ効果のライセンスが要る —— ACD が §4 で予備の許諾を置く理由と同じ。ただし 2009 年の理事会は WTFPL を承認しなかった |
| *"So software that is "public domain" (to use your term) is not certifiable.  This is not intended as a value judgment, merely as a description of what our certification mark is used for."* | Lawrence Rosen 氏 2001-01-23（当時 OSI の法律顧問・`rounds/2001-01-license-discuss-ipl-rosen-public-domain-not-certifiable-observed.txt`） | **両面（B4）。** 承認と認証は、承認されたライセンスの下で配られるソフトウェアに付く。献呈だけでは対象にならず、ACD が承認の対象になりうるのは §4 の予備の許諾があるからだ、という読みを支える。逆に、献呈の部分は OSI の評価の外に在る、とも読める |
| *"It is true that this public domain result doesn't apply outside the U.S. But if you apply a valid open source license to it"* | Rosen 氏 2016-07-22（ARL の提案） | **有利な面（B4）。** 米国でパブリックドメインになる政府の著作に、外国のためにオープンソースのライセンスを重ねよ —— 献呈と予備の許諾を重ねる ACD と同じ形の助言。ただし Rosen 氏が勧めたのは既存の Apache 2.0 で、新しいライセンスではない（B10） |
| *"OSI can not practically get into the business of evaluation of national law, it would be better to require that licenses do not specify choice of law."* | Bruce Perens 氏 2008-03-16（EUPL の審査・`rounds/2008-03-license-review-eupl-perens-no-choice-of-law-observed.txt`） | **有利な面（ACD-1.4 の §15.3）。** ACD-1.4 は *"specifies no governing law and no forum"*。§1.455 の反映に書いた OSL の「国に中立」との違いの逆側に、審査者の側から「定めない」を求めた文が在る。**逆側**: 同じ会話で Nelson 氏は 2008-03-15 に「準拠法は法域の選択にすぎず、無ければ法律家はどの法の下の文書かを知らずに書くことになる」と書いた（要約）。審査者の間で割れている。**さらに Perens 氏本人が翌 03-17 に、承認済みに準拠法を持つものがあるので却下の理由とは言えない、と限った**（§1.460）。§15.3 を支える決める側の文は、理事会の 2023 年の OLL の承認の文（`against-2.md` #254）で、Perens 氏 2008 はその早い版にあたる（2026-11-23 に足した） |
| *"That's why we've pushed hard for licenses which may be reused by anybody.  On the other hand, if somebody insists on a license which cannot be reused, we'll approve it reluctantly."* | Nelson 氏 2004-06-11 / *"reference to a specific project ought to be omitted, otherwise the license would practically be limited to a single use -- a one-way free ticket to proliferation."* Carlo Piana 氏 2015-07-02（TOPPERS の審査） | **有利な面（ACD-1.4 の §16.3・B10）。** ACD-1.4 は *"It is not specific to any project, person, organisation, jurisdiction, or field of endeavour"*。特定のプロジェクトに縛られたライセンスは増殖の種と読まれたが、ACD はその形ではない |
| *"In the 1.0 license, it was phrased as "you must not use our marks".  In an attempt to bring us closer to being compatible with the GPL and LGPL, we changed this in 1.1 to "nothing gives you the right to use".  Thus it was changed from an "additional restriction" as defined by the GPL (and thus incompatible) to a more passive informational notification."* / *"So far, we have not noticed a change in behavior of licensees due to the change of license"* | Brian Behlendorf 氏 2004-09-28（census の決める側の一覧に入る・Apache の経験・`rounds/2004-09-license-discuss-closed-standard-behlendorf-nothing-gives-right-to-marks-observed.txt`） | **有利な面（ACD-1.4 の §11.1・§11.3）。** ACD-1.4 の §11.1 は *"grants no right in any trademark"*、§11.3 は *"it is not a condition upon You"* —— 禁止ではなく告知の形で、Behlendorf 氏が追加の制限にならないとした側に在る。Rosen 氏 2003-03-11 も AFL の同じ形を *"a reminder rather than an order"* と書いた（"Compatibility of the AFL with the GPL"）。告知の形にしても濫用は増えなかった、という実務の観察も付く |
| *"In general, I worry about building trademark-law-type provisions into licenses that are really about copyright"* | Karl Fogel 氏 2014-06-30（NASA の審査の委員会報告・法令が既に禁じることを条に繰り返す必要があるか、と問うた） | **不利な面（B3）。** §11.3 と §11.4 は、法が既に定める限界（偽りの表示・他人の人格権とデータ保護）を条で述べる。告知の形であっても「要るのか」という問いは向く（長さの論点） |
| *"I don't see "better liability disclaimer" a good proxy to assess the worthiness of a new license in terms of non-proliferation."* | Piana 氏 2014-03-12（Public Software License の審査・`rounds/2014-03-license-review-psl-piana-disclaimer-not-a-proxy-observed.txt`） / *"I know of no specific reason (other than desire for elegance) why one could not simply supplement the form disclaimers with additional ones."* Richard Fontana 氏 2014-03-12（同じ会話） | **不利な面（B10）。** 否認は法域に依存する道具で、より良い否認は新しいライセンスの価値の代わりにならない。ACD が既存との差を述べるときに §13 の否認を挙げても重みは無い。差の主張は §8（特許）・§12（人格権）・§3（献呈の構造）に置く |
| *"You really should have a native English speaking lawyer review this license."* / *"if one language license says that you are free to do something, but the other says that you are not, then you are free to do it."* | Nelson 氏 2004-11-26（German Free Software License・`rounds/2004-11-license-discuss-gfsl-nelson-native-english-lawyer-observed.txt`） | **不利な面（B1）・両面（ACD-1.4 の §15.4）。** 英語を母語としない起草者に、英語を母語とする法律家のレビューを求めた。ACD の条文は人間のオーナーの目標・全体方針の下で AI が起草した（`submission.md` §E.1）。人間の母語を AI に帰属させる比較はできない。独立した英語の編集レビューや法的レビューの記録は無く（B1）、レビューの必要性についての示唆は残る。言語の食い違いには「自由な側が勝つ」を勧めた。ACD-1.4 の §15.4 は「英語の文が勝つ」で、§15.1 の「受け手に多く与える読みが勝つ」は英語の文の中の読みにだけ掛かる。訳を頼りにした受け手が、訳の方が広いときに守られない形で、次の版の候補になる |
| *"You said that the license was authored by lawyers in Japan. Does the license exist in an official Japanese language form?"* | Fontana 氏 2015-09-02（TOPPERS の審査・広すぎる免責の語が日本語の法律の語の写しではないかと問うた） | **両面（B1）。** 日本で書かれたライセンスに、審査者は日本語の公式の版と語の対応を尋ねた。ACD は英語で起草し、日本語の公式の版を持たない（ACD-1.4 の §15.4）ので、その問いには「無い」と答えられる。ただし、この回答は AI が起草した英文の明晰さや、独立した英語の編集レビュー・法的レビューの必要性を解決しない。人間の起草者の母語についての問いを、ACD の起草の来歴と同一視しない |
| *"to reject a licence because it is also available in other languages, however, is to say that open source should only be used and distributed by people who understand (and whose lawyers understand and work with) english."* | Rishab Ghosh 氏 2008-03-16（理事として・EUPL の審査） | **有利な面（ACD-1.4 の §16.4 の訳の扱い）。** 訳を持つことは却下の理由にしない、と理事が書いた。ACD-1.4 は訳を名と識別子で配ることを許し、英語の文が勝つと書かせる |
| *"If this were not a legacy license, I would push to replace that with the phrase "one of the following two conditions" just to make it completely clear.  Given that it is legacy (and thus, already in use with that wording), I think a framing paragraph on the OSI page is sufficent."* | Josh Berkus 氏 2015-06-12（TOPPERS の審査） | **不利な面（B3・B2）。** 既に使われている旧来のライセンスには語のぎこちなさを許し、新しいライセンスには「完全に明確に」を求める。ACD は新しく、利用の実績も 1 件なので、明確さの基準は高い側で当たる |
| *"The ultimate purpose of a license is to guide the judge in his or her ruling. If it works for programmers and not for the judge, it doesn't really work."* | Perens 氏 2010-04-05（BSD+1 の審査） | **両面（B1・B3）。** ACD-1.4 の明確さの試作（`ACD-1.4-CLARITY-TRIAL.md` から THIRD まで）は、読み手を裁判所に置く方向の作業で、この基準に答える側に在る。ただし、裁判所の目で読んだのは法律家ではない（B1） |
| *"since the steward of those licenses didn't ask for OSI approval, it did not make much sense to conduct a review and/or approval."* | Mike Milinkovich 氏 2007-07-05（GPLv3 の提出の会話・Microsoft のライセンスを第三者が出した時の扱いを引いた） | **有利な面（B12）。** 審査は steward が求めて行う、という先例の読み（問いの形で書かれた）。ACD の提出は steward であるオーナーが行うので、この型には当たらない |

**読み。** ドシエが 1 文も引いていなかった 2001〜2016 年の決める側の通には、ACD-1.4 の後半の条（§11・§15・§16）の形に直接当たる文が在った。準拠法を定めないこと（Perens 氏）、誰でも使えること（Nelson 氏・Piana 氏）、商標を告知の形で外すこと（Behlendorf 氏・Rosen 氏）は、どれも ACD-1.4 が既に取っている形で、審査者の側から求められていた。WTFPL の不承認の委員長の理由（Nelson 氏 03-19）は、ライセンスにできることとして保証の否認と商標の否定を挙げ、ACD はその 2 つを持つ。

**逆側。** 有利な文の多くは、承認の基準として採られた文ではなく、一人の審査者の意見である。準拠法については同じ会話で Nelson 氏が逆を書いた。WTFPL の理由の後半（「受け手にすべての許可を与える」、同じ通の続きの「パブリックドメインそのものだ」）は ACD にもそのまま当たり、2009 年の理事会は WTFPL を承認しなかった（`board-decisions.md` §8.1）。不利な文 —— 英語を母語とする法律家のレビュー（Nelson 氏 2004）、新しいライセンスに高い明確さ（Berkus 氏 2015）、否認は価値の代わりにならない（Piana 氏 2014）—— は、B1・B3・B10 のどれも動かさず、重さを足す。

**この節が establish しないこと。** Michlmayr 氏の 2009 年の役。Nelson 氏 03-19 の 3 つの「できること」が理事会の決定の理由と同じだったか（決定の文は「パブリックドメインへの献呈と違わない」）。Perens 氏の「準拠法を定めさせない」が、その後の審査で求められたか（2008 年以降の承認に準拠法を持つものは在る）。当たりが 0 回の 305 通に、ACD に当たる文が無いこと。

**反映**: B4（Nelson 氏 2009-03-19 の 3 つの「できること」と、ACD が 2 つを持ち 3 つ目は WTFPL と同じ型であることを `board-decisions.md` §8.1 の §1.458 の段の隣に・Rosen 氏 2001 の「パブリックドメインは認証の対象にならない」と Michlmayr 氏 2009・Rosen 氏 2016 を予備の許諾の理由の側に・cd へ）/ B10（Piana 氏と Fontana 氏 2014 の「より良い否認は価値の代わりにならない」を差の主張の不利な側に・cd へ）/ B1（Nelson 氏 2004 の英語を母語とする法律家のレビューを不利な側に・cd へ）/ B3（Berkus 氏 2015 の新旧の明確さの基準、Fogel 氏 2014 の商標法の型の条への懸念を不利な側に・cd へ）/ 入口（§15.3 の説明に Perens 氏 2008 を、§11.1 の説明に Behlendorf 氏 2004 を、§16.3 の説明に Nelson 氏 2004 と Piana 氏 2015 を足せるか・逆側の Nelson 氏 2008-03-15 を同じ段に・6d へ）/ 1c（§15.4 の「英語の文が勝つ」に、訳と英語が食い違うときは受け手に多く与える側が勝つ、を足す案 —— Nelson 氏 2004 の勧め・5e へ送った。**5e の読み（2026-11-23）: 変えない** —— 訳は誰でも作れるので、第三者の誤訳が Dedicator の与えるものを広げうる。Dedicator 自身が出した訳と食い違う場合だけを拾う形を、1.5 の試作の候補として 5e が記録する）。本文は変えない。

## 1.460 「前例」という語は悪い、承認が誤りなら繰り返すと期待するな（Nelson 氏 2008）—— 0BSD と MIT-0 の承認を ACD の支えに使う議論に当たる。公式の日本語の版があるなら英語の版だけは承認しない（Fontana 氏 2015・理事会の議論の報告）—— ACD-1.4 の §15.4 の形はこれに当たらない（2026-11-23）

§1.459 の続き。census の `unquoted-decider` の 1999〜2016 年分のうち、`B_TOPICS` の語に 1 回も当たらない 305 通を、語の幅を広げて（保証・責任・商標・訳・法域・準拠法・撤回・表示・承認・却下・基準・OSD・定義・条件・制限・再許諾・明確さ・あいまい・起草・範囲・推奨・黙示の許諾・契約）当て直し、当たりが 4 回以上の 48 通を全文で読んだ（portfolio-d7）。5 通を `rounds/` に置いた。当たりが 3 回以下の 257 通は読んでいない。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Precedent is a bad word to use.  It applies to a system of courts where one may appeal to a higher court to overturn a decision.  If we've approved a license with a dubious feature, and you think that you can use that approval to slide that dubious feature into another license, then your approval request will be dismissed WITH PREJUDICE."* / *"Translation: if we've made a mistake, don't expect us to repeat it."* | Russ Nelson 氏 2008-05-26（委員長・Iggy Wanna Licence の審査・`rounds/2008-05-license-review-iggy-nelson-precedent-is-a-bad-word-observed.txt`） | **不利な面（B4・B10）。** ACD が WTFPL の不承認（`board-decisions.md` §8.1）への答えに、0BSD（2015）と MIT-0（2020）の承認を挙げるのは、承認の前例を論拠にする形である。委員長は、疑わしい特徴を前例で通そうとする提出を退けると書いた。`rounds/README.md` の 2024〜2026 年の行（「前例を論拠にするな」）と同じ向きの、16 年早い文。**逆側**: 0BSD と MIT-0 は「疑わしい特徴」として承認されたのではなく、理事会が採決で承認した（§8.6）。前例の主張を「同じ型が承認された」ではなく「理事会が同じ論点を考えた上で承認した」と書けば、この文は当たりにくい |
| *"we wouldn't want to approve an English language version of a license (even if 'official') if there is also an official non-English counterpart license that has not specifically undergone OSI review, because of the potential for confusion and the possibility of substantive deviation from the Japanese-language license text."* | Richard Fontana 氏 2015-09-14（委員長・*"The OSI Board discussed the submission of the TOPPERS license"* と書いて理事会の議論を伝えた・`rounds/2015-09-license-review-toppers-fontana-official-japanese-counterpart-observed.txt`） | **有利な面（ACD-1.4 の §15.4・§16.4）。** 日本で書かれたライセンスに、理事会は公式の日本語の版があるかを問い、あるなら英語の版だけは承認しないとした。ACD-1.4 は英語の文だけが権威で（§15.4）、訳は便宜で英語が勝つと書かせる（§16.4）。審査されない公式の非英語版は存在しない、と提出の文で先に述べられる。**逆側**: ACD の条文は AI が起草したものであり、人間の起草者の母語を共有するという類推はできない（§1.459）。英語を正文と定めるだけでは、記録の無い独立した英語の編集レビューや法的レビューを補えない |
| *"In my opinion, if there is no statement in a license about trademarks then the assumption should be there is no trademark license. Some licenses, like the Apache license, say the same thing expressly, to avoid any question (I think a good practice)."* / *"trademark law allows the resale of genuine product without any kind of license. So in the open source context, I should be able to take unaltered software and state on my website and in advertising materials that I am distributing the genuine software."* | Pamela Chestek 氏 2013-09-20（のちの委員長・BeanBooks の審査・`rounds/2013-09-license-discuss-beanbooks-chestek-trademark-good-practice-observed.txt`） | **有利な面（ACD-1.4 の §11.1・§11.2）。** 商標の権利を与えないと明文で書くのを「良い慣行」とした。§11.1 はこの形。商標法が許す真正の品の表示を契約で禁じる条を OSD 違反と読んだのに対し、§11.2 は名指しの参照（何であるか・どこから来たか・誰が作ったか）を制限しないと明記する。§1.459 の Behlendorf 氏 2004 と同じ側の、後の委員長の文 |
| *"Since OSI has approved licenses with choice of law, I can't say it's reason for rejection of the license, but I still want to register my own objection."* | Bruce Perens 氏 2008-03-17（EUPL の審査・§1.459 の 03-16 の通の翌日・`rounds/2008-03-license-review-eupl-perens-choice-of-law-not-grounds-observed.txt`） | **§1.459 の逆側（ACD-1.4 の §15.3）。** 前日に「準拠法を定めさせない方がよい」と書いた同じ人が、承認済みに準拠法を持つものがあるので却下の理由にはならない、と自分の意見を限った。§15.3 を有利にする文は、Perens 氏の個人の意見と、理事会の 2023 年の OLL の承認の文（*"it does not believe that choice of law provisions are necessary or advisable in open source licenses"*・`against-2.md` #254）である。後者が決める側の文で、Perens 氏 2008 はその早い版にあたる |
| *"Certainly they would not accept a license specific to a product or company, as the Sleepycat license is, any longer."* | Perens 氏 2008-05-26（Iggy Wanna Licence の審査・`rounds/2008-05-license-review-iggy-perens-not-specific-to-product-observed.txt`） / *"This is item #8 of the Open Source Definition, "License Must Not Be Specific to a Product"."* Allison Randal 氏 2015-07-26（理事・TOPPERS の審査） | **有利な面（ACD-1.4 の §16.3）。** §1.459 の Nelson 氏 2004・Piana 氏 2015 と同じ向き。ACD は特定のプロジェクト・人・組織に結びつかない |
| *"Other licenses are poorly written, self-contradictory, or impractical. Those aren't in the OSD either, but it's OSI's duty to reject them rather than inflict them on the user community."* | Perens 氏 2009-02-17（TGPPL の審査・`rounds/2008-12-license-review-tgppl-trademark-rule-observed-4of8.txt` の中に引用の形で在り、分析の文書は引いていなかった） | **不利な面（B3・B10）。** OSD に書かれていない理由（既存に比べた有用さ・利用者の費用・起草の質）で却下するのが OSI の務めだ、と OSD の起草者が書いた。§1.458 の Nelson 氏・Prabhakar 氏・Phipps 氏の「適合の外の理由」と同じ向き |
| *"the Board approves licenses based on (1) input from the community, (2) the recommendation of the Chair, and (3) our own readings of the license and the Open Source Definition (to which we are ultimately accountable)."* | Michael Tiemann 氏 2007-06-29（会長として・GPLv3 の提出への返信） | **両面（B1・提出の手順）。** 2007 年の承認の 3 つの入力。リストの議論（1）が薄いとき、委員長の勧め（2）と理事の読み（3）の比重が上がる。沈黙の経路（`REVISION-PROTOCOL.md` §3.6 分岐 B）では、ドシエは（3）の読み手に向けて書く方が効く |
| *"Most of the work of the license-discuss committee is to help people get the best open source license they can within the strictures of their goals.  So, to that end, do you wish to temporarily withdraw your license approval request, with the understanding that it's currently approvable but potentially improvable?"* | Nelson 氏 2004-12-27（OZPLB の審査） | **両面（提出の手順）。** 承認できるが改良できる提出に、委員長は一時の取り下げを勧めた。2023 年の理事会の *"argument without revision"* の却下（`board-decisions.md` §4a）とは逆の向きの、早い時期の扱い。ACD が審査中に指摘を受けたときは、取り下げて直すか、直した版で応えるかの選択がある |
| *"The second sentence, however, because it is a restatement of part of paragraph (c), leaves you open to confusing interpretation.  (The GPL has also been criticized for defining things in subtly separate ways in separate sentences.)"* / *"if you define a term like that, you should capitalize the word "Software" and use it as a defined term thereafter.  Be consistent."* | Lawrence Rosen 氏 2002-08-01（当時 OSI の法律顧問・SHPTRANS の逐条の指摘） | **不利な面（B3）・1.5 の方針の根拠。** 同じことを別の文で言い直すと解釈が割れる、定義語は一貫させよ。ACD-1.4 の「Section N states a limit … it is not a condition upon You」の型の文（§11.3・§11.4 ほか）は、同じ趣旨を条ごとに言い直す形で、この指摘が向く。5e の 1.5 の方針 (A)「語を増やさない明晰化」の根拠として送った。**逆側**: Perens 氏 2010-04-05 は *"A lot of the fat in the GPL is there to help explain the license to non-attorneys"* と書き、説明の語は長さとして許された |

**読み。** 語の幅を広げて当てた通には、ACD-1.4 の §11・§15・§16 の形をさらに支える決める側の文が在った —— 商標を告知の形で書くのを良い慣行とした後の委員長（Chestek 氏 2013）、公式の非英語版がある時は英語版だけを承認しないとした理事会の議論（Fontana 氏 2015）、製品に特定のライセンスはもう受け入れない（Perens 氏 2008・Randal 氏 2015）。

**逆側。** 最も重いのは Nelson 氏 2008 の「前例」の文で、ACD が WTFPL の不承認に 0BSD と MIT-0 の承認で答える形に直接当たる。Perens 氏 2009 は OSD の外の理由（有用さ・起草の質）での却下を OSI の務めとした。§1.459 の §15.3 の有利な行は、Perens 氏本人が翌日に「却下の理由にはならない」と限っていた（§1.459 の表の行を直した）。

**この節が establish しないこと。** Nelson 氏 2008 の「前例」の文が、その後の委員長に引き継がれたか（2024〜2026 年の「前例を論拠にするな」は別の人の文）。TOPPERS の公式の日本語版の有無の結末。当たりが 3 回以下の 257 通に、ACD に当たる文が無いこと。

**反映**: B4（Nelson 氏 2008 の「前例は悪い語」を `board-decisions.md` §8.1 の 0BSD・MIT-0 の段の不利な側に、前例の主張を「理事会が同じ論点を考えて承認した」の形に書き直す案と同じ段に・cd へ）/ B10（Perens 氏 2009 の「OSD の外の理由で却下するのは務め」を §1.458 の「適合の外の理由」の段へ・cd へ）/ against #254（§15.3 の段に、Perens 氏 2008-03-16 を早い版として、03-17 の「却下の理由にはならない」を同じ段に・cd へ）/ 入口（§15.4 の説明に、理事会が 2015 年に公式の日本語版の有無を問うたことと ACD に公式の非英語版が無いことを、§11.1 に Chestek 氏 2013 を足せるか・確定の PR（3864）の後・cd へ）。本文は変えない。

## 1.461 「効果を持たせない語なら置くな」（Chestek 氏 2020）—— ACD-1.4 の「Section N states a limit … it is not a condition upon You」の型の文に当たる。同じ人が翌年に問うたのは「その句は許諾の条件か」で、ACD はその問いに条ごとに先に答えている（2026-11-23）

§1.460 の続き。2017〜2023 年の census の `unquoted-decider` のうち、§1.257・§1.258 が読んだのは論点の語（`B_TOPICS`）に当たった通で、CAL の審査の分は §1.259 の前後で読んだ。portfolio-d7 は CAL の外で論点の語に 1 回も当たらなかった 272 通を、§1.460 と同じ広い語で当て直し、当たりが 4 回以上の 68 通を全文で読んだ。5 通を `rounds/` に置いた。当たりが 3 回以下の 204 通は読んでいない。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"If the words aren't meant to have any effect, they shouldn't be there. The only thing that can happen is that the words will be used in ways that create unintended consequences, so it's best just not to have them at all."* / *"My point was to demonstrate that it is quite difficult to write even a simple license. I see no benefit to this license even if you adopted all my suggestions; there are many well-accepted, commonly used permissive licenses and I don't see this one as ever reaching a point where it is an improvement on them."* | Pamela Chestek 氏 2020-12-26（委員長として署名・OIN License の審査・`rounds/2020-12-license-review-oin-chestek-non-operative-words-observed.txt`） | **不利な面（B3・B10・B1）。** ACD-1.4 には、条の効果を述べ直す文が多い（§11.3・§11.4 の「Section N states a limit of the Dedication's reach; it is not a condition upon You」、§16.4 の「Both provisos are conditions upon distributing the text, not upon any use of the Work」）。効果を持たせない語は意図しない帰結を生むだけだ、という読みはこの型に向く。後半は B10 そのもので、単純な許容型のライセンスにも「既存より改善になる点まで届かない」と書いた。**逆側**: 次の行 |
| *"The question was whether the phrase in the 3D license is a condition on the copyright grant or not. If it is a condition, then the copyright license terminates on a licensee's failure to act lawfully, which, as you agree, is a violation of OSD 6."* | Chestek 氏 2021-06-09（3D Slicer の審査・同じ日の license-discuss の通を license-review へ転送した形・`rounds/2021-06-license-review-3d-slicer-chestek-condition-question-observed.txt`） | **有利な面（ACD-1.4 の §10・§11.3・§11.4）。** 同じ人が翌年、条の文が「許諾の条件か否か」を書かないことを問題にした。ACD-1.4 の「it is not a condition upon You, and Section 10.1 is unaffected by it」は、効果の無い語ではなく、まさにこの問いへの答えを本文に置く文である。前の行と合わせると、説明の文は「条件か否か」を決める働きを持つときに置き、持たないときは置かない、という基準になる。この基準で条の述べ直しを当てる試作は、1 冊目の `ACD-1.4-CLARITY-TRIAL.md` §4.1 で既に行い、局所で曖昧さを消す文として残した（5e・反映の欄） |
| *"In my license, intentionally, only the licensor makes promises! Among the licensor promises in my license is that restricted or illegal uses are not the responsibility of the licensor, and this provision is expressly NOT a license condition to which the licensee agrees."* | Lawrence Rosen 氏 2021-06-09（同じ会話・AFL/OSL の §15 の起草者として・`rounds/2021-06-license-review-3d-slicer-rosen-only-licensor-promises-observed.txt`） | **有利な面（ACD-1.4 の §5・§10.1）。** 承認された AFL/OSL は「約束するのは licensor だけ」の一方的な形で書かれ、条件でない文を条件でないと書いた。ACD の §5 の不行使の約束は Dedicator 自身の行為についての約束で、§10.1 は受け手に条件を課さない。同じ形の承認された先例。**逆側**: 同じ会話で McCoy Smith 氏 2021-06-08 は *"unnecessary clauses aren't themselves a violation of the OSD (if they were, well, the list would be a lot smaller"* と書き、不要な文は違反ではないが不要だという読みを残した（引用の撇号は写しでは ? に化けている） |
| *"Legacy approvals must meet the same standard (OSD conformance and guarantee of software freedom) that non-legacy submissions are subject to. But I believe that in the legacy case we should be somewhat more forgiving about what may seem like relatively bad, informal or amateurish drafting, unless the license crosses some threshold of non-clarity. That's mainly because I believe we have higher standards around open-ish license drafting quality today than we had ~15 years ago"* | Richard Fontana 氏 2019-05-17（LBNL BSD の旧来の承認・`rounds/2019-05-license-review-lbnl-fontana-higher-drafting-standards-observed.txt`） | **不利な面（B3・B1）。** §1.459 の Berkus 氏 2015 と同じ線を、のちの理事が明文で書いた。新しいライセンスの起草の質の基準は、旧来の承認より高い。ACD は新しい |
| *"I don't see a choice of law provision as biased in favor of either individuals or big companies. It's just takes one variable out of the very complicated equation."* / *"Couldn't it empower the small individual by allowing them to make a choice in their own favor? Without it, doesn't the private individual licensor end up not knowing under what country's laws they might be sued?"* | Chestek 氏 2022-12-12（Open Logistics License の審査・`rounds/2022-12-license-review-oll-chestek-choice-of-law-empowers-individual-observed.txt`） | **§15.3 の逆側（ACD-1.4 の §15.3）。** 理事会の 2023 年の承認の文（*"does not believe that choice of law provisions are necessary or advisable"*・`against-2.md` #254）の 3 か月前に、当時の委員長は準拠法を置かないことで個人の licensor が不利になりうる、と問うた。ACD の Dedicator は個人である。同じ会話で Bradley Kuhn 氏 2022-12-11 は *"Good FOSS license drafters resist the temptation"*、Carlo Piana 氏 2022-12-14 は公衆向けのライセンスで準拠法に頼らない、と逆を書き、Smith 氏 2021-02-16（Ritchey の審査）は準拠法の条を *"should generally be disfavored"* とした。理事会の文はこの議論の後に出た |
| *"by insisting on byte-identical licenses, we can make it easier for people to automate a check for claims of open-source approval."* | Russell Nelson 氏 2020-03-05（PHP License 3.01 の旧来の承認） | **有利な面（ACD-1.4 の §16.4）。** 名と識別子が一つの固定の文を指す、という §16.4 の規則は、byte で同じ文を求める理由と同じ側に在る |
| *"submitters who take that criticism to heart and respond, or alter their license in response have a higher success rate."* | Smith 氏 2018-10-17（SSPL の審査） | **両面（提出の手順）。** `board-decisions.md` §4a の *"argument without revision"* の却下と同じ向きの観察。5e の 1.5 の方針 (C)（審査の指摘に直した版で応える）の根拠 |

**読み。** 2017〜2023 年の決める側の通は、起草の質を承認の要素として扱う線（Chestek 氏 2020・Fontana 氏 2019）を強める。その中で、ACD の説明の文には両方の向きの文が当たる —— 効果の無い語は置くな（Chestek 氏 2020）と、条件か否かを書け（Chestek 氏 2021・Rosen 氏 2021）。

**逆側。** 準拠法を置かないこと（§15.3）には、理事会の 2023 年の文の前に、当時の委員長自身が個人の licensor の不利を問うていた。§1.459 と §1.460 で積んだ有利な文（Perens 氏 2008・理事会 2023）は、この問いを消さない。Chestek 氏 2020 の B10 の文（単純な許容型にも既存より改善の点が無い）は、ACD が既存との差を述べる責任を重くする。

**この節が establish しないこと。** Chestek 氏 2020 の「効果の無い語」の基準が、ACD-1.4 のどの文に当たるかの全数（条ごとの当て直しは 1.5 の作業）。Chestek 氏 2022 の問いに理事会の 2023 年の文が答えたものか。当たりが 3 回以下の 204 通に、ACD に当たる文が無いこと。

**反映**: B3（Chestek 氏 2020 の「効果の無い語は置くな」と、Chestek 氏 2021・Rosen 氏 2021 の「条件か否かを書け」を同じ段に・Fontana 氏 2019 の「新しいライセンスの起草の基準は高い」を Berkus 氏 2015 と同じ段に・cd へ）/ B10（Chestek 氏 2020 の「単純な許容型にも改善の点が無い」・cd へ）/ against #254（§15.3 の段に、Chestek 氏 2022-12-12 の「個人の licensor が不利になりうる」を逆側として、Kuhn 氏・Piana 氏・Smith 氏を同じ段に・cd へ）/ 1c（ACD-1.4 の「Section N states a limit … not a condition」型の文を、Chestek 氏 2020 と 2021 の 2 つの基準で当てる案を 5e へ送った。**5e の読み（2026-11-23）: 同じ試作は `ACD-1.4-CLARITY-TRIAL.md` §4.1（F2 の試作 (b)・§10.5 へまとめて −72 語）で既に当てて退けている**（反例 1: §11.1 末文は errata E7 を閉じる文、反例 2: §11.3 は偽りの表示の禁止を条件と読む余地をその場で閉じる）。Chestek 氏 2021・Rosen 氏 2021 は、§11.3・§11.4・§16.6 の述べ直しを「置く側」に置く根拠として足す。1.4 に残る述べ直しは、条件か否かの曖昧さを局所で消す働きを持つものだけ、が 5e の結論）。本文は変えない。

## 1.462 いまの審査者が、2024〜2026 年にドシエの引いていない通で書いていたこと —— 法律家のレビューは提出の要件で、リストの法律家に頼るのは数えない（Smith 氏 2024）、前例は論拠にならない（Piana 氏 2025・Perens 氏 2025）、意図は本人の言葉どおりに取る（Chestek 氏 2025）（2026-11-23）

§1.461 の続き。census の `unquoted-decider` の 2024〜2026 年分 166 通のうち、§1.211 の前後と `review-readings-2.md` の 2024〜2026 年の節で読んだ会話（AI への審査の手順の適応・MIT-I・新しいライセンスの事前の相談）を除いた 157 通を、論点の語と §1.460 の広い語で点数づけし、点が 5 以上の 70 通を全文で読んだ（portfolio-d7）。引用の尾（"On … wrote:" より下）は切った。6 通を `rounds/` に置いた。点が 4 以下の 87 通は読んでいない。この帯の発言者は、いまの審査で発言の多い人（Chestek 氏・Piana 氏・Smith 氏・Berkus 氏・Sado 氏。役職は通ごとに書く）と、OSD の起草者（Perens 氏）である。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"I don't see any indication (which is a requirement of submission <https://opensource.org/licenses/review-process/> ) that this was reviewed by a lawyer"* / *"I think a lot of the drafting issues here could be addressed by having some sort of legal review on this license (and I don't think submitting it to the list in the hope that the lawyers on the list will do the legal review ought to count)."* | McCoy Smith 氏 2024-01-29（2025 年の通では理事として署名している・SADL への意見の求め・`rounds/2024-01-license-discuss-sadl-smith-legal-review-requirement-observed.txt`） | **不利な面（B1・重い）。** 法律家のレビューを提出の要件と読み、リストの法律家に頼ることを数えない、と書いた。ACD には法律家のレビューが無く（B1）、`license-discuss` への投稿は意見を求める形である。Piana 氏 2024-10-10（Berkeley Artistic License）も *"All in all the license does not seem to have been checked by a lawyer, nor that there is any mention of a legal review. Could you please clarify?"* と同じ要件を引いた。**逆側（決める側の文）**: 委員長の Pamela Chestek 氏が 2024-12-18（`license-review`・Public Benefit Zero Copyright License の会話・opensource.org の宛名）に *"To be clear, we do not require review by a lawyer, only recommend it."* と書いた —— 「OSI は事前の法律家のレビューを要求する」と書いた参加者への訂正である（2026-11-23 に足した）。`review-rules.md` §1.141 は、法律家の分析の要件が 2007 年に提出の手順から外れたことと、少なくとも 23 件の提出がレビューの不在を自ら述べたことを記録している。いまの review-process のページの文言でこれがどう書かれているかを、提出の前に取り直して確かめる（B1 の行の作業） |
| *"It is kindest to the developers to give them a license that is the product of a legal professional, because of the greater probability that it will perform as expected when a judge interprets it"* / *"We have real experience, for example Larry Wall's first Artistic license was interpreted as a dedication to the public domain by a judge."* / *"The only purpose of the license is to be parsed by a judge in enforcement. Of course if you don't want that to ever happen, you can use a dedication to the public domain."* / *"Suppose, for example, that your code is used to train a neural network, and within the network it does not exist in any recognizable binary or source-code form"* / *"you don't mention severance, and what the effect of it should be."* | Bruce Perens 氏 2024-01-29（同じ会話・`rounds/2024-01-license-discuss-sadl-perens-legal-professional-observed.txt`） | **両面（B1・B4・ACD-1.4 の §6・§15.2）。** 法律家の作ったライセンスを勧める（B1・不利）。一方で、執行を望まないなら献呈を使え、と献呈を正当な選択として挙げた（B4・有利）。ACD は献呈そのもので、執行の条件を持たない。Perens 氏が新しいライセンスの穴として挙げたもののうち、学習への使用（ACD-1.4 の §6）と分離可能性（§15.2）を ACD は持つ。**逆側**: 同じ通の結びは *"I would generally ask people not to contribute a new one unless it's really revolutionary"*（B10） |
| *"Finally, as it has been stated many times before, prior approval of similar language cannot be used as an argument to have another license approved. At most, it can serve as a discussion point. But there is no stare decisis here."* / *"the intent of the drafter bears little to no weight in the interpretation of a legal instrument that is offered for the use of the many"* … *"unless -- and this is a notable exception -- if it is expressly stated that one sought goal is against the OSD."* | Carlo Piana 氏 2025-02-24（census の決める側の一覧に入る・MGB 1.0 の審査・`rounds/2025-02-license-review-mgb-piana-no-stare-decisis-observed.txt`） | **不利な面（B4・B10）・§1.460 の補強。** Nelson 氏 2008 の「前例は悪い語」（§1.460・`board-decisions.md` §8.6 の (6)）を、いまの審査者が 17 年後に同じ向きで書いた。Perens 氏 2025-11-05 も *"OSI has approved some licenses that they regret, and thus makes it explicit that what they have approved previously is not a justification for approving a present license."* と書いた。0BSD と MIT-0 の承認は「議論の点」にはなるが論拠にはならない、と読むのがいまの審査者の読みである。**逆側**: Piana 氏は前例を *"a discussion point"* として認めている。ACD の文書が 0BSD を「理事会が同じ論点を考えて承認した」の形で引くなら、この読みの範囲に収まる |
| *"But when you insist that your intention is */not /*to grant all rights necessary, I am inclined to take you at your word, which means your license should not be approved."* | Pamela Chestek 氏 2025-03-13（委員長・MGB 1.0 の 2 回目の出し直し・`rounds/2025-03-license-review-mgb-chestek-take-you-at-your-word-observed.txt`） | **両面（提出の手順・ドシエ全体）。** 審査者は提出者の書いた意図を本文の読みより重く取りうる。Smith 氏 2025-02-24 も、提出者が述べた意図を承認の判断に入れるべきだと書いた。ACD のドシエは本文の外で多くの意図を述べる。意図が「すべての権利を与える」側に一貫していれば有利に働く。ドシエのどこかに「この権利は与えない」と読める文があれば、本文がどうであれ不利に働く。ACD-1.4 の §11.4 が「与えない」と書くのは Dedicator が持たない他人の権利で、OSD が求める権利ではない、とドシエ全体で書き分けておく必要がある |
| *"I am personally not impressed by the idea that someone offers a new license not for using it as copyright holder, but just to offer a new variant or license in case some projects wanted and have been advised to adopt it. Until there is some appetite by actual projects, submitting it appears to be nothing but an intellectual exercise, not meeting the bar for eliciting the attention of OSI and approve it."* | Piana 氏 2025-05-28（Tiwaz License の審査・`rounds/2025-05-license-review-tiwaz-piana-intellectual-exercise-observed.txt`） | **不利な面（B2）・一部は有利。** 著作権者として自分で使わずに出す新しいライセンスを「知的な演習」と呼んだ。ACD はオーナーが自分の著作物（このリポジトリ）に適用して使っている —— 「著作権者として使う」の側には在る。ただし「実際のプロジェクトの関心」は 1 件（B2）で、この文はそこに当たる |
| *"For example, the definitions use the phrase "refers to." That's open-ended language"* … *"The standard language construction of a definition is to use the word "means,""* / *"There is a principle in contract interpretation that when you use different words it's because you meant it to have different meanings."* / *"If you need to have all these separate grants, then they should to be written in parallel structure so the reader can easily see how they fit together."* | Chestek 氏 2025-07-19（The Better Attribution License・`rounds/2025-07-license-review-better-attribution-chestek-drafting-conventions-observed.txt`） | **有利な面と点検の表（B3）。** 委員長が起草の型を 3 つ挙げた。ACD-1.4 の定義（§1.1〜§1.10）はすべて *"means"* で書かれている（`grep` で確かめた）。語の一貫と許諾の並びの構造は、1.4 の明確さの試作が当てた面である。この 3 つを 1.5 の点検の表に入れる候補として 5e へ送る |
| *"The disclaimers are not made "conspicuous" as that term is defined in UCC 2-316"* … *"most newer open source licenses try to adhere to this requirement (most by using ALL CAPS"* | Smith 氏 2025-12-05（ModelGo Attribution License） | **有利な面（書体）。** ACD-1.4 の §13.1・§13.2・§14.1 は大文字。§13.3・§14.2 は大文字でなく、顕著性の法的要件の充足は別途評価が要る（`submission-reference.md` §4c・2026-11-30 訂正） |
| *"License-Review is not a place to "develop new paradigms", it's a place to review & approve nearly-ready license drafts."* / *"If you wanna hash out what kinds of things could be theoretically put in a public domain "license", that's better placed in license-discuss."* | Josh Berkus 氏 2024-12-19（census の決める側の一覧に入る・Public Benefit Zero Copyright License） | **有利な面（提出の順序）。** パブリックドメインの「ライセンス」の議論は `license-discuss` で、と書いた。ACD が 1.0 を `license-discuss` へ出し、計画の段 6b で 1.4 の新しい語を `license-discuss` へ出してから `license-review` へ進む順序は、この切り分けに合う |
| *"I am concerned that BlueOak only specifies "infringe that contributor's copyright". Since copyright and moral rights are two different rights, I believe that in the case of BlueOak's clause, the right to exercise moral rights is reserved to the original right holder. This is only an interpretation under Japanese law."* | Shuji Sado 氏 2024-03-14（Blue Oak への問い・**2026-11-24 の訂正**: Sado 氏は決める側ではない —— Open Source Group Japan の代表で、census の `DECIDERS` が誤って入れていた。この行の重みは参加者の文）/ *"there are a LOT of licenses that don't have a specific provision for moral rights. Most of them, really. Blue Oak isn't special."* Berkus 氏 2024-04-08 | **両面（B8・ACD-1.4 の §12）。** 日本法の下で人格権が許諾の外に残る、という読みを、日本のオープンソースの団体の代表が出した。ACD は §12 で人格権を扱う —— この問いに答える側に在る。逆側は Berkus 氏の「ほとんどのライセンスは人格権の条を持たない」で、§12 は差にはなるが要件ではない |

**読み。** いまの審査者は、起草の質と法律家のレビューを提出の前提として扱い（Smith 氏 2024・Piana 氏 2024）、前例を論拠としない（Piana 氏 2025・Perens 氏 2025）。§1.460 の Nelson 氏 2008 の「前例」の文は、いまの審査者の読みと同じ向きだった。有利な側では、ACD-1.4 は委員長が挙げた起草の型（定義を *"means"* で書く）と、Smith 氏が挙げた書体の慣行（否認を大文字で書く）に沿う箇所を持ち、Perens 氏が新しいライセンスの穴として挙げた面（学習・分離可能性）を持つ。

**逆側。** B1 は、この帯の文で重くなった —— 法律家のレビューを「提出の要件」と読む審査者がいる。Perens 氏の献呈への言及は有利に読めるが、同じ通は「本当に革命的でなければ新しいライセンスを出すな」で結ばれる。Chestek 氏 2025 の「意図を本人の言葉どおりに取る」は、ドシエの量そのものを危険にする —— ドシエのどの文も意図の表明として読まれうる。

**この節が establish しないこと。** いまの review-process のページが法律家のレビューを要件として書いているか（Smith 氏の読み）。Chestek 氏の「言葉どおりに取る」が、本文の外の文書（ドシエ）にまで及ぶ基準か。点が 4 以下の 87 通に、ACD に当たる文が無いこと。

**反映**: B1（Smith 氏 2024 の「法律家のレビューは提出の要件・リストの法律家は数えない」と Piana 氏 2024 を不利な側に、§1.141 の 2007 年の要件の外れを逆側に、review-process のページの取り直しを作業として・cd へ）/ B4（Piana 氏 2025 と Perens 氏 2025 の「前例は論拠にならない」を `board-decisions.md` §8.6 の (6) に足す・逆側は Piana 氏の「議論の点にはなる」・cd へ）/ B2（Piana 氏 2025 の「著作権者として使わない新しいライセンスは知的な演習」と、ACD はオーナーが自分の著作物に使っていることを同じ段に・cd へ）/ 入口（Chestek 氏 2025 の「意図を本人の言葉どおりに取る」—— ドシエと入口の文に「この権利は与えない」と読める文が無いかの点検・6d へ。**6d の点検（2026-11-23・1.4 確定後の main）: clean** —— REVIEWERS・LICENSES/README・LICENSE・llms-full・README・ADOPTING を "not granted / grants no / does not cover / reserve" の語で当て、「与えない」と読める文は §16.1 の notice の形（§11.1・§11.4 と一致・"reserved" と "not granted" の見かけの食い違いは against #115 が E12 で閉じた）と、llms-full の rounds/ の範囲の注（§2.7 と一致）の 2 種類だけだった）/ 1c（Chestek 氏 2025-07-19 の起草の型 3 つ（"means"・語の一貫・許諾の並び）を 1.5 の点検の表の候補に・5e へ）。本文は変えない。

## 1.463 決める側でない参加者が、献呈と予備の許諾について書いていたこと —— 「CC0 がオープンソースのライセンスなのは後半の予備の許諾のおかげだ」（Moen 氏 2012）と「別の献呈と予備の許諾を足すのは増殖だ」（Tzeng 氏 2012）。Chestek 氏（委員・元委員長）は PUWL の本文の ChatGPT の文の目的を問うた（2025）（2026-11-23）

§1.462 までの census は「決める側」の差出人（`DECIDERS`）に限られる。portfolio-d7 は、決める側でない差出人の通のうち、ドシエ（`LICENSES/` の文書と `rounds/` のすべて）と 8 語連鎖が 1 つも重ならない 60 語以上の通で、献呈の語（public domain・dedicat・CC0・Unlicense・waive）に当たるもの 385 通を、予備の許諾・人格権・特許・学習の語で点数づけし、上位 45 通を全文で読み、続けて 91〜140 位の 50 通も読んだ（全 508 か月の写し・2026-11-23・46〜90 位の 45 通も読んだので計 140 通）。4 通を `rounds/` に置いた。残る 245 通は読んでいない。この人たちは承認を決めないので、文の重みは決める側の文より軽い。審査の場で同じ論点がどう扱われてきたかを知るために読んだ。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"CC0 is _not_ a simple PD declaration, but rather a PD declaration with a safety fallback to a simple permissive licence for jurisdictions and circumstances in which for whatever reason the PD declaration clause doesn't work.  (There are good reasons why that fallback needs to be there.)"* / *"Thus, it is an open cource licence because of the second half.  (It is also a _licence_ because of the second half.)"* | Rick Moen 氏 2012-01-02（`license-review`・CC0 の提出の直前の会話・`rounds/2012-01-license-review-four-corners-moen-cc0-fallback-observed.txt`） | **有利な面（B4・ACD-1.4 の §3・§4）。** 献呈だけの文は問題を抱えるが、予備の許諾を持つ CC0 は後半のおかげでオープンソースのライセンスだ、と読んだ。ACD の §3（献呈）と §4（予備の許諾）の並びは、この読みの形である。Brendan Hickey 氏 2020-03-29（Unlicense の旧来の承認）も *"CC0 anticipates jurisdictional issues and contains a fallback grant of rights. Without this, no one can actually rely on Unlicense."* と書いた。`board-decisions.md` §8.1 の「WTFPL との違いは、ライセンスとして書かれていること」と同じ線 |
| *"your suggestion that the OSI back a completely different PD dedication with license fallback means adding to the license proliferation problem.  I'd argue against it unless you can get CC and the FSF to adopt it as well since CC0 exists and is being used in practice."* | Nigel Tzeng 氏 2012-02-27（`license-review`・CC が CC0 の提出を取り下げた直後・`rounds/2012-02-license-review-cc0-withdrawal-tzeng-new-pd-dedication-proliferation-observed.txt`） | **不利な面（B10・重い）。** ACD はまさに「CC0 とは別の、予備の許諾を持つ献呈」で、この文は ACD の型そのものに当たる。CC と FSF が採らない限り反対する、という条件は ACD には満たせない。**逆側**: 同じ年に CC0 は特許の留保で承認に至らず取り下げられた（`review-precedents.md` §1.138）。ACD は §8 で特許を明示に許諾するので、「CC0 があるから要らない」の前提の CC0 は OSI の一覧に無い。この差（特許）が、ACD が B10 で述べられる唯一の確かな差である（`board-decisions.md` §8.6 の逆側 (4)） |
| *"There is, as yet, no hip, pithy license that contends with all the major strains of the intellectual property virus by name.  Writing one ain't easy."* | Kyle Mitchell 氏 2016-12-02（弁護士・のちの Blue Oak の起草者・React の特許の会話・`rounds/2016-12-license-discuss-react-mitchell-all-ip-by-name-observed.txt`） | **両面（B10・B3）。** 知的財産の主な種類を名指しで扱う簡潔なライセンスはまだ無い、と書いた。ACD は著作権・特許・データベース権・人格権を名指しで扱う（§1.5・§7・§8・§12）—— この空白に当たる側に在る。**逆側**: Mitchell 氏の言う *"pithy"*（簡潔）に ACD は当たらない（B3）。3 年後に同氏らが出した Blue Oak は短い許容型で、人格権を扱わない（§1.462 の Sado 氏 2024） |
| *"What's the purpose of the ChatGPT statement?"* | Pamela Chestek 氏 2025-10-16（委員・元委員長・PUWL への意見・`rounds/2025-10-license-discuss-puwl-chestek-chatgpt-statement-observed.txt`）/ 起草者の答え（2025-10-31）は *"The ChatGPT statement is included purely for transparency."* … *"If it is generally considered unnecessary, I can remove it"* | **両面（B14）。** ライセンスの本文に置いた AI の起草の開示の文について、同氏はその目的を問うた。起草者は透明性のためと答え、要らないなら外すと書いた。その後の通（2026-01-27 まで）で、この点への追加の言及は無い。ACD は AI の起草の開示を本文ではなく提出の文書に置く（ACD-1.4 の本文に AI の起草を述べる文は無い・`grep` で確かめた）—— 本文に効果の無い文を置かない側（§1.461 の Chestek 氏 2020）と同じ向き。**逆側**: これは開示を本文に置くことへの問いで、開示そのものへの答えではない。B14（モデレーターの AI 起草の投稿の拒否）は別の場の別の規則で、この通は触れない |
| *"The "public domain" is a very bad way to protect recent creations and make it available and usable by the public, if you're not a national government with legislative power."*（Philippe Verdy 氏 2008-03-06）/ *"many people trying to promote 'public domain dedications' (present company excluded) just are seeking magic tools to make legal impediments go away"*（Moen 氏 2013-08-22） | 参加者（決める側でない） | **不利な面（B4・語調）。** 献呈を「法の障害を消す魔法の道具」と見る懐疑は、リストに長く在る。Moen 氏 2012-01-03 は Unlicense の否認の段を、献呈で権利を手放した者が否認を「条件」として課せるのか、と批判した（`against-2.md` #321 の Nelson 氏 2002 と同じ論点）。ACD の §13 は条件ではなく（§10.1）、§4 の予備の許諾の下でも否認は文として残る、と答えられるが、#321 の論点はそのまま残る |

**続き（91〜140 位の 50 通・2026-11-23）。** 多くは §1.463 の上の表と同じ論点の繰り返しで（パブリックドメインは国によって作れない・献呈した者は否認を課せるか・米国政府の著作の扱い）、新しい論点は 4 つだった（46〜90 位から 1 つ、91〜140 位から 3 つ）。(0) Moen 氏 2016-12-12 *"There was a wide consensus that CC0 is very clearly OSD-compliant."* と 2018-10-16（CC の代表が取り下げたのは、特許の文の議論の最中だった）—— CC0 の取り下げは却下ではなかった、という参加者の証言（有利・B4。逆側は理事会の 2012-03-07 の *"Recommend disapprove, due to clause 4a"*・REVIEWERS の "Why CC0 stopped" の行）。(1) Seth David Schoen 氏 2000-03-08 *"Since last year the OSI has accepted source code in the public domain as Open Source."* —— 上の表の Rosen 氏 2001-01-23（法律顧問）の「パブリックドメインは認証の対象にならない」と食い違う参加者の文で、どちらが当時の OSI の扱いかは確かめていない。(2) Stuart Langley 氏 2020-05-14（Unlicense の審査）*"The only option is to license sufficient rights.  Without a license, even if the author does not assert copyright, their heirs might."* —— ドイツ法で譲渡も放棄もできないとき、許諾だけが残る。ACD-1.4 の §4 が献呈と独立に立つ理由と同じ（有利・B4）。(3) Casey Rodarmor 氏 2012-07-02 *"My ideal license would be Apache 2.0, but with the sub-clauses in the redistribution section removed."* —— 表示の条件を持たず、責任の制限・否認・特許の許諾を持つライセンスを求めた参加者の通で、ACD の組み合わせを求めた 1 件の記録である。**逆側**: 同じ組み合わせを単独で `license-discuss` に出した 0BSD-P は、2026-10 に「特許を放棄するのと同じ」と言われ 5 日で取り下げられた（`against-2.md` #276）。1 件の希望は需要の証拠にならない（6d の条件 (3)・盛らない）。

**読み。** 献呈に予備の許諾を付ける形は、決める側でない参加者の間でも「ライセンスになる理由」として読まれていた（Moen 氏 2012・Hickey 氏 2020）。一方で、その形の新しい文を足すこと自体が増殖だ、という文も同じ年に在った（Tzeng 氏 2012）。

**逆側。** Tzeng 氏の文は ACD の型に正面から当たり、CC と FSF の採用という条件は ACD に満たせない。ACD が答えられるのは、CC0 が特許の留保で OSI の一覧に無いという事実と、§8 の明示の特許許諾だけである。Mitchell 氏の文の有利な半分（すべての知的財産を名指す）は、不利な半分（簡潔でない）と対になる。

**この節が establish しないこと。** これらの参加者の読みが決める側に採られたか。Chestek 氏の問いが AI の開示への否定的な評価か（問いの形で、評価は書かれていない）。献呈の語に当たる 385 通のうち読んでいない 245 通に、ACD に当たる文が無いこと。Schoen 氏 2000 の「OSI はパブリックドメインのコードをオープンソースとして受け入れてきた」が当時の扱いだったか。

**反映**: B10（Tzeng 氏 2012 の「別の献呈と予備の許諾は増殖」を不利な側の先頭に、逆側に CC0 の特許の留保と §8・cd へ）/ B4（Moen 氏 2012・Hickey 氏 2020 の「予備の許諾がライセンスにする」を `board-decisions.md` §8.1 の段の有利な側に・cd へ）/ B14（Chestek 氏 2025 の PUWL の ChatGPT の文への問いと、ACD が開示を本文の外に置くこと・cd へ）/ against #321（Moen 氏 2012-01-03 の Unlicense の否認の段への批判を同じ論点の補強として・cd へ）。本文は変えない。

## 1.464 census の決める側の照合を直すと現れた 17 本 —— 「なぜ別のライセンスが要るのか、法律家に相談せよ」（Perens 氏 1999）、「理解」ではなく能動態の明示の許可で書け（Perens 氏 1999）、「自分と食い違うライセンスは全体の執行力を疑わせる」（Perens 氏 1999）（2026-11-23）

census の `DECIDERS` は差出人の表示名を大文字小文字を区別して照らしていたため、表示名がアドレスだけ（`bruce at perens.com (bruce at perens.com)`）、小文字（`Josh berkus`）、名だけ（`carlo at piana.eu (Carlo)`）、MIME 符号化の決める側の通、約 224 通が落ちていた（portfolio-d7 が 2026-11-23 に発見・修正は機械層 fc の PR 3896・PR 3885 の載せ直し）。fc の修正（PR 3896・`is_decider()` が From の MIME を解き、名前か本人のアドレス 12 個で照らす）で一覧を作り直すと、候補は 828 本から 847 本になり、読了 830・未読 17 本だった。portfolio-d7 はその 17 本の決める側の通（約 7,900 語）を全文で読んだ。あわせて、照合を直すと新しく現れる unquoted-decider の通 43 通（Berkus 氏 21・Perens 氏 13・Piana 氏 3・Rosen 氏 4 ほか）を同じ広い語で点数づけし、3 回以上の 9 通を全文で読み、続けて残る 34 通も全文で読んだ（43 通すべて）。15 本は 1999〜2001 年の `license-discuss` で主に Perens 氏の通（2001 年の 1 本は Rosen 氏）、1 本は 2010 年の `license-review`（DiBona 氏・Perens 氏）、1 本は 2016 年のリストの事務の会話である。新しい論点は無く、B1・B3・B10 の既にある読みに重さを足す。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"Can you please explain why you feel it is necessary to produce yet another license?  Will none of the existing licenses, even several of them offered in parallel, let you do what you wish?"* / *"It doesn't look as if you're a lawyer. I'm afraid you are going to need to consult one to craft an _enforcable_ license of this degree of complexity."* | Bruce Perens 氏 1999-04-30（"Please help me out"） | **不利な面（B10・B1）。** OSD の起草者が最初期に新しいライセンスの提出者へ求めた 2 つ —— 既存で足りない理由と法律家の関与。§1.462 の Perens 氏 2024 と同じ文が 25 年前に在った |
| *"My main criticism is that some of the language is _oblique_ and should be phrased as a "permission" rather than an "understanding". The license is meant to be executed by programmers, not attorneys, and thus should be as clear and unambiguous as possible."* / *"Licenses should not be written in the passive voice. As copyright holder you are dispensing permissions, not passively participating in understandings."* | Perens 氏 1999-07-13（Zeratec Public License）・1999-06-16（Ftwalk）も同じ | **両面（B3・1c）。** ACD-1.4 の許諾の文は能動態で、主語が許可を与える（*"The Dedicator grants You …"*）。一方で「Section N states a limit … it is not a condition upon You」型の文は、許可ではなく説明の形である（§1.461）。1.5 の点検の表（5e）に「許可の文は能動態か」を足す候補 |
| *"When a licensor contradicts himself in this way, it puts the enforceability of the entire license in question, and also makes people reluctant to accept the license because of an ambiguity which might eventually have to be resolved up in court."* | Perens 氏 1999-09-10（"agreement to comply"） | **不利な面（B3）・`against.md` #114 の補強。** 前文と条の食い違い（#114 の Chestek 氏 2025 の *"internally contradictory"*）が、ライセンス全体の執行力を疑わせる、という同じ線の早い文 |
| *"Also, if you ever go to court about a license, you have less text for the court to interpret."* | Perens 氏 1999-07-14（Zeratec） | **不利な面（B3）。** 短いほど裁判所が解釈する文が少ない。ACD-1.4 は長い |
| *"Software licenses are not jokes."* … *"If you expect a court to take your license seriously when someone misuses your software, you should be precise, unambiguous, and legally appropriate.  Consult a lawyer if you want your license to be taken seriously."* | Lawrence Rosen 氏 2001-04-22（当時 OSI の法律顧問・tomsrtbt license） | **不利な面（B1）。** 法律家の相談を、真剣に扱われる条件として挙げた。同じ通は *"why don't you use one of the already-approved licenses listed on the OSI website?"*（B10） |
| *"For that matter, as a member of this committee, if there are criteria other than the below for evaluating licenses, I would like to know about them:"* / *"1. Is legally valid/rigorous"* / *"2. Complies with OSD"* / *"3. Is significantly different from existing licenses"* / *"4. Has a substantiated use case"* / *"Those are all of the criteria that I'm aware of."* | Josh Berkus 氏 2017-10-24（委員会の委員として・"resolving ambiguities in OSD"・表示名が "Josh berkus" で census の照合から漏れていた通・`rounds/2017-10-license-review-ambiguities-berkus-four-criteria-observed.txt`）/ 返信に Richard Fontana 氏（同日）*"I'd argue another one is "Is sufficiently clear and understandable", though that is closely related to 1 and 2."* | **両面（B1・B2・B3・B10 を 1 つの表に）。** 委員が自分の知る承認の基準を全部挙げた、ドシエに無かった一覧である（`rounds/` の 2 つの受領文に引用の形で在ったが、分析の文書は引いていなかった）。ACD に当てると: 1（法的に有効・厳密）は法律家のレビューの不在（B1）、2（OSD）はドシエの逐条の適合、3（既存と大きく異なる）は B10 で ACD が確かに言えるのは §8 の特許と献呈の構造、4（裏づけのある用途）は B2 で利用 1 件、Fontana 氏の 5（十分に明確）は B3。**入口の表との対応（6d の判断で新しい表は置かない・2026-11-23）**: `REVIEWERS.md` の "The case, and the strongest thing against each part of it" と "The published standard for new licences" の表で、1 は "It is reviewable" の行と "grammatically and syntactically clear"（"not drafted by a lawyer" を自ら述べる）、2 は "Every possible variation … must meet the OSD" と記録の表の "Refusal"、3 は "The gap is real" と "fill a gap"、5 は "grammatically …" と "Ambiguity … material effect" が受ける。**欠けは 4**: 「裏づけのある用途」は "Anyone can adopt it" の反対側の "One adopter" として不利な側にだけ在り、なぜこの作品に要るか（機械生成物を含む作品の権利の不確かさ・§9）を述べる肯定の行が無い。6d が行を足すことに賛成し（左は用途だけ、右は "substantiated" に正面から当てて実証が作者の 1 件だけと書き、盛らない）、入口の編集は cd が受けた。**逆側**: 2017 年の一委員の一覧で、委員会の規則ではない。Fontana 氏は同じ週（2017-10-26）に、OSI は OSD を文字どおりにだけ当てるのではなく *"existing community norms and expectations"* で見ると書いた |
| *"can you explain what the first project you have in mind for this license is?  I ask that for two reasons, (1) it enables us to better picture how the license would be used, and (2) this committee doesn't want to approve a license with no confirmed users."* | Berkus 氏 2017-10-24（同じ日・License Zero Reciprocal の審査・"Josh berkus" で漏れていた通・`rounds/2017-10-license-review-lzrpl-berkus-no-confirmed-users-observed.txt`） | **不利な面（B2・重い）。** 基準 4（裏づけのある用途）を、委員が同じ日に「確かな利用者の無いライセンスは承認したくない」と具体にした。ACD の利用者は作者自身の 1 件（このリポジトリ）で、作者以外の確かな利用者は 0（`.github/ISSUE_TEMPLATE/acd-use.yml` の表明も 0）。**逆側**: 「最初のプロジェクトは何か」の問いには答えられる —— このリポジトリである。2015 年の FPL（0BSD）は使われる前に 8 対 0 で承認された（`board-decisions.md` §8.6） |
| *"we allow any number of licenses, it only matters that _one_ of them is an Open Source license."* | Perens 氏 1999-08-02（"Is this license open source?"） | **有利な面（B4）。** 複数の許諾のうち 1 つがオープンソースであれば足りる。ACD の §3（献呈）と §4（予備の許諾）は 1 つの文書の 2 つの足場で、少なくとも §4 が単独で OSD を満たすように書かれている —— この読みの形に当たる |

**読み。** 照合の漏れで見えていなかった通は、1999 年の Perens 氏の審査の文が中心で、既に読んだ後年の文（§1.459〜§1.462）と同じ基準を最初期に述べていた。新しい論点は無い。

**逆側。** この 17 本の読みは、どれも B1・B3・B10 を重くする向きで、有利な文は Perens 氏 1999-08-02 の 1 つだけだった。

**この節が establish しないこと。** fc の修正は名前の照合を大小文字の区別のまま残し、アドレス 12 個を足した（短い姓の誤検出を避けるため）。12 個の外のアドレスで書いた決める側の通がまだ在るかは確かめていない。portfolio-d7 が手元で大小文字を区別せずに照らした値（候補 848）とは 1 本違う。fc の一覧で unquoted-decider は 1195 → 1236 通（+41）で、d7 が手元の照合で読んだ 43 通との 2 通の差は照らしていない。

**反映**: B1（Perens 氏 1999-04-30・Rosen 氏 2001-04-22 の「法律家に相談せよ」を、§1.462 の Smith 氏 2024・Piana 氏 2024 と委員長 Chestek 氏 2024-12-18 の「要求はしない、勧めるだけ」と同じ段に・cd へ）/ B3（Perens 氏 1999-09-10 の「自己矛盾は全体の執行力を疑わせる」を `against.md` #114 の補強として・cd へ）/ 入口（Berkus 氏 2017 の基準 4 "Has a substantiated use case" を受ける肯定の行を "The case" の表に・cd へ・6d 了承）/ 1c（Perens 氏 1999 の「許可の文は能動態で」を 1.5 の点検の表の候補に・5e へ。**5e の読み（2026-11-23）**: 1.4 の許可の文の受動態 16 文のうち許す者が書かれていないのは §6.1 だけで、THIRD §15.45 の 9 巡目が既に当て、行為者は文脈で一つに決まる。能動にする案は読みの分岐を閉じず語も減らさないので 1.5 の方針の規則 1 では入らない —— 点検の観点の表に「当てた・立たない」として載せる）。本文は変えない。

## 1.465 ACD の条の主題の語（計算利用・モデルの出力・データベース権・人格権・偽りの帰属・データ保護）で全期間を当て直した 42 通 —— 「GDPR は単独の法であってライセンスの条項ではない」（Perens 氏 2019）は ACD-1.4 の §11.4 の形に当たる（2026-11-23）

§1.464 までの採掘は census の候補・決める側の未引用の通・献呈の語の通を対象にした。portfolio-d7 は、差出人を問わず、ドシエ（`LICENSES/` の文書と `rounds/` のすべて）と 8 語連鎖が 1 つも重ならない 60 語以上の通のうち、ACD-1.4 の条の主題の語（computational use・TDM・machine learning・model output・sui generis・database right・moral rights・false attribution・publicity・personality right・data protection・GDPR）に 2 回以上当たる通を全 508 か月から数えた。**42 通しか無かった** —— ドシエはこれらの主題の通をほとんど引き終えている。42 通のうち決める側の 6 通と、ACD の論点に近い決める側でない 3 通（Duan 氏 2 通・Langley 氏 1 通）の計 9 通を全文で読んだ。 **2026-11-24 の訂正**: 「決める側の 6 通」には Shuji Sado 氏 2023-11-01 が入っている。census の `DECIDERS` が Sado 氏を決める側に入れていたためで、Sado 氏は OSI の委員でも理事でもない（Open Source Group Japan の代表・`review-readings.md` の §1 の記録・6d の指摘）。決める側は 5 通、決める側でない参加者は 4 通である。表の Sado 氏の行の読みは変わらないが、重みは参加者の文である。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"GDPR is stand-alone law, not an Open Source license provision. I do not in general object to user protections like GDPR existing *as law,* just as I do not object to any number of laws that I *would *object to if they were instead made terms of an Open Source license."* | Bruce Perens 氏 2019-07-05（CAL の会話・データの持ち運びを条件にすることへの返信） | **有利な面（ACD-1.4 の §11.4）。** データ保護は法が定め、ライセンスの条項にしない、という OSD の起草者の線。ACD-1.4 の §11.4 は、データ保護法・プライバシー・パブリシティの下での許可を与えないことを「届く範囲の限界であって条件ではない」と書き、受け手に義務を課さない —— この線の内側に在る。**逆側**: 同じ会話で Luis Villa 氏は、GDPR を支える多くの人がデータの扱いの制約を自由を増すものと見ている、と書いた。ACD はその立場を条項にしないので、データの扱いの保護を求める読み手には何も与えない |
| *"I think Thorsten's objection is based on France's moral rights. Perhaps we could suggest that the Unlicense contain a statement saying "In France, the concept of moral rights prohibits me from giving up my copyright in this work. Therefore, in France, this license gives you co-ownership of the copyright.""* | Russell Nelson 氏 2020-05-13（Unlicense の旧来の承認の会話） | **両面（B8・ACD-1.4 の §12）。** 人格権がパブリックドメインへの献呈の障害になることを、かつての委員長が承認の場で問題として受け取った。ACD は §12 で人格権の放棄・不行使の約束・同意を条で扱う —— この問いに条で答える側に在る。**逆側**: Nelson 氏の案（共有の著作権を与える）は法の上で確かめられた手段ではなく、承認の基準として採られてもいない。§12 が各国でどう働くかは `QUESTIONS-FOR-COUNSEL.md` の問いのまま |
| *"I am not saying it fails the OSD. I am just saying that, as an "Open" model license, 1.1 looks more aggressive than MIT. As a developer, I would avoid models under it."* | Moming Duan 氏 2026-08-31（ModelGo の起草者・OpenMDW 1.1 の審査・著作権の請求でライセンスが終わる条への意見） | **有利な面（ACD-1.4 の §10.4）。** 承認の審査中の AI のライセンスに、著作権の請求で許諾が終わる条が「MIT より攻撃的」と言われた。ACD-1.4 の §10.4 はどの許諾もどんな理由でも終了させない。**逆側**: 決める側の文ではなく、別の AI ライセンスの起草者の意見である |
| *"Japanese copyright law allows the use of unlicensed copyrighted material for AI training, and it is written most clearly in the world."* | Shuji Sado 氏 2023-11-01（AI 業界が Open Source の定義を認めた例として・松尾研の Weblab-10B が「Open Source」の語の誤用を認めた件） | **両面（ACD-1.4 の §6）。** 日本では著作権法が学習のための利用を許す。ACD の §6 の計算利用の明示の許可は、日本では法が既に許すことを重ねて述べ、法がそう定めない国で効く。起草者が日本にいることと §6 の要否の関係を、審査者が問いうる。**逆側（有利）**: 同じ通は、AI の開発者も「Open Source」の定義に従うようになった例として OSI の定義の重みを述べている |

**読み。** ACD の条の主題で全期間を当て直すと、ドシエが引いていない通は 42 通しか残っていなかった。読んだ通は、ACD-1.4 の §11.4（データ保護を条件にしない）と §10.4（終了しない）の形を支える側と、§12（人格権）・§6（日本での学習の許し）に問いを向ける側に分かれた。

**逆側。** 有利に読める 2 つ（Perens 氏 2019・Duan 氏 2026）は、前者は個人の意見、後者は決める側でない。

**この節が establish しないこと。** 主題の語に 1 回だけ当たる通（2 回の閾値の下）に ACD に当たる文が無いこと。42 通のうち読まなかった 33 通（多くは 1999〜2010 年の Verdy 氏の通）に新しい論点が無いこと。

**反映**: B8（Nelson 氏 2020 の「人格権は献呈の障害」を §12 の説明の有利な側に、Nelson 氏の案が法の手段として確かめられていないことを同じ段に・cd へ）/ 入口（§11.4 の説明に Perens 氏 2019 の「データ保護は法、ライセンスの条項ではない」を足せるか・cd へ）/ 1c（Sado 氏 2023 の「日本の著作権法は学習を明確に許す」—— §6 が日本で重ねて述べることの逆側を、1.5 の逐条の §6 の行に・5e へ）。本文は変えない。

## 1.466 1.5 の試作 T135（黙示の排除）と T136（perpetual）、前文の経験の言明に当たる審査者の文 —— 「与えていないものを与えないと言う必要は無い」（Chestek 氏 2022）、献呈と特許の否認では黙示の許諾（estoppel）が立たないかもしれない（Perens 氏 2012）、承認済みの BSD+Patent と EPL-2.0 は同じ型の文を持つ（2026-11-23）

5e の 1.5 の試作に、我々の読みではなく審査者の文を当てる採掘（6d・5e と合わせた向き）。全 508 か月の決める側の通のうち、黙示の許諾・"no other rights"・"except as expressly"・estoppel・完全合意の語に当たる 76 通を数え、ドシエの分析の文書と重ならない 55 通の、その語の段落と前後の段落を読んだ（portfolio-d7）。**読み方の限定**: 語の段落と前後だけを読み、通の全文は読んでいない（§1.463 までと違う）。引く文はすべて通の全文で前後を確かめた。

| 発言 | 誰が | 1.5 の試作への当たり方 |
| :-- | :-- | :-- |
| *""Under no circumstances will anything in this Section 3 be construed as granting, by implication, estoppel or otherwise, a license to any patent for which the respective Contributors have not granted patent rights when they submitted their respective Contributions." What is this sentence designed to do? The grant clause defines the grant (patents that read on the contribution or the whole work at the time of contribution). It's not necessary to say that there is no grant of what is not granted."* | Pamela Chestek 氏 2022-07-04（Open Logistics License の審査・2024 年に委員長として署名している） | **T135 への反例（重い）。** 黙示の排除の文そのものを「何のための文か」と問い、許諾の条が範囲を決めるので要らない、とした。T135 は §11.4 の網羅の言い切りを *"It gives nothing by implication beyond what its words give."* に置き換える —— 置き換えた先の文がこの問いに当たる。§1.461 の Chestek 氏 2020「効果を持たせない語なら置くな」と同じ人の同じ線 |
| *"It does seem that an explicit disclaimer of patent grant, and abandonment of copyright rather than provision of a license, do not add up to equitable estoppel regarding patents."* / *"Were CC to add specific language, it would probably apply across more jurisdictions than any implication."* | Bruce Perens 氏 2012-02-17・2012-02-20（CC0 の審査・"estoppel explained"） | **T135 への反例（中）・ACD-1.4 の §8 への支え。** BSD や MIT には許可の外観から特許の黙示の許諾（equitable estoppel）が立ちうるが、献呈と特許の否認の組み合わせでは立たないかもしれない、だから明示の文が要る —— §8 の明示の特許許諾を支える。一方で T135 の「黙示には語が与える以上を与えない」は、§8 の届かない請求項について、BSD や MIT なら立ちうる黙示の許諾まで外すと読まれる余地がある（CC0 の 4(a) の特許の否認と同じ型の批判の入口）。Perens 氏 2025-11-03 も「BSD には estoppel による黙示の特許許諾があると多くの資格ある人が考える」と書いた（§1.462） |
| *"Except as expressly stated above, no rights or licenses from any copyright holder or contributor is granted under this license, whether expressly, by implication, estoppel or otherwise."* | McCoy Smith 氏 2017-03（BSD+Patent の提出文・2017 年に承認） / *"Except as expressly stated in Sections 2(a) and 2(b) above, Recipient receives no rights or licenses to the intellectual property of any Contributor under this Agreement, whether expressly, by implication, estoppel or otherwise."* Mike Milinkovich 氏 2017-06（EPL-2.0 の提出文） | **T135 への支え。** 承認された許容型＋特許のライセンス（BSD+Patent）と EPL-2.0 は、黙示の排除の文を持つ。T135 の型は承認済みの型の中に在る。**逆側**: 両者は「明示に述べたもの以外」を外し、自分の許諾の範囲に掛ける。ACD は献呈の上に置くので、Perens 氏の言う estoppel の土台（許可の外観）が弱く、§8 の外の黙示を外す効果は BSD+Patent より重い。前例は論拠にならない（§1.462 の Piana 氏 2025） |
| *"Nigel Tzeng suggested substituting a more general disclaimer (for example " No other express or implied licenses are granted")"* … *"even those sorts of disclaimer don't necessarily preclude an implied license being found (at least in the US, per the Transcore decision and certain progeny)."* | Smith 氏 2016-01（BSD+Patent の審査） | **両面（T135）。** 黙示の排除の文も、米国では黙示の許諾の認定を必ずしも止めない。T135 の文の効果は法域で違う —— 置いても置かなくても結果が同じになりうる、という Chestek 氏 2022 の「要らない」の側にも、「置いても害は小さい」の側にも読める |
| *"The infringer won't be able to defend himself by arguing he has an implied license, because the AFL contains an express exclusion of trademarks from the license grant.  All the provision does is promote clarity of the scope of license."* | Lawrence Rosen 氏 2003-03-11（AFL の起草者） | **支え（ACD-1.4 の §11.1）・T135 とは別。** 明示の除外は黙示の許諾の抗弁を止める、範囲の明確さのため —— 1.4 の §11.1（商標の権利を与えない）はこの形で、T135 の一般の黙示の排除とは別の、名指しの除外である |
| *"The grant of the copyright license is "for the terms of the copyrights" but the term of the patent grant is not stated. I don't think it's necessary to state a term since the grant is perpetual, but having two clauses that say something different invites challengers to find some distinction between the two."* | Chestek 氏 2022-07-04（同じ通） | **T136 への当たり（採らない判断の支え）。** 2 つの許諾の期間を違う語で書くと、違いを探す余地を生む。ACD-1.4 の §4.1 と §8.1 はどちらも *perpetual* で揃っている。T136（*perpetual* を権利の存続期間に結ぶ・+17 / +35 語）は、§3.2 の *"for the full term for which the Covered Rights would otherwise subsist"* と §4.1 の語を近づけるが、§8.1 との並びを崩す。採らない判断（5e・2026-11-23）と同じ向き |

**前文の経験の言明への反例（5e の優先 (2)・2026-11-23）。** ACD-1.4 の前文は *"And dedications to the public domain either withhold patent rights expressly or say nothing about them at all"* と書く。リストには、特許を扱う献呈が論じられた記録が在る —— Engel Nyst 氏 2013-08-24（`license-discuss`・"Unlicense CC0 and patents"）*"Custom Dedication: Open Source is a modified CC0 that addresses the patent rights issue. (there are more differences than just strike "or patent")"*、同氏 2013-11-17 *"there is work out there to fix CC0 adding to it a waiver of patents rights"*、Joe Kua 氏 2014-12-04 *"I wish to release my software in public domain including giving explicit patent grants. Is Public Domain Customized a good license to choose ?"*（`review-readings-2.md` §1.243 はこの会話の Woolley 氏の返信を読んだが、前文の言明とは突き合わせていなかった）。**逆側（前文が立つ読み）**: 前文の第 1 段落は *"The legal tools in common use were drafted …"* で始まり、言明は普及した道具についての文と読める。Public Domain Customized は普及しておらず、OSI にも出されていない。**ただし文は "dedications to the public domain" を限定なしの全称で書く**ので、審査者が「特許を扱う献呈は在る」と言えば外れる。1.5 の候補（限定を足す +3〜4 語）か 1.4 の errata かは 5e と cd へ送った。PUWL（2025-10-08 *"added a patent part"*）も候補だが、その部分が許諾か終了の条だけかは確かめていない。

**5e の読み（T135・2026-11-23）**: Chestek 氏 2022 の「要らない」と Perens 氏 2012 の estoppel は、T135 の前の文（1.0 から在る *"It reaches nothing else"*）にも同じく当たる —— 旧文も網羅の言い切りで黙示の許諾を外していたので、射程は同じ。T135 はこの点を悪くせず、BSD+Patent・EPL-2.0 と同じ型の 1 文に寄せて −15 語。委員長の *"What is this sentence designed to do?"* には「§8.4 が意図して限った特許の許諾を、黙示で広げさせないため」と答えるのが筋で、入口に置く候補（cd へ）。

**読み。** T135 には、承認済みの型（BSD+Patent・EPL-2.0）という支えと、委員長の「要らない」（Chestek 氏 2022）と、献呈では黙示の特許許諾が立ちにくいという読み（Perens 氏 2012）からの反例が、同じ重さで在る。T136 を採らない判断は、2 つの許諾の期間を同じ語で揃えよという Chestek 氏 2022 の線に合う。

**逆側。** 支えの 2 例はどちらも自分の許諾の範囲に掛ける文で、献呈の上に置く ACD とは土台が違う。反例の Chestek 氏 2022 は OLL の特許の条の 1 文への問いで、§11.4 のような範囲の総括の文に同じ問いが向くかは確かめていない。

**この節が establish しないこと。** 黙示の排除の文が、どの法域で黙示の特許許諾の認定を止めるか（Smith 氏 2016 は米国では止めないことがあると書いた）。語の段落の外に、この 55 通が別の論点を持つこと。

**反映**: 1c（T135 の節の「審査者の文」の欄へ: 支え = BSD+Patent 2017・EPL-2.0 2017・Smith 氏 2016 の「置いても害は小さい」の側、反例 = Chestek 氏 2022「与えていないものを与えないと言う必要は無い」・Perens 氏 2012 の estoppel・Smith 氏 2016 の「止めない」の側。T136 の節の「審査者の文」の欄へ: Chestek 氏 2022 の「2 つの許諾の期間を違う語で書くな」・5e へ）/ against #330（T136 の perpetual の段に Chestek 氏 2022 の同じ文を・cd へ）/ 1c（前文の *"dedications to the public domain either withhold patent rights expressly or say nothing"* に限定を足す 1.5 の候補・5e へ。**5e の判断（2026-11-23）**: 1.0 から同じ文なので errata に次の番号で記録し、1.5 の試作で *"dedications to the public domain in common use"*（+3 語）を出す）。本文は変えない。

## 1.467 「条件か非条件かは、どちらかへ明確な語で解け」（Piana 氏 2024）、「条件を意図するときは明示で書く」（Dolan 氏 2026）—— ACD-1.4 の §16.4 末文の「条件は本文の頒布に掛かり、Work の使用には掛からない」に当たる（2026-11-23）

5e の優先 (3)。ACD-1.4 の §16.4 末文 *"Both provisos are conditions upon distributing the text, not upon any use of the Work (Section 10.5)."* が、条件の形で書いて次の文で引っ込めるように見えうるか（cd の指摘）を、審査者の文で当てた。全 508 か月の決める側の通のうち、"not a condition"・"condition of/on the license"・covenant と condition の区別・ライセンスの名の語に当たる 43 通を数え、ドシエの分析の文書と重ならない 30 通の該当段落と前後を読んだ（§1.466 と同じ読み方の限定）。**2026-11-24 の訂正**: その時の census の `DECIDERS` は、決める側でない Sado 氏・Dolan 氏（OpenMDW の steward・Linux Foundation）・Wheeler の名（別人 2 人）・Oliver 氏を含んでいた（機械層 fc が PR 4011 と PR 4016 で外した）。43 通・30 通はその照合での数で、下の表の Dolan 氏の行は決める側の文ではない。

| 発言 | 誰が | ACD-1.4 の §16.4 末文への当たり方 |
| :-- | :-- | :-- |
| *"If it is read as a non-permission (nothing in this license and license grant permits you to breach into xyz rights of privacy and no terms can be construed as consent to use data in such respect) I think it keeps the grant separated from the rights and my tentative position is that it is respectful of OSD."* / *"If it is a condition to the grant, I am afraid it would fall within the "ethical licenses" conundrum. I would therefore suggest to resolve the possible controversial interpretation with clearer wording in either direction."* | Carlo Piana 氏 2024-10（Accountable Resolver License の審査） | **支え。** 条件か非条件かの曖昧さは「どちらかへ明確な語で」解け、と審査者が勧めた。§16.4 末文は、2 つの但し書きが何への条件で何への条件でないかを名指す —— この勧めに答える形である。同じ通の「許可しないことの表明なら OSD を尊重する」は ACD-1.4 の §11.4（データ保護・プライバシーの限界）の形にも当たる |
| *"Where this license family intends a condition, it says so expressly."* | Michael Dolan 氏 2026-09（OpenMDW の審査・**提出した側の steward**（Linux Foundation）が自分のライセンスの族について書いた文で、審査者の文ではない —— 2026-11-24 に訂正） | **支え（弱い）。** 条件を意図するところでは明示で書く、という承認の審査に出た提出者の書き方。§16.4 末文は条件である所を条件と書き、そうでない所をそうでないと書く |
| *"if they are drafted in a way that they are unambiguously non-legally binding, they probably would be"* | McCoy Smith 氏 2020-12（OIN License の審査・法的に拘束しない文が OSD を満たしうるか） | **支え（弱い）。** 拘束しないことが曖昧でなく書かれていれば足りる、という読み |
| *"I found the Apache v2 interesting, because it says "Subject to the terms and conditions of this License, each Contributor hereby grants to You ..." So one can argue that this means everything in the license is expressly a condition."* | Pamela Chestek 氏 2014-09（"Sublicensing"） | **反例側（形の問題）。** 許諾を「条件に従って」と書くと、全部が条件と論じられうる。ACD-1.4 の §4.3 と §8.2 は許諾が *"subject to no condition"* だと書き、§10.1 で条件を課さないと書く —— この危険の外に在る。ただし §16.4 の *conditions* の語は、本文の頒布についての条件として、ACD の中で唯一「条件」を名乗る所で、その範囲が広く読まれない限定（*"upon distributing the text"*）が要る —— 末文はその限定を持つ |
| *"There's a case to be made that even a call-out -- that is not a condition of the license -- that specified uses, or users, are bad, or shouldn't use the software, violates OSD 5 and/or 6."* | Smith 氏 2020-02（倫理の前文の議論） | **当たらない（記録として）。** 非条件と書いても、使用や使用者を悪いと名指す文は OSD 5・6 に当たりうる。§16.4 の但し書きは本文の名と識別子についてだけで、使用も使用者も名指さないので、この型に入らない |

**読み。** §16.4 末文は、Turner 氏 2020 の「条件の形で書いて次で引っ込める」に見えるより、Piana 氏 2024 の「条件か非条件かをどちらかへ明確な語で」に答える形と読める材料が強い（Dolan 氏 2026 の「条件は明示で書く」は提出者の文で、重みは低い）。

**逆側。** Chestek 氏 2014 の「条件の語は広く読まれうる」は、末文の *conditions* の語そのものに向く。支えの 3 つはどれも ACD のような献呈ではなく、条件を持つライセンスの審査の文である。

**この節が establish しないこと。** 30 通の該当段落の外の論点。Turner 氏 2020 の文脈（§16.4 に当たると読んだのは cd）を、この節は読み直していない。

**反映**: 1c（§16.4 末文の 1.5 の扱いへの審査者の文 —— 支え = Piana 氏 2024・Smith 氏 2020-12（Dolan 氏 2026 は提出者の文・弱い）、形の注意 = Chestek 氏 2014。**5e の判断（2026-11-23）: 変えない** —— 末文は Piana 氏 2024 の「どちらかへ明確に」に答える形（条件の対象＝本文の頒布、対象外＝Work の利用を 1 文で分ける）と読み、1.5 の試作の §2 の点検の表に「変えない」で入れた（採掘は d7））。本文は変えない。

## 1.468 「版 1 の利用者に版 2 への移行を強いる」のが問題（Nelson 氏 2004）、「or later」には公式の版を決める権威が要る（Berkus 氏 2024）—— ACD は以降の版の仕組みを持たない（B12 の有利な側）。前文は「ライセンスの一部でないと明示した序文」の形（Nyst 氏 2013）（2026-11-23）

§1.464〜§1.467 の採掘で読んだ通のうち、まだ節に置いていなかった 3 つの論点をまとめる（新しい通を読み足したのではない）。

**§1.466 の数の訂正（2026-11-23）**: §1.466 の「決める側の通 76 通・分析の文書と重ならない 55 通」には、census の `DECIDERS` が表示名の部分一致で決める側に数えていた Randall Burns 氏（`randall_burns at yahoo.com`・"Randal" に当たった）の 4 通が入っていた。決める側の通は 72 通、重ならない通は 51 通である。4 通は読む段で除いていたので、§1.466 の表の読みは変わらない。照合は機械層 fc が語の境で照らすように直した（PR 3937）。§1.467 で読んだ 30 通には、この誤りに当たる差出人は入っていない。

| 発言 | 誰が | ACD への当たり方 |
| :-- | :-- | :-- |
| *"The trouble is that you require version 1 users to upgrade to version 2, whether it complies or not.  You *could* require version 1 users to upgrade to version 2 if OSI approves version 2."* | Russell Nelson 氏 2004-11-24（German Free Software License の審査） | **有利な面（B12）。** 版の移行を利用者に強いる条を問題にした。ACD-1.4 は以降の版の仕組みを持たず（`against.md` #11）、§16.4 は各名前と識別子を 1 つの固定の文に結ぶ —— 既に受け取った Work の条件が後の版で変わる道が無い |
| *"I am concened that updates not only refrain from removing rights, but also from adding /additional requirements./ There should be clear language to that effect."* | Bruce Perens 氏 2008-03-17（EUPL の審査・`rounds/2008-03-license-review-eupl-perens-choice-of-law-not-grounds-observed.txt`） | **有利な面（B12）。** 更新が権利を減らさず要件も足さないことを明記せよ、と求めた。ACD には更新が Work に及ぶ道そのものが無いので、この求めの前提が生じない |
| *"The provision for using "3.0 or later" of the SADL necessarily requires that their be an authority to determine what is an official version of the SADL, which will need to be part of the license."* | Josh Berkus 氏 2024-01-29（SADL への意見の求め） | **両面（B12）。** 「以降」を書くなら公式の版を決める権威を本文に置け。ACD は「以降」を書かないので、権威は Work の扱いに関わらない。ACD-1.4 の §16.5 の Steward は、本文の名と識別子の下で新しい版を出せる者を決めるだけである。**逆側**: `REVIEWERS.md` の "One steward" の行（Kuhn 氏 2018 *"OSI really does need to trust the license steward when an upgrade clause is in play"*）と同じく、Steward が 1 人であること自体は B12 の費用として残る |
| *"If you want to guide interpretation as an "implicit public domain dedication" more than that, you can add text to clarify that you'd make it public domain if you could do it simply. But please keep the added text outside the license. (i.e in the name of the license, or readme of a project, or write an introduction clearly marked as not part of the license text.)"* | Engel Nyst 氏 2013-11-17（決める側でない参加者・"Another crayon license"） | **支え（1.5 の試作 §6・前文を外さない判断）。** 解釈を導く文は、ライセンスの一部でないと明示した序文として置け。ACD-1.4 の前文は *"This preamble is not, and nothing in it qualifies them."* で作用の条から自分を外す —— この形である。決める側の文ではないので重みは低い |
| ModelGo 2.0（Zero を含む）の定義 *"Derivative Materials" means …* *"including any new model developed by transferring patterns of weights, parameters, activations and/or Output from the Model, such as through distillation methods or synthetic data generation techniques."* | ModelGo の提出文（`license-review` 2025-04 の再提出） | **前文の 2 文目への部分的な反例（errata E88 の 2 文目）。** 前文の *"Permissive licences are silent on whether a work may be used to train a model"* に対し、審査に出た許容型の ModelGo Zero は定義でモデルからの学習（蒸留）を名指す。**逆側**: ModelGo は承認されておらず普及していないので、前文の主題文 *"The legal tools in common use"* の限定で立つ（E88 の 1 文目と同じ読み・合議の議題 1）。OpenMDW 1.1 は *"to deal in the Model Materials without restriction"* で学習を名指さない —— 沈黙の例である |

**読み。** ACD が「以降の版」の仕組みを持たないことは、`against.md` #11 では TRADE（費用として受け入れる）だったが、決める側は版の移行を強いる条と「以降」の権威を問題にしてきた —— 費用であると同時に、懸念を生まない設計でもある。

**逆側。** Steward が 1 人であることの費用（B12）は消えない。Nelson 氏 2004 は「OSI が新しい版を承認するなら移行を求めてよい」とも書き、移行の仕組みそのものを否定してはいない。

**この節が establish しないこと。** 3 人の文が承認の基準として採られたか。

**反映**: B12（Nelson 氏 2004・Perens 氏 2008・Berkus 氏 2024 を「以降の版が無い」ことの有利な側に、against #11 の TRADE の行に「懸念を生まない」の材料として・cd へ）/ 1c（Nyst 氏 2013 を 1.5 の試作 §6 の「外さない」の支えに、ModelGo の定義を errata E88 の 2 文目の反例として・5e へ）。本文は変えない。

## 1.469 「この返信は不十分で、考えられていない」（Chestek 氏 2026）—— AI の助けで起草したと開示した提出者の返信に、決める側が噛み合いを求めた記録。送る文の雛形の扱い（議題 3b）の材料（2026-11-23）

議題 3b（`submission.md` §B の送る本文の雛形を 1.4 へ付け替えるか、材料の箇条へ替えるか）の材料として、AI が書いた文が list でどう扱われたかを、アーカイブの "AI-generated"・"drafted by AI"・"ChatGPT"・"Claude" の語で 2024〜2026 の両 list を当て直した。moderators の 2026-09-09 の通知、Atkinson 氏 2025-12-30、Fontana 氏・Berkus 氏 2026-03 は既にドシエに在る（`ACD-OSI-BOTTLENECKS-POSTING.md`・`against-2.md`・`review-responses-meta.md`）。在らなかったのは次の 1 通である。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"This response is inadequate and not thoughtful. While the OSI tries to be consistent with and coordinate with the SPDX project, the OSI does not have any control over the SPDX project, so it is not a solution to say that the problem can be fixed with changes to SPDX. Your revised draft then assumes that these tags have been added to SPDX, something we cannot assume in license approval. In my opinion this version of the license must be rejected for this reason. I would also suggest in the future you be more thoughtful about your responses, and make sure they actually are responsive to the points raised and are workable solutions."* | Pamela Chestek 氏 2026-03-15（AI-MIT License の審査・`rounds/2026-03-license-review-ai-mit-chestek-not-responsive-observed.txt`） | **B14 の側の材料（議題 3b）。** 提出者は最初の通で *"This license was initially drafted with AI assistance (Claude, Anthropic) at the direction of a human."* と開示していた。2026-03-13 の改訂の返信は見出しと罫線で整えた形で、Chestek 氏はそれを「不十分で考えられていない」と書き、指摘に噛み合う（responsive）答えを求めた。提出者は 2026-03-19 に取り下げた |

**読み。** 審査者が求めるのは、指摘に噛み合う答えである。整った形の完成した文は、それだけでは噛み合いを示さない。オーナーが自分の言葉で書く送る文（REVISION-PROTOCOL のゲート 0）の側を支える材料である。

**逆側。** Chestek 氏が「この版は却下されるべき」と書いた理由は、返信が AI で書かれたことではなく、SPDX に無いタグを前提にした中身（*"something we cannot assume in license approval"*）である。通は AI に触れていない。返信が AI で書かれたかどうかも、この通からは確かめられない。同じスレッドで Fontana 氏は *"I'm not sure the possibility that any part of this license is AI-generated matters though."* と書いた。この通は「AI が書いた文が拒まれた」の例ではなく、「噛み合わない返信が厳しく読まれた」の例である。

**この節が establish しないこと。** 雛形の手紙を写した提出が審査でどう扱われたかの直接の記録（今回の語の当て方では見つからなかった）。

**反映**: B14（Chestek 氏 2026 を「送る文は噛み合いで読まれる」の材料として・議題 3b の C′ の側に・6d と cd へ）。本文は変えない。

## 1.470 許容型・献呈型に引き上げ条項（"or later"）を求めた決める側の記録は無い。Steward の死亡・解散・承継を論じた記録も無い —— 5e の種 2 つの採掘（2026-11-23）

5e が 1.5 の試作の種として出した 2 つの問い（(1) ACD に版の引き上げ条項が無いこと、(2) ACD-1.4 の §16.5 が Steward の死亡・解散のときを述べないこと）を、全 508 か月の両 list に当てた。どちらも、記録で「要る」が立ったときだけ試作にする、という約束の採掘である。

**(1) 引き上げ条項。** 全差出人の通のうち、本人の文の同じ文に "permissive"・"BSD"・"MIT"・"public domain"・"CC0"・"dedication" のどれかと、"or later version"・"and later version"・"upgrade clause"・"versioning clause"・"new version(s) of the/this license" のどれかが在る通は 4 通で、どれも決める側ではない（EUPL の提出者 2008-03 が 2 list へ同じ通、Tiwaz の提出者 2025-05 が 2 通）。許容型・献呈型の本文に引き上げ条項を求めた、要らないとした、害とした決める側の文は、この語の当て方では見つからない。近い記録は既にドシエに在る: Carlo Piana 氏 2025-05-29（Tiwaz・MPL 2.0 から *"any later version"* を外した提出へ）*"a legitimate choice and I won't fuss about it. There are different views on this kind of provisions."*（`ACD-OSI-BOTTLENECKS.md`）—— 外すことを正当な選択とした。逆側は Rob Landley 氏 2025-07-19（決める側でない）*"walling that option off for anything nontrivial seems a bit weird"*。§1.468 の Nelson 氏 2004・Perens 氏 2008・Berkus 氏 2024 は、移行の強制と "or later" の権威を問題にした側である。

**(2) Steward の承継・消滅。** 全差出人の通のうち、本人の文の同じ文に "steward" と、"dies"・"died"・"dead"・"death"・"bankrupt"・"out of business"・"goes away"・"defunct"・"dissolved"・"orphan"・"no longer exists"・"disappear"・"ceases to exist"・"successor" のどれかが在る通は 0 通である。決める側の通を "steward" の代わりに "license author"・"licensor" でも当てた（2 通・Rosen 氏 2004-11-05 と 2006-11-15）が、どちらも Work の licensor の話で、2006 の *"What happens to the licence if So-and-so, the licensor, goes bankrupt or disappears in ten years' time?"* は Rosen 氏の文ではなく、氏が list へ転送した Janet Hope 氏の BiOS の論の引用である（答えは fork の自由）。ACD で当たるのは Work 側の ACD-1.4 の §2.8（承継人を拘束する）で、§16.5 ではない。近い文は Lawrence Rosen 氏 2012-10-05 *"Is there any license steward who would care (or is alive to care) about OSI simply making that declaration on its website"*（死んだ、または関心の無い Steward の本文を OSI が CC0 で配る案）で、承継の論ではない。CPL の Steward の役が IBM から Eclipse へ譲られた先例は、既に `review-readings-2.md` §1.226 に在る。

**読み。** どちらの問いにも、試作を起こす根拠になる決める側の文は無い。ACD-1.4 の §16.5 は譲渡の後を定め、死亡・解散の後を定めない。そのとき新しい版が出なくなるだけで、各版の本文は §16.4 で固定のまま、Work の許しは §16 に依存しない（ACD-1.4 の §16.6）。

**逆側。** 「無い」は語の当て方の範囲での不在である。"successor license"・"orphan works" などの語の言い換えで論じた通、off-list の議論、OSI の記事は当てていない。引き上げ条項を求めない記録が、要らないという判断の記録でもない。

**この節が establish しないこと。** 審査で Steward の承継を問われないこと。

**反映**: 1c（T140 を起こさない根拠として・1.5 試作 §2 の点検の表へ・5e へ）。本文は変えない。

## 1.471 「審査中のライセンスは変えられない。前の版を取り下げて新しい版を出す。その前に、指摘をまとめてから」（Chestek 氏 2026）—— REVISION-PROTOCOL §2 の取り下げと再提出の、list の上の実例。新しい概念は license-discuss で（2026-11-23）

§1.469 と同じ AI-MIT の審査のスレッドで、同じ日の 20 分前に Chestek 氏が提出者へ書いた通である。OSI の review-process の頁の *"a license cannot be changed while it is being considered"* は、ドシエが既に `ACD-1.0.review-rules.md` §1.82 と `REVISION-PROTOCOL.md` §2 で引いている。list の上で、決める側がその規則を提出者へ当てた実例は、ドシエに無かった。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"You can't change a license while it's being considered, it makes it a nightmare for the license committee and its recordkeeping. The proper approach is to withdraw the previous version and resubmit a newer version. But before you do that I would suggest waiting some more for more comments, because there may be other ways in which you want to change it, so you can do it cumulatively."* | Pamela Chestek 氏 2026-03-15（AI-MIT License の審査・`rounds/2026-03-license-review-ai-mit-chestek-withdraw-and-resubmit-observed.txt`） | **支え（REVISION-PROTOCOL §2・凍結と併置）。** 審査中は本文を変えず、変えるなら取り下げて新しい版を出し、その前に指摘をまとめる。ACD は確定した版を凍結し（Check 453）、欠陥は errata に記録して次版の草案で直す —— この手順の形である。理由は委員会の記録の管理（*"recordkeeping"*）で、process の頁が書かない理由を足す |
| *"I've also seen a suggestion that it should be discussed on the license-discuss list, instead of the license-review list, given the novelty of the concept, so you might want to see where that goes. The license review process is by consensus and people contributing on their spare time, so you need to give adequate time for feedback."* | 同じ通 | **支え（経路）。** 新しい概念のライセンスは license-review の前に license-discuss で、合意の手続きは参加者の余暇で回るので時間を置け。ACD-1.0 を license-discuss へ先に出した経路（`REVISION-PROTOCOL.md` §3.6）に合う。提出者は 2026-03-19 に取り下げ、license-discuss で続けると書いた |

**読み。** 確定した版を凍結して審査中に変えないこと、指摘をまとめてから次の版を出すこと、新しい概念を license-discuss で先に出すこと —— ACD の手順の 3 つが、同じ 1 通で決める側の口から述べられている。

**逆側。** 個人の通で（差出人は `chesteklegal.com`）、委員会の決定ではない。ACD は 1.0 を license-discuss に出した後、1.1〜1.4 を確定し、提出対象を 1.4 に切り替えた —— 「指摘をまとめてから」の指摘は list からはほとんど届いておらず（`REVIEWERS.md` の Status）、まとめたのは自分で見つけた欠陥である。1.5 の草案を併置したまま 1.4 を出すと、「どの版が審査されているか」を審査者が問いうるので、提出の材料に「審査中に変えない・変えるなら取り下げて出し直す」を書いておくのがよい（議題 3b の箇条の候補）。

**この節が establish しないこと。** 取り下げと再提出が審査の結果に不利に働かないこと。

**反映**: 入口（submission.md の §B.0 の事実の箇条に「審査中は 1.4 を変えない・1.5 は草案として併置・変えるなら取り下げて再提出」の 1 行の候補・5e と 6d へ）。本文は変えない。

## 1.472 「何が、なぜ変わったかの要約は無いか」（Berkus 氏 2010）、「前の版から何が変わり、指摘にどう答えたかを説明せよ」（Chestek 氏 2022）—— 版を替えて出す提出者に、決める側は redline と理由を求めてきた。ACD-1.4 の redline は在り、1.0 → 1.4 の理由を英語で 1 か所に読む面は無い（2026-11-23）

提出対象を 1.4 に切り替えたので、list に出した 1.0 と出す 1.4 の差を、審査者がどう読むかを確かめた。全 508 か月の決める側の通のうち、本人の文に "redline"・"red-line"・"diff between/against/from"・"summary of (the) changes"・"list of (the) changes"・"what (has) changed"・"tracked changes"・"comparison with the previous" のどれかが在る通は 55 通。そのうち、提出者に差の示し方を求めた、またはそれで読んだと書いた通を読んだ。次の 4 つはドシエに無かった。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"I am very keen to understand what needed fixing and why, and I don't see a red-line in your submission."* | Simon Phipps 氏 2008-03-27（`license-review`・CDDL を下敷きにした提出への返信。当時は Sun の側で CDDL の steward として書いた —— 決める側になったのは後で、この通は審査者の立場の文ではない） | **求め（redline と理由）。** 下敷きの版から何を直したか、なぜかを、redline で見せよ |
| *"For the non-attorneys, is there a summary somewhere of what changed and why?"* | Josh Berkus 氏 2010-11-18（`license-review`・MPL 2 Alpha 3 の早期の審査）。同じスレッドで Luis Villa 氏は 1.1 からの master redline を作って添えた（2010-11-19） | **求め（法律家でない読み手のための要約）。** 差の「何」と「なぜ」を、法律家でない審査者が読める形で |
| *"ask that Luis advise the list of changes with a red-line diff between this version and the final release version"* | Simon Phipps 氏 2011-08-28（MPL 2.0 RC1 の承認の勧め） | **求め（承認の後の版の差も）。** 審査した版と出す版の差を redline で |
| *"Please explain what has changed between the version that was not approved and this version, and how you have addressed the reasons given for rejection, as well as the other issues raised by the license-review list"* | Pamela Chestek 氏 2022-03-21（委員長・YATeam Public License の再提出） | **求め（差と、指摘への答え）。** 前の版から何が変わったか、指摘にどう答えたか |

ドシエに既に在る同じ向きの文: Shuji Sado 氏 2026-01-24（Project Tick）の redline か *"innovations only"* の抜粋の求め（`review-readings.md` ほか）、Karl Fogel 氏 2011-12-15 の *"examined its diff against RC2"*（`rounds/2011-12-license-review-mpl2-fogel-proliferation-not-grounds-observed.txt`）。提出者の側の先例は Lawrence Rosen 氏の OSL・AFL の版ごとの redline（2002-11-05・2003-06-28・2004-03-24）。

**ACD に当てると。** 「何」は在る —— `REDLINE-1.0-TO-1.4.txt`（1.0 → 1.4・条ごと・番号の動いた条は 1.0 の番号を括弧で示す）。「なぜ」は、1.0 → 1.4 を英語で 1 か所に読む面が無い。版ごとの英語の変更の一覧は、確定のたびに各版の `ACD-1.x-CHANGELIST.md`（日本語の文書）の付録へ逐語で移り、`CHANGES-ACD-1.4.txt` は付録を指すだけである。理由は CHANGELIST の日本語の本文と errata（日本語と英語の混在）に在る。Berkus 氏の *"for the non-attorneys"* と Chestek 氏の *"how you have addressed"* に、英語だけで答える経路が無い。

**読み。** 版を替えて出す提出に、決める側は redline と「なぜ」の要約を求めてきた。ACD は redline を持ち、要約を持たない。 list が受け取った本文は 1.0 だけで、1.4 の 80 条のうち 62 条が変わり 1 条が新しい（`against.md` #331・cd が REDLINE で数えた）ので、審査者が差を読む費用は小さくない。1.0 の投稿に list からの指摘はほとんど無かった（`REVIEWERS.md` の Status）ので、Chestek 氏 2022 の「指摘にどう答えたか」は、我々の場合「自分で見つけた欠陥にどう答えたか」になる。

**逆側。** 4 つはどれも、却下された版の再提出か、大きな下敷きを持つ提出か、承認の後の版の差への求めで、license-discuss に出しただけの版から別の版へ移る提出の記録ではない。要約を英語で書くと、AI が書いた長い文書を審査者に渡すことになり、B14 と長さ（B3）の費用を負う。redline だけで足りると読む審査者もいる（Fogel 氏 2011 は diff を読んで判断した）。

**この節が establish しないこと。** 要約が無いことが審査の結果に効くこと。

**追記（2026-12-01）**: 上は 11-23 時点の観測。`REVIEWERS.md` の [From 1.0 to 1.4: selected changes and reasons](REVIEWERS.md#from-10-to-14-selected-changes-and-reasons) が主な変更の理由と 1.4 の条を英語でまとめた（全変更ではない・残りは REDLINE と各版の記録）。この AI の書いた案内は、オーナーの投稿・法的レビュー・against #331 の外部ゲートの完了を意味しない。

**反映**: against #331（差を読む経路の材料として・cd へ）/ 入口（REVIEWERS か submission の §B.0 の事実の箇条に、1.0 → 1.4 の「なぜ」を英語で読む経路 —— errata の英語の列と各版の CHANGELIST の付録の英語の一覧を指す 1 行、または短い英語の要約の要否を合議へ・cd と 6d へ）。本文は変えない。

## 1.473 「AI の学習への使用で発動する条項は、OSD 10 に実質的な問いを生む」（Sado 氏 2026・決める側ではない参加者）—— AI 向けの提出に OSD 10 を当てた記録は、学習を引き金にした**条件**についての 1 通だった。ACD の §6 は学習を名指して許し、条件を置かない（2026-11-24）

`ACD-1.0.submission-osd.md` の OSD 10 の行は、反論を *"§6 is written around a particular technology"* と立て、*"§6's subject matter is technological; its effect is a grant with no technological predicate"* と答えている。この答えを、AI 向けの提出に OSD 10 を当てた記録で確かめた。census の `DECIDERS` で数えた通のうち（その照合は Sado 氏を決める側に入れているが、Sado 氏は OSI の委員でも理事でもない —— 署名は *"Chairman, Open Source Group Japan"*、`review-readings.md` の §1 の記録も同じ。6d の指摘・2026-11-24）、本人の文に "OSD 10"・"technology-neutral" と、前後 300 字に AI・machine learning・model・training・LLM・neural のどれかが在る通は 4 通。AI 向けの提出に当てたのは次の 1 通で、分析の文書には無かった（`rounds/2004-to-2026-license-lists-rule-census-cited-observed-5of6.txt` に原文だけが在る）。

| 発言 | 誰が | 当たり方 |
| :-- | :-- | :-- |
| *"In my view, AIAL-1.0 at least raises a substantial question under OSD #10, because its Transparency clause is triggered not only by redistribution, but also by use as input for further AI training. Its per-file and project-level attribution requirements also seem to raise questions under OSD #3 and #7. In addition, it is not clear how conditions derived from copyright can be imposed in a stable way on code for which copyright may not exist at all."* | Shuji Sado 氏 2026-03-14（`license-review`・AI-MIT / AIAL の審査・Open Source Group Japan の代表で、決める側ではない） | **支え（OSD 10 の行の答え・弱い）。** OSD 10 の問いを生んだのは、AI の学習への使用を**引き金にした条件**（Transparency clause）である。ACD-1.4 の §6.1 は学習を名指して許し（*"Computational Use of the Work is expressly permitted"*）、§10.1 は条件を課さない —— 技術を名指すことと、技術を条件の引き金にすることは別で、Sado 氏が問うたのは後者である。同じ通の後半（著作権が無いかもしれない code に著作権由来の条件を安定して課せるか）は、ACD-1.4 の §9 が機械生成物に権利があると前提せず、§10.1 が条件を課さないことで、問いの前提が生じない |

ほかの 3 通: Berkus 氏 2023-08-17（Open Constitution License）は、本文の「technology-neutral」の節と、別の条の技術の特定が食い違うことを指摘した —— 本文の自己矛盾の指摘で、ACD-1.4 は自分を technology-neutral と述べる文を持たない。Rosen 氏 2007-01・2018-12 の 2 通は AI 向けの提出ではない。

**読み。** OSD 10 の行の答え（主題は技術的だが、効果は技術を述語にしない許諾）は、AI 向けの提出に OSD 10 を当てた唯一の記録の線と一致する。ただしその記録は決める側の文ではなく、決める側（委員・理事）が AI 向けの提出に OSD 10 を当てた記録は、この語の当て方では Berkus 氏 2023 の本文の自己矛盾の指摘だけで、ACD の答えを支えも崩しもしない —— OSD 10 の行の支えとしては弱い。

**逆側。** Sado 氏は AIAL の条件について書いたのであって、許しの側が技術を名指すことを OSD 10 に照らして良いとは書いていない。OSD 10 の本文は *"No provision of the license may be predicated on any individual technology or style of interface"* で、条件に限らず「provision」と書く —— §6 が「provision」で、学習という技術を名指すと読む審査者は、条件でなくても OSD 10 を持ち出しうる（`submission-osd.md` の行が立てた反論そのもの）。決める側ではない参加者の 1 通の読みで、委員会の基準ではない。

**この節が establish しないこと。** 許しの側の技術の名指しが OSD 10 に当たらないこと。

**反映**: 入口（`submission-osd.md` の OSD 10 の行に Sado 氏 2026-03-14 を「OSD 10 の問いは学習を引き金にした条件から生じた」の記録として・逆側に OSD 10 の "No provision" の語を・cd へ）。本文は変えない。

## 1.474 OSI の事務局長の講演（ATO 2026・2026-11-23 に OSI の blog へ）—— 審査の手順と AI の投稿の方針には触れず、「オープンソース AI の固有の懸念を扱うと称するライセンスの、近ごろの緩やかな増殖」を語った（2026-11-24）

6d の日次取得が見つけた OSI の blog の記事 "ATO 2026: The State of the Open Source Initiative"（`https://opensource.org/blog/ato-2026-the-state-of-the-open-source-initiative`・*"November 23, 2026"*・byline は Nick Vidal 氏）を読んだ。中身は All Things Open（2026-10）の "State of the Source" の講演の書き起こしで、話し手は OSI の事務局長 Duane O'Brien 氏である。**取得の方法**: オーナーが 2026-11-24 に取得を許し、portfolio-d7 の web-fetch の agent が 1 回で全文を読んだ（HTTP 200）。下の引用は agent が逐語として返した文で、HTML を rounds/ に無改変で置いてはいない —— 逐語の照合（`verify_dossier_quotations.py`）の対象外で、使う前に頁で当て直すこと。

**問いと答え**（6d の依頼: 審査の手順と AI の利用の方針に触れているか）:

- **審査の手順**: 一般的な言及だけ。*"We host the process to review licenses to see if they adhere to the Open Source Definition to protect user freedoms."*、*"We very much see our role as the conveners of community and distillers of community consensus."*、*"So the open source licenses aren't what they are because the OSI said they are."*。委員会・承認と却下の決め方・理事会からの委任・期限・手順の変更には**触れていない**。
- **AI の投稿の方針**（moderators 2026-09-09・行動規範の改定・計画 §3.8 の 5・B14）: **触れていない**。
- **件数**: *"the volume of licenses at least until this year had somewhat trickled off, right? There were fewer licenses coming in."*
- **AI 向けのライセンス**: *"the recent slow proliferation of licenses that purport to address unique specific concerns related to open source AI has really re-energized this conversation."* —— OpenMDW・ModelGo ほか個別の名は出さない。
- **用途の制限**: *"The license cannot implement fields of restriction."*
- **入口の勧め**: *"I highly recommend joining the License Discuss list and just reading through the conversations as they come through"*

**当たり方。**

| 文 | ACD への当たり方 |
| :-- | :-- |
| *"the recent slow proliferation of licenses that purport to address unique specific concerns related to open source AI"* | **不利な面（B13・B10）。** OSI の事務局長が、AI の固有の懸念を扱うと称するライセンスを「増殖」の語で括った。ACD は前文で機械学習を名指す instrument で、審査者がこの括りに入れて読む余地がある。この発言は OSI の審査の基準ではなく、講演の 1 文である。同じ文の *"re-energized"* は論点が活きているという中立の語で、有利には数えない（cd の判断・2026-11-24）。**有利な読み**: ACD は条件を課さず（§10.1）、括られうる instrument（RAIL の用途の制限、OCL の頒布の規則、ModelGo の出力についての条件など）が持つ条件を持たない |
| *"The license cannot implement fields of restriction."* | **有利な面（OSD 6）。** 用途の制限を置けないという事務局長の言明。ACD-1.4 の §4.3 は目的に条件を付けず、§10.1 は条件を課さない |
| *"So the open source licenses aren't what they are because the OSI said they are."* | **両面。** OSI の承認は合意の蒸留だという自己規定。承認の重み（B2・採用）を OSI 自身が相対化する文で、承認されない間も採用は可能だという ACD の位置（`REVIEWERS.md`）と合うが、承認の価値を下げる読みにも使える |
| *"I highly recommend joining the License Discuss list and just reading through the conversations"* | **支え（経路）。** license-discuss を読むことを勧める。ACD が license-discuss に先に出し、全アーカイブを読んできた経路（計画 §4・REVISION-PROTOCOL §3.6）に合う |

**読み。** 審査の手順と AI の投稿の方針について、この記事は新しいことを何も言わない —— 計画 §3.8 と B14 の扱いは変えなくてよい。新しく記録すべきは、事務局長が AI 向けのライセンスを「増殖」と括ったことで、B13 の不利な側に置く材料である。

**逆側。** 講演の書き起こしで、話し手の文としての正確さは書き起こしに依る。byline の Vidal 氏が書き起こしたか載せただけかを頁は述べない（agent の報告）。

**この節が establish しないこと。** OSI が AI 向けのライセンスを審査で不利に扱うこと。

**反映**: B13（事務局長の「増殖」の 1 文を不利な事実の候補として・cd へ）/ 入口（`OSI-EVENTS` の 2026-11 の行と PEER-REVIEW-WATCH に記事の存在と「審査の手順・AI の方針には触れない」を・6d へ）。本文は変えない。

## 1.475 OSAID の FAQ の「explicit assertion」は 2026-11-24 の時点で変わっていない。OSAID の見直しの議論は 2026-11-10 に始まり、学習データと open weights の「どの条件で共有するか」を未決とした —— 入口が引く支えの見張り（2026-11-24）

6d の依頼（入口 `REVIEWERS.md` の 2 行 —— "It has a use case" と "AI and ML" —— が OSAID の FAQ の *"we require an explicit assertion"* を §6・§8.4・§9 の支えに引くので、OSAID の見直しでその文が動けば支えが動く）で、FAQ の現物と見直しの公開の議論を見た。**取得の方法**: web-fetch の agent が 3 頁を 1 つずつ読んだ（オーナーが 2026-11-24 に取得を許した・HTTP 200）。agent は非公認の出典の引用を 125 字までに区切るので、下の引用は断片で、rounds/ に原文は無い —— 逐語の照合の対象外。

- **FAQ**（`https://opensource.org/ai/faq`・"Are model parameters copyrightable?"・19 問の 15 問目）: 入口が引く 2 つの句は**在り、変わっていない** —— *"They may be free by nature, or a license or other legal instrument may be required to ensure their freedom."*、*"we require an explicit assertion accompanying the distribution of Parameters"*。頁に更新日の表示は無い（agent の報告）。
- **見直しの議論**（`https://discuss.opensource.org/t/what-s-next-for-osaid-1-0-the-first-open-source-ai-salons/1458`・2026-11-10・返信 3）: 学習データについて *"Ideally, more models would share full training datasets under terms that allow for their use, study, sharing"*、open weights について *"the norms around what is shared and under what terms are unclear"*、参加者の声として *"Participants noted the need for information on use restrictions, provenance, and specifics on what is shared"*。返信の 1 つで Shuji Sado 氏（決める側ではない・2026-11-11）は *"I do not believe that major changes to the current definition are necessary"*（同じ文の頭に "Personally,"、続けて二値の基準を保つべきだと書く・4 通目 2026-11-11T09:08Z・discuss.opensource.org の topic 1458 の JSON で 2026-11-29 に逐語を確かめた。写しは rounds/ に無い）。
- 2026-10-01 以降の他の話題（"Opening New Paths for Open Source"・"New website reflects OSI's evolving mission"・ATO 2026 の告知）は題だけを見て、本文は読んでいない。

**当たり方。** 入口の 2 行が引く FAQ の句は、取得の日に在る。見直しの議論は「何をどの条件で共有するか」が不明確だと言い、使用の制限・来歴・共有するものの明細の情報を求める声を記録した —— ACD は Work（weights・data を含む・ACD-1.4 の §1.3）に条件を付けず（§10.1）、計算利用を明示に許す（§6.1）ので、「どの条件で」の問いに明示の答えを持つ側に立つ。**逆側**: 見直しの結論は出ていない。FAQ の句が見直しで変われば、入口の 2 行の支えが動く。OSAID は承認の基準ではない（入口の AI and ML の行が既にそう書く）。

**この節が establish しないこと。** 見直しが FAQ の句を保つこと。

**反映**: 入口（OSI-EVENTS / PEER-REVIEW-WATCH の見張りの行に「FAQ の explicit assertion の句は 2026-11-24 に在る・見直しの話題は discuss 1458」を・6d へ）。本文は変えない。

§1.475 でこの文書は終わり、節 1.476 からは `ACD-1.0.review-readings-7.md` に続く（2026-11-24・BYTE-BUDGET の上限 200,000 B の手前で分けた。この文書の既存の節は動かしていない）。
