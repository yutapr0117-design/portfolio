# DELTA17 の手書きの冊 —— 重点 4 と、一覧の説明の直し 28（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `d1eb16ce648f320d…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。冊の中の相対の link は元の zip の中を指す。 土台は採用の branch（5,251 語・`567d3a26`）。

## ACD 1.7　先に読む4論点

作成者　OpenAI Codex　／　内部レビュー用

最初の判断は、比較資料だけを直せば済むか、草案の意味まで検討し直すか。下の4件はすべて比較資料に対する候補で、一次判断では条文を変えずに検討できる。

| 焦点 | 反例と確認すべき差 | 先に見る案 |
|---|---|---|
| 投稿通知の宛先 | ツールだけが通知を記録し、投稿者には表示しなかった。1.0比較の項6は途中でシステムだけでもよいと読め、後で人に限定する。§1.11に照らして旧1.6-59と訂正1.6-68を同時に示す。 | 0001 ・ 0008 ・ 0009 |
| 黙示の特許許諾 | 献呈者自身が原作を供給した。1.0比較の項20の広い否定と、後段の供給に由来する許諾の留保を分ける。法によって現に許諾が生じるかは保留する。 | 0002 ・ 0003 ・ 0004 |
| 持分放棄の終期 | 全共有者は拘束されるが、共有者でない利用者が一人いる。1.0比較の項7で旧版の holder と1.7の co-owner の違いが途中で消えないようにする。 | 0005 ・ 0006 ・ 0007 |
| 担保権者の拘束 | 権利を行使できる日と実際に動いた日が違う。1.4比較1.7-48の表現を§7.2(b)と旧1.6-64の基準にそろえる。 | 0016 ・ 修正案 |

1.0との比較と1.4との比較では、基準が違うため効果の向きが異なり得る。新しい草案について一つの資料の中で両立しない説明を減らすことが先決。

### 条文変更を伴う判断

**OSD 3の説明を短くできるか。** 0029 は、§2.2の作成対象と配布対象の用語差を扱う。派生物を同じ条件で配れる根拠として§4.3と§10.3で既に十分か、第三者の素材を含む編集物まで許諾されたと誤読させないかを確認する。既知の限界LH-52・E94を自動で解決済みにしない。

**無条件という説明に例外をどう付けるか。** 0030 は、§4.1で通常の受領者と献呈者・承継人としての立場を分け、第8条の役割を別文にする。逆に利用者が拘束から外れるように読めるなら保留する。0031 は投稿の事前表示を切り出す案で、表示を独立した義務に変えてしまう懸念がある。新しい語が理解に役立つか、現行文と両方を読み比べる。

### OSI審査に向けて依然必要な証拠

OSIの手順とOSDは、条文の整合性に加えて必要性、既存の選択肢、再利用性、実行可能性を検討する手掛かりになる。このZIPに採用実績や他者の推薦は含まれない。

- **需要**　利用したいソフトウェアの版、利用者が現に困っている事実、特許対象の機能と原作の関係、表示を引き継げない具体的理由を確認する。架空のテスト事例を採用実績に数えない。
- **代替**　比較7件で特にCERN-OHL-P-2.0のProductを広く読む仮定を試す。既存ライセンスで要件を満たせるなら差の主張を改める。比較7件だけで独自性を断言しない。
- **反証**　試読用の63問に、資料作成者とは別の読み手が根拠条文を記入できるよう空欄を残した。法域依存の疑問、実際の第三者の権利、実施可能性は専門家を含めて確認する。
- **提出単位**　リポジトリの提出資料のAI作成資料の扱いを確認する。提出者・管理者・実利用・法的レビュー歴を正確に示し、提出時の固定本文とOSD 3・5・6・9に関する本人の説明を用意する。今回のAI作成文は内部用。

---

## 比較資料の修正候補28件

作成者　OpenAI Codex　／　2026年12月25日　／　内部検討用・未投稿

一括で読む差分。各案の前後は該当箇所だけを抜粋した。同じ項に属する変更をまとめる場合は一括版を使う。

#### DELTA17-0001　通知をシステムにだけ示せば足りるという旧説明を退ける

人には見えず、投稿ツールだけが読むヘッダーに特許の記載がある。

**元の表現**

> The notice of the place must be shown, where the material is submitted, to the person submitting it or to the system through which it is submitted (item 1.6-59)

**差替え案（+8 語）**

> The notice must be shown at the place of submission to the person submitting the material before submission. Showing it only to an intermediary system does not meet that description (item 1.6-59 as revised by item 1.6-68)

**確認**　同じ項の後半と旧1.6-68の宛先を照合する。表示と実際の通読は分ける。

1.0比較 項6 ・ 1.7草案 §1.11 ・ 1.7草案 §10.4 ・ 凍結付録 1.6-59 ・ 凍結付録 1.6-68 ・ PR案 ・ 差分

#### DELTA17-0002　黙示の許諾を一括して排除する説明を限定する

供給に由来する許諾を主張する人と、文書だけから特許許諾を推論する人がいる。

**元の表現**

> the Dedication gives nothing by implication beyond what its words give.

**差替え案（+10 語）**

> the Dedication itself gives no patent licence by implication beyond what its words give (see the clarification in item 1.6-66 below).

**確認**　冒頭から特許に限定し、供給に由来する法の効果を否定しない。

1.0比較 項20 ・ 1.7草案 §6.1 ・ 凍結付録 1.6-66 ・ PR案 ・ 差分

#### DELTA17-0003　黙示の許諾に基づく抗弁の全否定を避ける

同じ提供者が原作そのものを渡す場合と別製品を渡す場合を比べる。

**元の表現**

> a defence resting on an implied licence is lost

**差替え案（+9 語）**

> a defence resting solely on a broader patent licence inferred from the Dedication would face an express limit

**確認**　同じ項の後段にある供給の留保と同時に成立する説明か確かめる。

1.0比較 項20 ・ 1.7草案 §6.1 ・ 凍結付録 1.6-66 ・ PR案 ・ 差分

#### DELTA17-0004　供給に関する旧限定を履歴として示す

提供物が原作だけのため旧説明の other than the Work で読み落とす。

**元の表現**

> excludes no licence that the law implies from the Dedicator's own supply of anything other than the Work (item 1.6-43). Wider for recipients of such a thing.

**差替え案（+7 語）**

> preserves any licence the law implies from the Dedicator's own supply of the Work or anything else (item 1.6-43, superseded on this point by item 1.6-66). The law decides whether such a licence arises.

**確認**　法による発生の有無を断定せず、原作とその他を同じ文で扱う。

1.0比較 項20 ・ 1.7草案 §6.1 ・ 凍結付録 1.6-66 ・ PR案 ・ 差分

#### DELTA17-0005　報酬の対象を文の順番で指定しない

Dedication. を見出しとして数えるかで文の番号が変わる。

**元の表現**

> Section 2.1, third sentence

**差替え案（+5 語）**

> Section 2.1, surrender and waiver of rights to remuneration

**確認**　報酬の記述が実際に見つかる意味上の見出しにする。

1.0比較 項7 ・ 1.7草案 §2.1 ・ 凍結付録 1.6-79 ・ 1.6比較 ブロック6 ・ 既知の限界 §2.22 ・ PR案 ・ 差分

#### DELTA17-0006　持分放棄の例外を発動する取得者を絞る

持分が共有者でないライセンシーへ移ると仮定し、例外が働くかを検討する。

**元の表現**

> A share in a co-owned right whose surrender would pass to another holder is not surrendered, though it is still licensed and covered by the covenants (item 1.6-42)

**差替え案（+5 語）**

> Where surrender would pass a share to another co-owner, Section 2.1 temporarily excepts that share from surrender. The licence and covenants apply on their own terms (item 1.6-42, as narrowed in this draft)

**確認**　共有者以外への移転を仮定にとどめ、終期は次の記述と合わせる。

1.0比較 項7 ・ 1.7草案 §2.1 ・ 1.7草案 §7.2 ・ 凍結付録 1.6-79 ・ 1.6比較 ブロック6 ・ 既知の限界 §2.22 ・ PR案 ・ 差分

#### DELTA17-0007　例外の終期を全保有者の同意にしない

共有者は全員が拘束されるが非独占の利用者一人は何も表明しない。

**元の表現**

> A share in a co-owned right is surrendered once every other holder has applied this Dedication or is bound by it (item 1.6-79).

**差替え案（+5 語）**

> The exception ends when every other co-owner of that right has applied this Dedication to its share or is bound under Section 7.2 (item 1.6-79, as revised here).

**確認**　他の共有者を一人ずつ判定し、§7.2による拘束と自発的適用を区別する。

1.0比較 項7 ・ 1.7草案 §2.1 ・ 1.7草案 §7.2 ・ 凍結付録 1.6-79 ・ 1.6比較 ブロック6 ・ 既知の限界 §2.22 ・ PR案 ・ 差分

#### DELTA17-0008　代理で行った除外表示を本人にも対応させる

担当者一人が会社から権限を得て投稿を対象外と明示する。

**元の表現**

> A mark that material is not a Contribution excludes it only for the person who makes it, and a Contribution submitted in confidence binds from submission once it is made available (item 1.6-77).

**差替え案（+9 語）**

> A timely mark that material is not a Contribution excludes it for the person making the mark and anyone authorising that mark. For confidential Contributions, Section 10.4 specifies the release event and the earlier rights and obligations it reaches (see item 1.6-77).

**確認**　表示の権限を投稿権限と混同しない。守秘中の特則も一般的な全面遡及と書かない。

1.0比較 項6 ・ 1.7草案 §1.11 ・ 1.7草案 §10.4 ・ 凍結付録 1.6-59 ・ 凍結付録 1.6-68 ・ PR案 ・ 差分

#### DELTA17-0009　閲覧できる場所への掲載と実際の表示を区別する

送信フォームから任意でたどる別ページにしか通知がない。

**元の表現**

> must be one that the person submitting could see before submitting (items 1.6-39 and 1.6-53)

**差替え案（+6 語）**

> must be shown to the submitter where the material is submitted, before submission (items 1.6-39 and 1.6-53, read with item 1.6-68)

**確認**　通知先・時点・場所を照合し、クリックや同意の義務を追加しない。

1.0比較 項6 ・ 1.7草案 §1.11 ・ 凍結付録 1.6-59 ・ 凍結付録 1.6-68 ・ PR案 ・ 差分

#### DELTA17-0010　責任制限の除外から無限責任を推定しない

移転の約束に違反したが損害や因果関係が争われている。

**元の表現**

> only subject to the Dedication, with unlimited liability for a breach (Section 8.2(c)) that the beneficiaries in Section 7.4 may rely on

**差替え案（+5 語）**

> only subject to the Dedication. Section 8.2(c) leaves liability for a breach of Section 7.5 outside its limit. Section 7.4 identifies who may rely on the covenant

**確認**　除外の対象を§8.2の制限と特定し、賠償額や成立を保証しない。

1.0比較 項24 ・ 1.7草案 §7.5 ・ 1.7草案 §8.2 ・ 凍結付録 1.6-59 ・ 凍結付録 1.6-90 ・ 1.0 §2.8 ・ PR案 ・ 差分

#### DELTA17-0011　1.0で拘束される承継人を列挙から落とさない

権利譲渡の記録がない相続人を1.0の§2.8で調べる。

**元の表現**

> whose Section 2.8 bound only a person to whom a right is transferred, and only as to Sections 3, 4, 6 and 8

**差替え案（+1 語）**

> whose Section 2.8 named successors, assigns, heirs, personal representatives and specified transferees for Sections 3, 4, 6 and 8, without separately naming exclusive licensees

**確認**　移転先だけと述べず、1.0 §2.8とその中の§5.3・§12.4への言及を残す。

1.0比較 項24 ・ 1.7草案 §7.2 ・ 1.7草案 §7.5 ・ 凍結付録 1.6-59 ・ 凍結付録 1.6-90 ・ 1.0 §2.8 ・ PR案 ・ 差分

#### DELTA17-0012　登録書類の費用主体を明示する

登録簿に必要な書類と、取引先が独自に求める証明書を同時に請求する。

**元の表現**

> a covenant to sign a document that a public register requires for a licence to be recorded, subject to Section 8.2 and requiring no identity to be made public

**差替え案（+9 語）**

> a covenant, on request and at the requester's expense, to sign documents a public register requires to record a Section 2.2 or 2.3 licence, subject to Section 8.2 and without having to make a previously private identity public

**確認**　請求者負担と§2.2・§2.3の射程を維持し、公的手続の結果までは約束しない。

1.0比較 項24 ・ 1.7草案 §7.6 ・ 1.7草案 §8.2 ・ 凍結付録 1.6-59 ・ 凍結付録 1.6-90 ・ 1.0 §2.8 ・ PR案 ・ 差分

#### DELTA17-0013　守秘投稿の期限に旧版の名詞を再利用しない

送信後かつ最初の公開前に対象を絞る通知を置く。

**元の表現**

> for a Contribution, its submission (item 1.6-32)

**差替え案（+16 語）**

> for a Contribution, the time it is submitted for Section 10.2, including the timing rule in Section 10.4 (item 1.6-32 as revised here)

**確認**　1.6からの変更表T458と照合し、§10.4固有の意思表示期限まで動かさない。

1.0比較 項29 ・ 1.7草案 §10.2 ・ 1.7草案 §10.4 ・ 1.6比較 ブロック1 ・ 既知の限界 §2.21 ・ PR案 ・ 差分

#### DELTA17-0014　サービス対価の例外に提供主体を入れる

別会社の複製代と献呈者自身の提供料金を分ける。

**元の表現**

> a payment agreed for a copy or for a service that is not permission to use the Work

**差替え案（+5 語）**

> an agreed payment for a copy the Dedicator provides or for the Dedicator's service, in neither case for permission to use the Work

**確認**　料金の名目だけで判断せず、代金の対象と提供者を照合する。

1.0比較 項19 ・ 1.7草案 §5.4 ・ 1.7草案 §5.5 ・ 凍結付録 1.6-90 ・ 凍結付録 1.6-91 ・ PR案 ・ 差分

#### DELTA17-0015　投稿時の追加義務にも例外の限界を及ぼす

利用は禁止しないが利用のたびに報告を要する投稿条件を考える。

**元の表現**

> a term that does not restrict use of the Work or of a Result may now be asked

**差替え案（+7 語）**

> a term about the Contribution may now be asked if it neither restricts nor imposes an obligation concerning use of the Work or any Result

**確認**　禁止と積極的な義務を区別し、利用報告を広く許す説明を避ける。

1.0比較 項19 ・ 1.7草案 §5.4 ・ 1.7草案 §5.1 ・ 凍結付録 1.6-90 ・ 凍結付録 1.6-91 ・ PR案 ・ 差分

#### DELTA17-0016　担保権者に実際の行使を要求しない

債権者は権利行使の資格を得たが請求をまだ送っていない。

**元の表現**

> holders of a security interest who come to enforce it

**差替え案（+6 語）**

> holders of a security interest who become entitled to enforce the relevant right, claim or application

**確認**　§7.2(b)と旧1.6-64に照らし、取得、権限発生、行使の三時点を別に扱う。

1.4比較 1.7-48 ・ 1.7草案 §7.2 ・ 1.7草案 §7.5 ・ 1.4 §2.8 ・ 1.4 §2.9 ・ 1.4 §12.4 ・ 凍結付録 1.6-64 ・ PR案 ・ 差分

#### DELTA17-0017　特許権者を助ける契約の基準日を固定する

適用以前の契約に、適用後の変更で援助義務だけが加わった。

**元の表現**

> Paragraph (b) lets the Dedicator assist the owner of a patent claim it does not own, where a contract made before the Dedication requires it

**差替え案（+11 語）**

> Paragraph (b) permits assistance to the owner of a patent claim the Dedicator can enforce but does not own, to the extent required by a pre-existing contract as it stood when the Dedicator applied the Dedication

**確認**　§2.5(b)の行使資格と当時の契約文面に限定する。§2.5(d)に例外を移さない。

1.4比較 1.7-21 ・ 1.7草案 §2.5 ・ 1.7草案 §2.3 ・ 1.4 §5.1 ・ 1.4 §5.2 ・ 1.4 §6.4 ・ 1.4 §8.6 ・ 凍結付録 1.6-54 ・ PR案 ・ 差分

#### DELTA17-0018　通知不足でも別経路での適用を残す

投稿画面に通知はないが作者が同じファイルを別途ACDで公開済みである。

**元の表現**

> therefore give You nothing from their authors under this Dedication.

**差替え案（+13 語）**

> do not by that submission alone give You rights from their authors under this Dedication. Check for a separate application by the author.

**確認**　既知の限界§2項25と照合し、単に投稿した効果と先行適用を区別する。

1.4比較 1.7-10 ・ 1.7草案 §1.11 ・ 1.7草案 §10.4 ・ 1.7草案 §10.2 ・ 1.4 §1.9 ・ PR案 ・ 差分

#### DELTA17-0019　投稿条件が利用に義務を課す場合を拾う

モデル出力の利用時に監査報告を要求するが、利用自体は禁止しない。

**元の表現**

> if they do not restrict the use of the Work or a Result.

**差替え案（+5 語）**

> if they neither restrict nor impose an obligation in respect of use of the Work or any Result.

**確認**　§5.4(d)の二つの除外条件を残し、§1.11の別条件の扱いも確認する。

1.4比較 1.7-37 ・ 1.7草案 §5.4 ・ 1.7草案 §5.1 ・ 1.4 §2.6 ・ 1.4 §5.2 ・ PR案 ・ 差分

#### DELTA17-0020　履行命令の対象をundertakingまで戻す

投稿の除外部分を明示する引受けだけが未履行となった。

**元の表現**

> and any order to perform a covenant.

**差替え案（+5 語）**

> and any order to perform a covenant or undertaking in this Dedication.

**確認**　§8.2末文と§10.4を照合し、履行命令と損害賠償を別の欄で評価する。

1.4比較 1.7-55 ・ 1.7草案 §8.2 ・ 1.7草案 §7.6 ・ 1.4 §14.1 ・ 1.4 §14.2 ・ PR案 ・ 差分

#### DELTA17-0021　直前の項の二つの解釈規則を特定する

8条に適用されないのが広い読みの原則か起草者不利の排除かで読者が割れる。

**元の表現**

> The rule of the item above does not apply to Section 8, so the disclaimer and the limit of liability are read without it, and it does not work in favour of a Dedicator or of a person Section 7.2 binds.

**差替え案（-5 語）**

> The recipient-favouring rule does not apply to Section 8. Section 9.1 also gives no preference to anyone acting as Dedicator or in a capacity bound under Section 7.2. Item 1.7-56 separately addresses construction against the drafter.

**確認**　一人が利用者でもある場合、資格を越えて不利にしない。第8条への§9.1全体の不適用を別途確認する。

1.4比較 1.7-57 ・ 1.7草案 §9.1 ・ 1.7草案 §8.1 ・ 1.7草案 §8.2 ・ 1.4 §15.1 ・ PR案 ・ 差分

#### DELTA17-0022　追加条件が寄与者の留保となる場合を明記する

一般公開の通知と寄与に添えた留保に同じ追加条件が書かれている。

**元の表現**

> A notice that adds terms to the Dedication, and a copyright notice

**差替え案（+8 語）**

> Except for a statement governed by Section 10.4, a notice that adds terms to the Dedication, and a copyright notice

**確認**　一般の追加条件だけでなく、寄与者に関する§10.4の特則へ誘導する。

1.4比較 1.7-60 ・ 1.7草案 §10.2 ・ 1.7草案 §10.4 ・ 1.4 §16.2 ・ PR案 ・ 差分

#### DELTA17-0023　秘密でない代理受領と外部公開を区別する

公開前の原稿を、守秘義務のない公開代行者だけに渡す。

**元の表現**

> to the public or to an outsider who is not bound to confidence

**差替え案（+15 語）**

> to the public or to someone receiving it neither on that person's behalf nor under a duty of confidence, subject to the separate Contribution route in Section 10.4

**確認**　受領者が誰のために受け取るかを確認し、寄与の別経路を消さない。

1.4比較 1.7-59 ・ 1.7草案 §10.2 ・ 1.7草案 §10.4 ・ 1.4 §16.2 ・ PR案 ・ 差分

#### DELTA17-0024　管理団体の特定に必要な時点を加える

外部管理下の素材を初版の適用後に追加した。

**元の表現**

> the right, in a form that accompanies the Work.

**差替え案（+20 語）**

> the rights when applying the Dedication to that material or including it in the Work, in an accompanying form a person or automated system can use to identify them.

**確認**　既存データが後から加わる場合にも、団体・素材・権利を識別できるか確認する。

1.4比較 1.7-23 ・ 1.7草案 §2.5 ・ 1.4 §5.1 ・ PR案 ・ 差分

#### DELTA17-0025　受諾不要の一文に続く申込みを明示する

受諾が求められる法域を仮定し、受領後の初回行為前に条文を読む。

**元の表現**

> Section 4.2 says only *"You need not know of or accept this Dedication"*, so

**差替え案（+11 語）**

> Section 4.2 first says *"You need not know of or accept this Dedication"* and then provides for an offer where acceptance is required. Even so,

**確認**　申込みと受諾通知の放棄を読んでもなお残る時点の問題に限定する。

既知の限界 §3.20 ・ 1.7草案 §4.2 ・ 1.7草案 §2.4 ・ PR案 ・ 差分

#### DELTA17-0026　署名の擬制と別紙への署名を区別する

紙の署名はないが投稿と通知の組が保存されている。

**元の表現**

> Contributors sign nothing, so

**差替え案（+21 語）**

> Section 10.4 treats the submission and notice as the submitter's signature to the extent the law permits. It asks for no separate signed instrument, so

**確認**　投稿者と権限を与えた者を区別し、各法域での充足を保証しない。

既知の限界 §3.21 ・ 1.7草案 §10.2 ・ 1.7草案 §10.4 ・ PR案 ・ 差分

#### DELTA17-0027　完成品の保護を実際の許諾成立に限定しない

特許の支配を欠くが、製造行為の種類と侵害原因は§2.3に該当する。

**元の表現**

> protects anyone who obtains a thing made by a licensed act.

**差替え案（+18 語）**

> protects anyone who obtains, directly or indirectly, a thing made by an act described in Section 2.3, in respect of that thing. Test the covenant separately from the licence.

**確認**　§2.5(b)の記載を用いる。直接・間接の取得、対象物、実際の支配を分け、特許の許諾そのものが成立したと書かない。

1.4比較 1.7-22 ・ 1.7草案 §2.5 ・ 1.7草案 §2.3 ・ 1.7草案 §7.4 ・ 1.4 §5.1 ・ 1.4 §5.2 ・ 1.4 §7.1 ・ 1.4 §8.6 ・ 1.4 §12.2 ・ 既知の限界 §2.9 ・ PR案 ・ 差分

#### DELTA17-0028　登録書類への署名拒否と賠償の例外を分ける

署名しないことが単なる遅延の場合と故意の非行に当たると仮定した場合を比べる。

**元の表現**

> The limit of Section 8.2 does not limit an order to sign, but it does limit damages for not signing.

**差替え案（+10 語）**

> Section 8.2 does not limit an order to sign. Its limitation can apply to damages for failure to sign, subject to the exceptions in Section 8.2 and to applicable law.

**確認**　§8.2(a)(b)が働く場合まで一律に賠償が制限されると書かない。命令と損害の論点は分離する。

1.4比較 1.7-52 ・ 1.7草案 §7.6 ・ 1.7草案 §8.2 ・ PR案 ・ 差分

## 使う前に読む注（5 人の読みの「直し」）

元の字は直していない。使うときは、右の行のとおりに読む。全部の読みは [READINGS-2.md](READINGS-2.md)。

| 記号 | 注 |
| :-- | :-- |
| 0001〜0028 | 28 とも当たっていた。0016〜0024・0027・0028 は変更の一覧に、0025・0026 は開示の一覧に入れ、0001〜0015 は 1.0 からの差の冊を条ごとに書き直して消した（本文・ドシエ・2026-12-25） |
