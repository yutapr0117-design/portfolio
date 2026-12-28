# ORDER17B の手書きの冊 1/3（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `6008de3e63bb63bd…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `ORDER17-NNNN` で、前に受けた別の zip と重なる。この置き場では `ORDER17B` と呼ぶ。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 最初の判断

優先12組の本文　／　全件索引　／　26分野の対応表

### 1　複製を受け取った会社が翌月に権利を買う

0001 と 0003 で、①複製を持つだけ、②著作権を購入、③買主自身が改めて適用、の三場面を比べる。①で通常の利用に手続を求めないこと、②で購入した権利に関する約束をどう読むか、③で初めて買主自身が献呈者となる経路を区別する。後で資産の一部を売るとき、誰が約束を守る必要があるかが変わるなら、OSDの検討後にも重要な曖昧さが残る。

**推奨**　0009 の三つに分けた例外を元の§4.1と読み比べる。二つ目の例外を独立させるのは、権利を取得した人にも義務を認める選択になり得る。誤字の修正として処理しない。買主がもともと持っていた特許は 0034 で別に調べる。

### 2　同じ配布物で既存手段を試す

0015 の仮想例を使う。ソフトから抽出した表だけを販売する場合、比較相手がソフトの複製に課す条件が実際に発動するかが先決。複製がない場合に表示負担だけを理由にするのは弱い。元のソフトを一部同梱する場合は別の行にする。

| 確認対象 | まず検討する反例 | 主張を保留する条件 |
|---|---|---|
| 由来と権限 | ソフトは評価だけに使用した。特許を持つが支払義務付き | §2.3の対象と権限を立証できない |
| UPL | 既知の製品を指定でき、許諾者の寄与もある | 指定で足りるか、同梱条件が問題にならない |
| Blue Oak | 事後に取得した権限でも足り、リンクで通知できる | 実際の配布に障害がない |
| Apache | 必要な組合せが範囲内で、特許終了事由とも無関係 | 権利の不足が特定できない |
| 0BSD・MIT-0・Unlicense | 明示の特許許諾を必要とする事情がない | 広い既存の許可で目的を達成できる |

**現段階の結論**　新設の必要性は未実証。別々の事例の不利益を足し合わせず、単一の案件で足りない効果と確認資料を示す。0020 で専門家へ確認したい点を絞り、0021 で実際の改変配布を点検する。独立した採用実績や法務意見の代用にテスト件数を使わない。

### 3　秘密の寄稿で日付を二つに分ける

0049 のAは実送信、Bは部分的な別条件の通知、Cは外部検証者への適格な交付、Dは一般公開。Eは収録、Fは監査。この例ではBがCより前、CがFより前と分かるが、AとB、BとDの関係が不明。

- A → B → E → C → D → F なら甲だけが該当。実送信後でも初提供前に狭い通知がある。
- B → A → E → C → D → F なら両方が該当。実送信日を期限とする対照でも間に合う。
- A → E → D → B → C → F なら両方とも該当しない。一般公開の方が先である。

0012 は守秘寄稿の権利保有と処分へ遡る語だけを試す。狭い通知の期限と、投稿者自身が献呈を拒む時点は分けておく。実送信後に行った担保設定を遡って扱う問題は 0025 に残る。

## 個別の検討案 48組

### ORDER17-0001　OSDの確認後にも残る曖昧さを別に判定する

13件の検討で受領者の自由が失われないとしても、例えば後の権利者が負う約束は変わり得る。「どのOSD項目を満たすか」と「当事者にとって差が重要か」は別々に答える必要がある。

対象　[既知の限界 L50](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L50)

完了条件　譲受人について義務の有無で実務が動く例を一つ挙げられること。OSD全項の不適合や適合をこの追記だけで宣言しない。

新規基準3　｜　[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294)・[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)

該当箇所の英文を次のようにする。草案本文には触れない。

> What this does not show. Even if both readings preserve every OSD freedom, a difference can still be material under the separate standard for ambiguity in a new licence. For example, ask which promises a buyer of the rights must keep under item 16, and what that buyer would have to do differently.

確認　譲受人について義務の有無で実務が動く例を一つ挙げられること。OSD全項の不適合や適合をこの追記だけで宣言しない。

[変更前の段落](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L50)　／　同じ段落への既存修正と併用するときは統合後の意味を見直す。

### ORDER17-0002　派生物に同条件を選ぶ配布例を明記する

適応物の語に収まらないと主張される派生物を、改変者が同じ条件で配りたい。§4.3を補助線にする場合も、他の作者の権利まで処分できるとは言えない。

対象　[既知の限界 L93](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L93)

完了条件　同条件での改変バイナリと別条件での集合物を区別し、一般許諾で説明できないときに論点を再開できること。

OSD 3　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165)・[§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314)・[§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397)

該当箇所の英文を次のようにする。草案本文には触れない。

> Test a modified binary offered on the original terms. Section 4.3 leaves the choice of terms open for the Work and adaptations or collections containing it. If the binary is a derivative outside those words, identify the basis in the general grant in Section 2.2 or flag the gap. Check the modifier’s own rights separately. The four modification words

確認　同条件での改変バイナリと別条件での集合物を区別し、一般許諾で説明できないときに論点を再開できること。

[変更前の段落](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L93)　／　同じ段落への既存修正と併用するときは統合後の意味を見直す。

### ORDER17-0003　後の権利者が持つ二つの立場を試す

複製を受け取った会社が翌月に著作権も取得する。§7.2の拘束を献呈者にだけ掛ける読みでは、会社は自ら献呈していないため例外から外れる。

対象　[既知の限界 L109](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L109)

完了条件　購入前、購入後、自社から別途適用した後を区別できること。会社固有の特許を購入対象に含めない。

新規基準3　｜　[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294)・[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62)

該当箇所の英文を次のようにする。草案本文には触れない。

> Compare the same firm before and after it buys a covered right. Does the purchase bind it as to the acquired right even though it never dedicated the Work itself? Keep the permissions it already held as a recipient in a separate column. The reference is left unchanged

確認　購入前、購入後、自社から別途適用した後を区別できること。会社固有の特許を購入対象に含めない。

[変更前の段落](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L109)　／　同じ段落への既存修正と併用するときは統合後の意味を見直す。

### ORDER17-0004　学習の立証に失敗しても二つの経路を消さない

特徴を学習したか再現できない案件で、配付したサンプルコード自体が同じ手法を具体化している。学習経路の証拠だけを求めると別の根拠を見落とす。

対象　[既知の限界 L87](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L87)

完了条件　学習の証跡がなくても教示・具体化を調べ、単なる処理記録しかない例では結論を保留すること。

新規基準7　｜　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90)・[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102)

該当箇所の英文を次のようにする。草案本文には触れない。

> Before treating failure to prove learning as decisive, ask whether the Work independently teaches or embodies the feature, or whether the feature was extracted from its content. A processing log alone settles none of those questions. Control of the claim remains a separate inquiry. The text does not decide the burden of proof

確認　学習の証跡がなくても教示・具体化を調べ、単なる処理記録しかない例では結論を保留すること。

[変更前の段落](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L87)　／　同じ段落への既存修正と併用するときは統合後の意味を見直す。

### ORDER17-0005　独占許諾の継続と新しい支援を分ける

献呈前の独占許諾が残る事例と、献呈者が請求資料を新たに提供する事例は区別できる。第三者が請求できるという説明だけでは献呈者側のリスクが見えない。

対象　[既知の限界 L46](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L46)

完了条件　既存許諾の存続だけで責任を断定せず、新規支援には法令による強制の有無を確認すること。

新規基準6　｜　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)・[§6.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L416)

該当箇所の英文を次のようにする。草案本文には触れない。

> The licences of Sections 2.2 and 2.3 are the same on either reading. The practical difference is on the Dedicator’s side. Compare leaving the earlier licence in force with supplying new assistance to enforce a covered claim, then test the distinct limits in Section 8.2(c).

確認　既存許諾の存続だけで責任を断定せず、新規支援には法令による強制の有無を確認すること。

[変更前の段落](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L46)　／　同じ段落への既存修正と併用するときは統合後の意味を見直す。

### ORDER17-0006　関連会社の持株と約束する権限を区別する

支配の定義に関して、別ライセンスの許諾可能性を引くと、会社集団を一人の許諾者とする定義まで同じと読まれかねない。

対象　[既知の限界 L79](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L79)

完了条件　株式だけの場合、権限の授与がある場合、献呈者から請求を取得した場合を区別すること。原文に続く文頭を大文字にする。

新規基準1　｜　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90)・[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397)

該当箇所の英文を次のようにする。草案本文には触れない。

> Here the test for control concerns power to make the covenant about this particular claim. Share ownership alone does not establish that power. Also check whether the affiliate holds the claim through the Dedicator. The comparison with licensability under other texts does not import their definitions of the parties.

確認　株式だけの場合、権限の授与がある場合、献呈者から請求を取得した場合を区別すること。原文に続く文頭を大文字にする。

[変更前の段落](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L79)　／　同じ段落への既存修正と併用するときは統合後の意味を見直す。

### ORDER17-0007　処理結果の保証と損害制限を分ける

処理結果に関する損害が§8.2に明記されていても、§8.1の保証否認がどの物を指すかは別の問いになる。

対象　[既知の限界 L43](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L43)

完了条件　原作を一部含む結果を例に、どの部分の保証を問うのかと、対象損害の例外があるかを別欄に置けること。

新規基準4　｜　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L480)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)・[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102)

該当箇所の英文を次のようにする。草案本文には触れない。

> On the narrower reading, Section 8.1 leaves open any warranty the law might imply for the Dedicator’s own Result. On the wider reading the disclaimer extends to it. In both cases, test the remedy separately under Section 8.2, including its exceptions.

確認　原作を一部含む結果を例に、どの部分の保証を問うのかと、対象損害の例外があるかを別欄に置けること。

[変更前の段落](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L43)　／　同じ段落への既存修正と併用するときは統合後の意味を見直す。

### ORDER17-0008　複製の提供者と措置を付した人を混同しない

第三者から受け取った複製について、その第三者が提供したという一点では、§5.2の許可が対象とする措置の設定者は判明しない。

対象　[既知の限界 L31](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L31)

完了条件　第三者が複製を提供した場合でも、献呈者由来の措置と第三者独自の措置を別に読めること。不行使の約束の範囲は独立に確認する。

OSD 7　｜　[§5.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L333)・[§7.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L428)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)

該当箇所の英文を次のようにする。草案本文には触れない。

> For the authorisation in Section 5.2, the identity of the supplier of a copy and the identity of the person who applied a measure are separate questions. Keep the express limit to measures applied by or on behalf of the Dedicator in view. What is split is the reach

確認　第三者が複製を提供した場合でも、献呈者由来の措置と第三者独自の措置を別に読めること。不行使の約束の範囲は独立に確認する。

[変更前の段落](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L31)　／　同じ段落への既存修正と併用するときは統合後の意味を見直す。

### ORDER17-0009　§4.1の例外を人別に列挙する

会社が権利を取得しても献呈者にはならない。§7.2を独立させて、受領者の自由と購入した権利についての約束を同時に読めるか試す。

原文の対象

> other than in Your capacity as a Dedicator, so far as Section 7.2 binds You, or as Section 8 states.

採否の確認　§7.2の対象外の受領者に追加の作業が生じる読み、または§8を作為義務とする読みが残れば見送る。譲受人の扱いを一方に決めるため実質変更になり得る。

新規基準3　｜　[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294)・[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)

比較資料に次の置換案を記録する。

> except (a) in Your capacity as a Dedicator, (b) to the extent Section 7.2 binds You, or (c) as stated in Section 8.

空白区切りで +3 語。単独で試すと本文は 5,254 語。

判定　§7.2の対象外の受領者に追加の作業が生じる読み、または§8を作為義務とする読みが残れば見送る。譲受人の扱いを一方に決めるため実質変更になり得る。

通常の差分は検討資料だけを追加する。本文を試す追加差分はZIP内の `trials/ORDER17-0009.patch`。採用時は版間の説明と検査を一緒に見直す。

### ORDER17-0010　通知例で特許の範囲と権利の留保を区別する

見本前段の権利を一切残さないという印象は、許諾権限のない特許や従前の管理委託がある配布に合わない。要約の冒頭を受領時の説明に限定する。

原文の対象

> No rights in this work are reserved. No conditions are imposed on the work.

採否の確認　告知を読んだだけで第三者の権利がすべて消えたと思わせないこと。再配布の自由が受領だけに縮んだ印象を生むなら不採用。§1.11用の事前表示は保持する。

新規基準4　｜　[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531)・[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)

比較資料に次の置換案を記録する。

> Mere receipt imposes no duties. Sections 2 and 6 describe the rights affected and the limits of the grants.

空白区切りで +5 語。単独で試すと本文は 5,256 語。

判定　告知を読んだだけで第三者の権利がすべて消えたと思わせないこと。再配布の自由が受領だけに縮んだ印象を生むなら不採用。§1.11用の事前表示は保持する。

通常の差分は検討資料だけを追加する。本文を試す追加差分はZIP内の `trials/ORDER17-0010.patch`。採用時は版間の説明と検査を一緒に見直す。

### ORDER17-0011　再許諾の権限が後に広がる場合を明記する

上流から得た権利について、いつ権限を得たかと、過去の行為が救われるかを分離したい。元の許諾で直接許される経路を残す。

原文の対象

> the licence in Section 2.2 reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant without breaching an obligation to, or incurring a payment to, another person.

採否の確認　上流の許可が既にある場合と後から得た場合で点検する。支払が許諾そのもの以外に付随する場合や条件付き再許諾の射程が変われば見送る。遡及を決めない。

OSD 7　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)・[§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397)

比較資料に次の置換案を記録する。

> the grant extends only to what the Dedicator can grant, when first holding that right under this Dedication or later, without breaching an obligation to another person or owing that person a payment for the grant.

空白区切りで +0 語。単独で試すと本文は 5,251 語。

判定　上流の許可が既にある場合と後から得た場合で点検する。支払が許諾そのもの以外に付随する場合や条件付き再許諾の射程が変われば見送る。遡及を決めない。

通常の差分は検討資料だけを追加する。本文を試す追加差分はZIP内の `trials/ORDER17-0011.patch`。採用時は版間の説明と検査を一緒に見直す。

### ORDER17-0012　守秘寄稿の送信と公開の呼び分け

§10.2専用の擬制の後に送信時点を指す語が再登場する。実送信と初提供の間に特許出願を移転した場合にどこまで遡るかを明示する。

原文の対象

> the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission.

採否の確認　初提供されなかった案件に義務を先取りしないこと。遡及的な履行が不可能になる場合は法務判断を優先する。§10.2の狭い通知の期限は変えない。

新規基準6　｜　[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)・[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549)・[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463)

比較資料に次の置換案を記録する。

> the Dedication so applied also reaches every right the person held at actual submission. Sections 7.2 and 7.5 then apply from that actual submission.

空白区切りで -1 語。単独で試すと本文は 5,250 語。

判定　初提供されなかった案件に義務を先取りしないこと。遡及的な履行が不可能になる場合は法務判断を優先する。§10.2の狭い通知の期限は変えない。

通常の差分は検討資料だけを追加する。本文を試す追加差分はZIP内の `trials/ORDER17-0012.patch`。採用時は版間の説明と検査を一緒に見直す。

### ORDER17-0013　旧授権の存続だけを新規の授権から外す

既存の独占許諾を維持する行為が続く授権かを決める際、許諾先の身元を公開させず、新たな行使支援は別に残す選択肢を試す。

原文の対象

> Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator.

採否の確認　合意更新や訴訟支援まで免責する読みなら見送る。継続自体を違反とする保護を狭め得るうえ、第三者の請求は残る。既存検討LH-141と併読する。

新規基準3　｜　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)・[§6.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L416)

比較資料に次の置換案を記録する。

> Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator. For paragraph (d), the mere continuation of an exclusive licence granted before this Dedication was applied is not a new authorisation or assistance.

空白区切りで +23 語。単独で試すと本文は 5,274 語。

判定　合意更新や訴訟支援まで免責する読みなら見送る。継続自体を違反とする保護を狭め得るうえ、第三者の請求は残る。既存検討LH-141と併読する。

通常の差分は検討資料だけを追加する。本文を試す追加差分はZIP内の `trials/ORDER17-0013.patch`。採用時は版間の説明と検査を一緒に見直す。

### ORDER17-0014　申請署名に伴う身元開示の基準を決める

請求後に献呈者が自分の実名を初公表した。署名時点で例外を判定する案と請求時点で固定する案では対応が変わる。

原文の対象

> The Dedicator need not thereby disclose publicly any identity the Dedicator has not already disclosed publicly.

採否の確認　第三者による漏えいしかないときは公表を強いないこと。請求の後に状況が変わることが履行時期の操作に繋がる場合は見送る。

新規基準6　｜　[§7.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L472)・[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)

比較資料に次の置換案を記録する。

> Signing need not make public an identity that the Dedicator has not itself made public by the time of signing.

空白区切りで +4 語。単独で試すと本文は 5,255 語。

判定　第三者による漏えいしかないときは公表を強いないこと。請求の後に状況が変わることが履行時期の操作に繋がる場合は見送る。

通常の差分は検討資料だけを追加する。本文を試す追加差分はZIP内の `trials/ORDER17-0014.patch`。採用時は版間の説明と検査を一緒に見直す。

### ORDER17-0015　配布物を固定し、同じ案件で新設の必要性を試す

一つの説明で、ソース配布では表示負担を、別の製品では特許を持ち出すと、既存の選択肢では両立できない具体的な一件が分からない。

判断条件　同一の配布経路で、許諾の必要性、当該条件が現実に支障となる事情、比較先で足りない理由の三つが揃うこと。独立した実案件の裏付けがない現時点では仮説に留める。

照合先　[UPL-1.0](https://opensource.org/license/UPL-1.0)　[BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0)　[Apache-2.0](https://opensource.org/license/Apache-2.0)

新規基準7　｜　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)・[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)・[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102)

仮説は、制御用ソフトの提供者が持つ特許の特徴を、そのソフトを処理して得た表から学んだ配布用実装。元コードのない表だけを販売する経路と、同じ表に元コードの一部を同梱する経路を比べる。各経路の中で表示と特許を同時に比較する。単なる評価や選択なら§2.3(b)の前提自体を問い直す。

> For the same release, identify the shipped bytes, the controlled claim, the feature and its origin, the notice obligation actually triggered, and the closest existing licence. Withdraw the gap claim for that release if an existing text meets the documented need.

確認　同一の配布経路で、許諾の必要性、当該条件が現実に支障となる事情、比較先で足りない理由の三つが揃うこと。独立した実案件の裏付けがない現時点では仮説に留める。

[UPL-1.0](https://opensource.org/license/UPL-1.0)　[BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0)　[Apache-2.0](https://opensource.org/license/Apache-2.0)

### ORDER17-0016　UPLで出荷先を事前指定できる場合を先に試す

配布先が既知の製品なら、出力一般を名指ししなくてもUPLのLarger Worksで満たせる可能性がある。

判断条件　対象製品を事前に列挙でき、特許範囲も実際の表示要件も満たせる場合、その製品の比較から新設の主張を外す。未指定という一点で不許諾とはしない。

照合先　[UPL-1.0](https://opensource.org/license/UPL-1.0)

新規基準7　｜　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)・[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102)

製品Hをリストに記載し、許諾者がそこに当該ソフトを寄与する事実を確認する。次にHを未指定の第三者製品に置き換える。両方で対象特許、許諾の権限、ソフトの複製または実質的部分を渡すかを記録する。表だけの販売に表示義務があるとは仮定しない。

> Test the listed product and the unlisted downstream product separately. Show the licensor’s contribution to each and identify exactly what portion of the Software ships.

確認　対象製品を事前に列挙でき、特許範囲も実際の表示要件も満たせる場合、その製品の比較から新設の主張を外す。未指定という一点で不許諾とはしない。

[UPL-1.0](https://opensource.org/license/UPL-1.0)

### ORDER17-0017　Blue Oakの後発特許とリンクによる表示を反証に使う

後に許諾できる特許を拾うという特徴だけを独自性に数えるとBlue Oakの特許条項に反例がある。

判断条件　リンクで問題が解決し、当該特許の利用にも足りるなら、その利用例を除く。通知の是正手段があることと最初から表示を求めないことを区別する。

照合先　[BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0)

新規基準7　｜　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90)・[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)

同じ実装につき後で特許の支配を取得する。ソフトの一部を渡す版でリンク配布が実際に可能かを確かめる。表だけを渡す版では、このソフトについての特許許諾がどこまで伸びるかを調べ、通知の発動は別に判定する。

> Compare later licensing power, the object covered by the patent grant and whether a licence link can travel with the specific delivery. Record the notice cure separately.

確認　リンクで問題が解決し、当該特許の利用にも足りるなら、その利用例を除く。通知の是正手段があることと最初から表示を求めないことを区別する。

[BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0)

### ORDER17-0018　Apacheの組合せ許諾と特許訴訟の範囲を限定して比べる

「特許訴訟をすると常に終了」とする前提で比較すると、無関係の製品紛争まで差に計上してしまう。

判断条件　無関係な訴訟だけの対照例と所定の主張を含む反訴例とで結論を分ける。この案件で終了事由が問題にならない場合は差別化の根拠から外す。

照合先　[Apache-2.0](https://opensource.org/license/Apache-2.0)

新規基準7　｜　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294)・[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

同じ寄稿単独、提出先の原作と組み合わせた場合、結果だけを使う場合で必要な請求項を特定する。Apache §3では対象の原作や取り込まれた寄稿についての所定の侵害主張かを調べる。§4の再配布条件は第二段階で確認する。

> Compare a claim necessarily infringed by the contribution or its combination with the submitted-to work. Separate an unrelated lawsuit from an allegation covered by the patent-termination clause.

確認　無関係な訴訟だけの対照例と所定の主張を含む反訴例とで結論を分ける。この案件で終了事由が問題にならない場合は差別化の根拠から外す。

[Apache-2.0](https://opensource.org/license/Apache-2.0)

### ORDER17-0019　表示を求めない既存三案で十分な場合を記録する

特許明記がないことだけで許諾が一切ないと判断すると、既存手段の実用性を過小評価する。

判断条件　比較先のいずれかで足りる場合は記録を残して除外する。黙示許諾は法務判断に残し、実際の権利保有や導入例を創作しない。

照合先　[0BSD](https://opensource.org/license/0BSD)　[MIT-0](https://opensource.org/license/MIT-0)　[Unlicense](https://opensource.org/license/Unlicense)

新規基準7　｜　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§2.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L152)・[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)

同じ小さな実装について、支配する関連請求項が見つからない例をまず記録する。0BSDの短い広範な許可、MIT-0の複製取得者への許可、Unlicenseの公有への献呈と個別のソフトウェア利用文言を別々に当てる。次に明示の特許許諾を求める取引根拠がある場合だけ追加で比較する。

> Document whether an express patent grant is actually needed for this delivery. Silence on patents is insufficient evidence of the absence of all permission.

確認　比較先のいずれかで足りる場合は記録を残して除外する。黙示許諾は法務判断に残し、実際の権利保有や導入例を創作しない。

[0BSD](https://opensource.org/license/0BSD)　[MIT-0](https://opensource.org/license/MIT-0)　[Unlicense](https://opensource.org/license/Unlicense)

### ORDER17-0020　専門家に渡す三つの未決事例を短くする

一般的な適法性の質問では、どの事実で結論が変わるかも、誰の立場に立つかも分からない。

判断条件　法務レビューの実施、対象の版、担当者の見解を原本で確かめるまで未確認とする。公開できない資料や氏名の提示を利用条件にしない。

照合先　[OSIの審査手順](https://opensource.org/licenses/review-process)

新規基準6　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165)・[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)・[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

① 自社の秘密寄稿を公開前に担保に入れた。初提供後に§7.5を履行できるか。② 上流の支払制約が外れたが後日契約が終了した。§2.2の権限取得前、存続中、終了後の利用を分ける。③ 公開後に対象の出願を売り、譲受人の下で登録された。§2.5(b)と§2.3のどちらを誰に対して使えるか。各件で法域、当事者、原本の日付、第三者への効力、必要な修正を回答欄に置く。

> For each case, record jurisdiction, relevant instrument, actor, operative date, effect against a later holder and the smallest necessary change. Leave unreviewed questions marked open.

確認　法務レビューの実施、対象の版、担当者の見解を原本で確かめるまで未確認とする。公開できない資料や氏名の提示を利用条件にしない。

[OSIの審査手順](https://opensource.org/licenses/review-process)

### ORDER17-0021　提出時の四つの明示事項を実際の配布で確認する

受領者に条件がないという一文では、同条件での改変配布、主体、分野、同梱物の四つを個別に説明できない。

判断条件　全10項への適合確認を前提に、特に3・5・6・9の明示的な確認を本人が行える材料を残す。適合宣言、投稿文、提出版の切替を自動生成しない。

照合先　[OSIの審査手順](https://opensource.org/licenses/review-process)　[Open Source Definition](https://opensource.org/osd)

OSD 3・5・6・9　｜　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165)・[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)・[§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314)・[§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L327)

同じ改変済みコンパイラを扱う。3は改変バイナリを同条件で配る経路を実演する。5は個人を会社に置換し役割を固定する。6は教育利用を商用受託に置換する。9は別作者の有償ツールを同じ媒体に足す。献呈者が販売もする場合に§5.1と§5.4(c)が及ぶ範囲も別に記録する。

> Keep the program fixed. Change the distributor, use or neighbouring program one at a time, and explain distribution of a modified executable on the original terms. Escalate any extra requirement that follows the unrelated program.

確認　全10項への適合確認を前提に、特に3・5・6・9の明示的な確認を本人が行える材料を残す。適合宣言、投稿文、提出版の切替を自動生成しない。

[OSIの審査手順](https://opensource.org/licenses/review-process)　[Open Source Definition](https://opensource.org/osd)

### ORDER17-0022　前後関係の照合器を検討用に置く

出来事の一部しか分からないのに一つの並びで断定していないか。

完了条件　記録と両立する全順序、甲乙の答えの内訳、必要な比較の最小組数、各比較を外せない実例を再現する。

新規基準3　｜　[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549)・[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)・[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)

標準ライブラリだけで動く検算器を追加する。同じ差分の topics.json に26分野の定義を収録する。取り込み後は検査する個別JSONのパスを引数に指定する。全件実行は同梱の lab/ で python3 replay.py。

一つの記録の期待件数を変えると一致しなくなることを確かめる。標準の試験は一定の事実を仮定した順序の計算だけを対象とする。

### ORDER17-0023　守秘寄稿の一部を別条件にする期限

監査までに寄稿の適用時が来ており、当該部分は別条件として扱えるか。

投稿時の全面留保はない。Bは投稿者が当該部分だけに置く有効な狭い通知で、以後残る。CとDはどちらも寄稿を含み、所定の表示がある。

A 寄稿を守秘下で送る　／　B モジュールに別ライセンスを明記　／　C 本人の代理ではない社外検証者へ守秘なしで初交付　／　D 一般公開　／　E 寄稿先に初収録　／　F 配布範囲を監査

前提の順序　A→E、E→C、E→D。矢印は前後関係を示す。同時発生を除く。

甲　CとDの早い方までにBがあれば区別する。

乙　実送信AまでにBが必要とする。

着眼語　“the time it is submitted”　／　[変更一覧 1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。§10.4の全面留保にも猶予があると読む場合は見送る。Cは単なる社内共有を含まない。

OSD 7　｜　[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549)・[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)・[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121)

英語の説明案を内部メモに記録する。

> For a confidential Contribution, use the first qualifying release that includes it to test a narrower notice. Test a contributor’s refusal to dedicate at the original submission instead.

ORDER17-0049 の例　B→C、C→F が追加で分かるとき

- 両方とも該当せず　A → E → D → B → C → F
- 甲のみ該当　A → B → E → C → D → F
- 両方とも該当　B → A → E → C → D → F

確認する記録　送信控え、タグ、外部検証者への納品記録、対象ファイルの版

留保　§10.4の全面留保にも猶予があると読む場合は見送る。Cは単なる社内共有を含まない。

関連試験　ORDER17-0049 〜 ORDER17-0152。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0024　守秘寄稿の送信時に持っていた権利

監査までに送信時の保有を含む射程に入ったか。

権利は対象コードの著作権。送信・初提供・それ以後の取得だけを比較し、手放した権利の対抗力は扱わない。

A 守秘下で送る　／　B 投稿者が対象の権利を取得　／　C 同じ権利を手放す　／　D 収録版を守秘なしで初提供　／　E 監査を実施　／　F 別の経路で同じ権利を再取得

前提の順序　A→D、B→C、C→F。矢印は前後関係を示す。同時発生を除く。

甲　初提供後、送信時または初提供時の保有と、初提供後で監査までの取得を数える。

乙　初提供時かそれ以後の保有だけを数える。

着眼語　“every right the person held when it was submitted”　／　[変更一覧 1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。中間期だけの保有については両規則とも積極的な根拠を返さない。射程外と断定せず§7.5を別途確認する。

新規基準3　｜　[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)・[§1.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L80)・[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549)

英語の説明案を内部メモに記録する。

> At the first qualifying release, also check rights held at actual submission. Flag a right acquired and lost entirely in between for a separate reading.

ORDER17-0153 の例　A→C、C→D、B→A が追加で分かるとき

- 両方とも該当せず　B → A → C → E → D → F
- 甲のみ該当　B → A → C → D → E → F
- 両方とも該当　B → A → C → D → F → E

確認する記録　送信原本、取得証書、譲渡台帳、公開した版の記録

留保　中間期だけの保有については両規則とも積極的な根拠を返さない。射程外と断定せず§7.5を別途確認する。

関連試験　ORDER17-0153 〜 ORDER17-0224。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0025　守秘中の担保設定を後から点検する時点

初交付が済み、設定日と現在の権限の両方から§7.2(b)の確認先に挙げるか。

対象は§7.5に明記された権利。担保は残り、審査時に行使可能な相手だけを調べる。

A 秘密保持付きで投稿　／　B 担保を設定　／　C 担保権者が行使権限を取得　／　D 収録した版を適格な相手に初交付　／　E 担保権者が行使権限を失う　／　F 処分履歴の審査

前提の順序　A→D、B→C、C→E。矢印は前後関係を示す。同時発生を除く。

甲　初交付後に送信日に戻って対象処分を拾う。

乙　初交付後に設定した担保だけを拾う。

着眼語　“then apply as from its submission”　／　[変更一覧 1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。過去に一度だけ行使権限を得た者の拘束が消えるとは結論しない。初交付前の履行可能性も要検討。

新規基準6　｜　[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)・[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463)・[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433)

英語の説明案を内部メモに記録する。

> Once the release condition is met, review dispositions back to the original submission. For security interests, record enforcement power separately.

ORDER17-0225 の例　A→B、D→C、F→E が追加で分かるとき

- 両方とも該当せず　A → B → D → F → C → E
- 甲のみ該当　A → B → D → C → F → E
- 両方とも該当　A → D → B → C → F → E

確認する記録　送信ログ、公開ログ、設定契約、行使権限の発生・終了条項

留保　過去に一度だけ行使権限を得た者の拘束が消えるとは結論しない。初交付前の履行可能性も要検討。

関連試験　ORDER17-0225 〜 ORDER17-0286。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0026　初収録時の組合せと配布版

§2.3(a)で照合する本体の版に、連携部品が含まれるか。

§10.4のみで献呈したパッチ。所定の組合せ要件を満たす連携部品の同一版を戻す。処理結果の経路は扱わない。

A パッチを送信　／　B パッチを本体に初収録　／　C 本体に連携部品を追加　／　D 連携部品を削除　／　E 初収録後の配布版を作成　／　F 連携部品を再投入

前提の順序　A→B、B→E、C→D、D→F。矢印は前後関係を示す。同時発生を除く。

甲　Bの本体を参照する。

乙　配布版Eを参照する。

着眼語　“first inclusion in it”　／　[変更一覧 1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。部品の存在だけで侵害、設計上の関係や許諾権限は決まらない。別系統への移植では対象本体から再特定する。

新規基準3　｜　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)・[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121)

英語の説明案を内部メモに記録する。

> Record the target tree at first inclusion even if the first distributed build used a different dependency. Keep the submission tree for a contribution never included.

ORDER17-0287 の例　B→F、D→E、C→B が追加で分かるとき

- 両方とも該当せず　A → C → D → B → E → F
- 乙のみ該当　A → C → D → B → F → E
- 甲のみ該当　A → C → B → D → E → F
- 両方とも該当　A → C → B → D → F → E

確認する記録　送信先、初マージの木、部品履歴、配布タグ

留保　部品の存在だけで侵害、設計上の関係や許諾権限は決まらない。別系統への移植では対象本体から再特定する。

関連試験　ORDER17-0287 〜 ORDER17-0325。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。

### ORDER17-0027　特許を許諾できた期間と製造日

製造委託までに、献呈後の無償で許諾できる期間が一度でもあるか。

献呈者はBからEまで授権を受け、CからDまで第三者への支払が必要。それ以外の制約はなく、請求項と製造の関係は満たす。

A 献呈する　／　B 権限を取得　／　C 対価負担条項が発効　／　D 対価負担が終了　／　E 許諾権限そのものが終了　／　F 製造を委託

前提の順序　B→E、C→D。矢印は前後関係を示す。同時発生を除く。

甲　献呈から委託までのどこかで支払不要の権限があれば記録する。

乙　委託した瞬間の権限だけで記録する。

着眼語　“the Dedicator controls when this Dedication is applied”　／　[変更一覧 1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)

完了条件　甲と乙の答えが違う並びを特定し、次の限界を明示する。時点を問う検査に限る。既発生の許諾の存続、黙示許諾と不行使約束を一括処理しない。

新規基準3　｜　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)・[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90)・[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)

英語の説明案を内部メモに記録する。

> Ask whether a qualifying licensing window opened by the date of the act. Do not infer retroactive permission from a window that opened later.

ORDER17-0326 の例　A→F、B→C、D→E、D→F が追加で分かるとき

- 両方とも該当せず　B → C → D → E → A → F
- 甲のみ該当　A → B → C → D → E → F
- 両方とも該当　A → B → C → D → F → E

確認する記録　権限付与書、料金改訂履歴、製造指図書

留保　時点を問う検査に限る。既発生の許諾の存続、黙示許諾と不行使約束を一括処理しない。

関連試験　ORDER17-0326 〜 ORDER17-0434。甲乙は比較仮説で、両方が同等に妥当との評価を含まない。
