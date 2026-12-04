---
file: LICENSES/ACD-1.5-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-04
canonical-ref: LICENSES/ACD-1.5-CHANGELIST.md (採否の規則「方針」と、採った変更の記録先) / LICENSES/ACD-1.5.txt (試作の対象・この file は草案を上書きしない) / LICENSES/ACD-1.4-THIRD-CLARITY-TRIAL.md (1.4 の試作の 3 冊目・§15.54 が 1.5 の候補の始まり)
---

# ACD-1.5 草案の試作

1.4 は 2026-11-23 に確定・凍結した。1.5 の草案に入れる変更の試作をここに書く。草案を上書きせず、試作ごとに Before / After、欠陥、逆側、測定（`measure_clause_overlap.py --compare`・`measure_clause_clarity.py`）、反例、採否を書く。**採否は `ACD-1.5-CHANGELIST.md` の「方針」の規則で決める** —— 各変更は閉じる errata / SELF-AUDIT の番号か、消す読みの分岐（`ACD-1.4-UNIQUE-READING.md` の行）を書く。例外は、読みを変えずに文を分けるか語を減らす変更だけ。

試作の番号は 1.4 の T1〜T134 に続けて **T135 から**（版をまたいで番号を重ねない）。節番号はこの file の中で §1 から（§1〜§12 は 2026-11-30 に `ACD-1.5-EARLY-CLARITY-TRIAL.md` へ移した・同じ番号）。1.4 の試作の記録（`ACD-1.4-CLARITY-TRIAL.md`・`ACD-1.4-SECOND-CLARITY-TRIAL.md`・`ACD-1.4-THIRD-CLARITY-TRIAL.md`）は移さない。THIRD §15.54（文の長さ・S1〜S3）は 1.5 の候補として THIRD に残し、採るときはここに節を立てる。S3 は `ACD-1.5-EARLY-CLARITY-TRIAL.md` §4（T137）、S1・S2 は同じ冊の §8（T140・T141）で決め、THIRD §15.54 の 1.5 の候補はどれも採らないで終わった（2026-11-24）。

## §1〜§12 は `ACD-1.5-EARLY-CLARITY-TRIAL.md` へ移した（2026-11-30・1 字も変えていない）

n8 の前の試作（T135〜T146）と、その周りの点検の §1〜§12 は、この file が byte の advisory（Check 495・130,000）を越えたので、同じ番号のまま [`ACD-1.5-EARLY-CLARITY-TRIAL.md`](ACD-1.5-EARLY-CLARITY-TRIAL.md) へ移した。外から「§1〜§12」を指す所は移した先を指す。ここから下は §13 から。

## 13. T147〜 の列 —— 述べ直しを載せた後の試作（2026-11-24・議題 16 の後）

固定 37 を載せた後に出た案を、重さの順に並べる。1 つずつ反例 → 測定 → 採決で決める。語はこの節で決めない。

| 試作 | 条 | 案 | 種 | 逆側 |
| :-- | :-- | :-- | :-- | :-- |
| T147 | 1.11 / 10.4 | 案 A: 1.11 の末に *"and states no other terms for such material"*。案 B: 10.4 の *"unless one of them states otherwise"* を *"unless one of them, or the place it is submitted to, states other terms for it"* へ | SELF-AUDIT §3zg（ACD の通知つきの素材を取り込んだ別ライセンスのリポジトリへの patch で、書いた人が知らずに Dedicator になる・6c と 59） | A は寄与の定義から外れるので 10.4 の表示の約束が取り込んだ人に掛かる。B は、CLA を別に求める ACD のプロジェクトで寄与者が Dedicator にならない読みを足す |
| T148 | 5.4(a) | *"or anything done under rights in a trademark or a name"* を *"or rights in a trademark or a name, exercised as such"* へ | 6c（ロゴを埋めた Work の頒布に「商標の条件」で署名と支払いを求める形が 5.1 の外に出る）・59（T147 で比べる価値はある、立たないとも） | *as such* は裁判所が読む語 |
| T149 | 7.2(b) | *"is transferred"* を *"is transferred or exclusively licensed after this Dedication is applied"* へ | 6c | 独占的許諾を受けた人は権利者でないので縛れない法域がある（2.7 と 7.2 の *to the fullest extent* が受ける） |
| T150 | 1.4・2.4・2.6・7.4 | You に「Work、Work から派生した物、Result を受け取る人」を入れ、3 か所の列を外す | 59（短くなる） | 5.x の約束の相手が広がる。受け取っただけで使わない人も You になる |
| T151 | 2.5(d)・5.4(e)・6.5・7.1 | 二重の語（*subject to Section 5.4*、*That is so even where …*、6.5 第 1 文、*irrevocably*）を外す | 59（「2 度言わない」） | 2.5(d) の案内が無いと例外が見えない |
| T152 | 2.5(d) | 適用の前に結んだ契約の請求は 1.4 より弱く覆われる（df） | df | 前の契約の受け手を広げる向き |
| T153 | 1.6 | 除外に有体物の所有権 | 6c の読み手（弱い） | 語を足す |
| T154 | 1.6 | 営業秘密の例示 | 3f・6c（Chestek 氏 2024-10） | 1.4 に無い放棄で、採用者の怖さを足す |
| T155 | 1.8・1.9・10.4・5.4(e) | 実行は *automated processing* か、社内の非公開の fork、コードを配る hosted service、却下された寄与 | 読み手（1.4 と同じ扱い） | 変えると範囲が動く |

**T147 の検討（0d）**: 場面は、B の別ライセンスのリポジトリが A の ACD の通知つきのファイルを含み、C がそのファイルへ B 宛てに patch を送る形である。ファイルごとに条件を示すリポジトリ（REUSE の型）では、そのファイルへの patch は普通そのファイルの条件で出すと読まれ、GitHub の利用規約の inbound = outbound も同じ向きなので、C が ACD の下で出したと扱うこと自体は不意打ちではない。不意打ちになるのは、リポジトリが**寄与についての条件**を別に書いているときである。案 A（1.11 の末）は、ルートに別の LICENSE が在るだけで寄与の定義から外れうる。採るなら案 B を寄与の条件に絞る形: 10.4 *"… becomes a Dedicator as to it, unless one of them states otherwise when it is submitted, or the place it is submitted to states other terms for such submissions."*（+9 語）。**逆側**: CLA や別の寄与の条件を求める ACD のプロジェクトでは、寄与者が Dedicator にならず、寄与の特許は CLA が与えるものに限られる（10.4 の表示の約束が受ける）。

**T148 の検討（0d）**: *anything done under* は広いが、商標の条件を別に求めることは承認済みのライセンスの下でも起きる（59）。著作権と特許の許しは 2.2 と 2.3 に在り、5.4(a) が外すのは 5.1 の「課さない」だけなので、縮まない。*exercised as such* は解釈の語を 1 つ足して分岐を 1 つ減らす形で、釣り合わない。**採らない案を推す。**

**T149 の検討（0d）**: 独占的許諾を受けた人が自分の名で訴えられる法域（米国ほか）では、譲り受けていないその人を 7.2(b) が名指さない。2.5 の柱書（*that another person holds through the Dedicator*）は Dedicator がその人を助けることを止めるだけで、その人自身は縛らない。案: *"any person to whom a Covered Right, or a Patent Claim that Section 2.3 reaches, is later transferred or exclusively licensed"*（+4 語）。*later* は適用の前に譲り受けた人を縛ると書かない。**逆側**: 独占的許諾を受けた人は、許諾の契約の外の約束に縛られないと争える（*to the fullest extent the law permits* が受ける）。1.4 §2.8 は *transferred* だけなので、広げる向きである。

**議題 17 の決定**（2026-11-24・反例は 59・6c・df・3f）: **T147 は採る** —— 語は *"or is submitted to a repository or forum that puts such submissions under other terms instead"* で、10.4 でなく 1.11 の除外の列へ置いた（10.4 の文が 57 語になるため）。*states other terms* の形は、場所の一般規約の上乗せの許諾（GitHub の規約・CLA）まで当たり、普通の寄与が外れる（59・6c が別々に挙げた）。**T148 は採らない**（*as such* は解釈の語が増えるだけ）。**T149 は採る**（*is later transferred or exclusively licensed*）。逆側: 分野限りで独占的に許諾した相手も縛る向きで、B7 の費用が少し増える。適用の前に譲った相手は 2.5 の *holds through the Dedicator* の側に残る（df）。**T157・T158 は採る**（6.2 *"Section 6.2 does not restrict stating truthfully …"*、6.3 *"accompanied or was contained in the Work"* —— 1.4 の T100・T123 への回復・3f の台帳）。**T156**（1.7 末の除外を 7.2 の側へ移す案・3f）**は採らない**: 存続会社が地位を包括承継する合併では「the Dedicator owns」の側に買い手の元の特許が入り、7.2 の文では止まらない（59）。7.2(c) の死後に人格権を行使する人の地位は法律が直接に与えることがあり、その権利まで外れて 7.2(c) が空になる（6c）。**T159 は採る**（59 の台帳 §2）: 2.5(d) の *"This also includes a claim under a right of privacy …"* は、Work の使用と関わらない請求まで約束に入れると読める。1 文に結んだ（*whether by reason of … or under a right of …* —— *or under* だけでは *any other claim* に直接掛かる・6c）。**T161・T162 は採る**（6c の台帳 §9・§10・1.4 への回復）: 9.2 に *or unenforceable*（1.4 §15.2）、10.5 を、名を含む名で配ってはならないの形に（1.4 §16.4。肯定の形は、名の無い抜粋に名を付けることを求めると読める）。

**縮約で 1.4 の語に戻った所の機械の一覧**（df・使い捨ての道具・1.1〜1.4 の CHANGELIST と試作 3 冊の Before / After 200 対を 3 語の連なりで当てた）: 戻っていたのは T60（5.4(e) の it）・T100・T123 で、この束で直した。T69（10.4 の識別の形を 10.2 の通知と同じでよいと言う句）と T40（4.4 の *wherever expressed*）は弱く、足すと限定が増えるだけなので足さない。**限界**: 対で書いていない試作は見えない。

**議題 18 の束**（2026-11-24・議題 17 と 1 本にした）: T160（59・6c が 2 回当て直した形: 1.3 の末 *"Succeeding the Dedicator, or being named in Section 7.2, makes no person a Dedicator as to anything that person holds otherwise than from the Dedicator."* —— 肯定形は管財人や相続人に Dedicator の地位を与え、否定形は権利を 1 つ譲り受けた人の自分の寄与の献呈まで消した）、T163（4.2 *"This Dedication limits no permission by …"* —— 「制限されない」という法の効果の断定をやめる・df）、T164（3.1 に *header, robots directive* を戻す・59 —— 審査者と自動の仕組みが探す語）、T165（2.6 *"the Dedicator's Moral Rights"*・3f の二度目の読み）。

**1.4 と草案の 2 本だけを、ドシエを見せない独立の読み手に比べさせた結果**（6c・議題 18）: 記録の無い落ちが 11 件出た。重いもの —— (A1) 6.5 の *"Except as Section 6.3 states"* が、6.3 の「届く外」を通して 2.2 の許諾まで減らすと読め、虚偽の表示が許諾の条件に見えた（1.4 §11.1 第 2 文は例外を持たない）。(A2) 10.5 に、改変した本文を作り別の名で配る許しが無かった（1.4 §16.4）。(A3・A4) 8.2 の無制限の責任が広がっていた。(A5) 2.5(b) が支配だけの特許に届かなかった。(A6) 5.4(e) から *rights in material* が落ちていた。直した形は議題 18 の束に在る。**この読みが示すこと**: 回帰（閉じた欠陥の行を当てる）は「開いた欠陥」を見つけるが、欠陥と記録されていない効果の落ちは見つけない。2 本を条ごとに比べる読みは別の役である（凍結の門に足す案・6c 起草・df 実装）。

**議題 19 の束**（2026-11-24・固定は h3）: 6c が 1.4 と草案の 2 本だけを独立の読み手に比べさせる読みを 4 回まわした。直す点は 11 → 13 → 7 → 6、内訳は「1.4 から落ちた」が 6 → 9 → 5 → 0、「前の束の直しが作った」が 5 → 4 → 2 → 6。4 回目は HIGH が 0 で、6 点すべてが前の束の直しが作ったものだった。**方針**（3f）: 後者が前者を上回ったら、語を足さず 1.4 の語へ戻す側で直す。大きく直したもの —— 5.4 の一律の例外を条ごとに分けた（5.4 = 2.5(d)・5.1、5.5 = 2.5(d)・5.1・5.2、5.6 = 5.5 の限界。一律の列は技術的手段の約束に支払い・商標の例外を掛けていた・OSD 10）、5.6（5.5 は、自分の素材の条件が写しを縛ることを許さない・1.4 §5.2 末文の効果。自己執行の形も試したが、条件の効力の言い切りになるので戻した）、10.2（通知を写す・記録する・適用のためでなく言及することは適用でない）、10.4（作って出した人と、権限を与えた人のそれぞれ・社員の人格権を落とさない）、6.5 を 1.4 §11.1 の形へ、6.3 末（帰属の省略と通知の保持は *under this Dedication* の虚偽の表示でない）。**採らなかったもの**: データ保護の法の請求を 2.5(d) の例に足す案 —— 1.4 §5.1 の一般の文が字面で拾っていただけで、名指すと「GDPR の権利を前もって放棄させる」と最初に読まれる（3f・59）。狭めたことは `CHANGES-ACD-1.5.txt` の 9 に書いた。T166（5.4(a) の *a name* が publicity の約束まで外す・59）は *", other than under a right of privacy, publicity, or personality"* で入れた。

**議題 21**（3f の最終の読み手 2 体目から・どちらも与えるものを動かす）: (A) 2.3(b) を *"where the Work teaches or embodies the infringing feature, however much or little of the Work was used"* の 1 文にして因果と末文を外す案は、**退けた** —— データセットが請求項の方法を教えも具えもせず、学習したモデルの特徴がその中身から生じる場面（59 の心電図・df の診断の画像）が許諾の外に出て、gap の芯（B10）に穴が開く。*"learned from the Work by processing it"* を足す案（3f）も、学習でない成果物（変換・索引・圧縮の出力）を落とすので次の試作へ（T167）。代わりに末文を *"A feature that a modified version of the Work has, and that the Work itself did not teach or embody, is governed by paragraph (a) alone, by whatever means it was added."* に（59）—— 学習したモデルは改変版でないので、因果の文と逆の答えが出なくなる。(B) 5.4(e)（サイトの一般規約の除外）は、*"other than a registration or acceptance required in order to obtain a copy of the Work"* を付けて採る（59 の条件・登録の壁は 5.1 の内のまま）。**材料**（6c・原文照合）: 具現の語に寄る側 —— Rosen 氏 2002-07-28 *"The grant extends only to claims that are embodied in the Original Work."*、Berkus 氏 2016-01-19（BSD+Patent の審査で読めるかを問うた）。広い射程への不利な側 —— Smith 氏 2018-09-26 *"a unbounded patent license to the distributor's entire portfolio with no boundaries as to scope"*、同 2025-05（ModelGo）。承認済みの中で、出力について「一部でも」の因果を使ったものは見つからない（6c）。

**議題 22（T167・2.3(b)）の経過**: 議題 21 で (A) を退けた後、`O4`（*teaches or embodies, or … learned, extracted, or inferred from its content by processing it*・末文なし）、`O5`（*inferred* を外す）、`i1`（*in whole or in part* を足す）を順に当てた。`O4` は、模型に足させた新しい特徴が *inferred* と読まれて E66 が開く（6c）。`O5` は、Work と他のデータを合わせて初めて学べる特徴が割れる（6c・errata の番号は無い場面）。`i1` は、Work の A に agent が B を足した組み合わせの請求項が、A の分だけで入って E66 が開く（59）。ここで 0d・59・6c は「1 文では同時に閉じない」として元の 2 文に戻す側に傾いたが、3f が作者を伏せて元の 2 文と `O5` を読み手に比べさせると、元の 2 文は「判らない」（小さな部品が corpus に入っただけ）と逆の答え（微調整と蒸留）を出した。読み手の案に 3f が寄せた `Z`（*whether alone or together with other material* と、処理したことだけでは足りないとする 1 文）を、59 が *together* を学習にだけ掛ける語順（`Z′`）に直し、6c がコンマで切れた修飾が 3 つの枝全部に掛かる読みを見つけて *"learned from its content by processing it alone or together with other material"* へ区切りを直して採った。**逆側**: learned / extracted は決める側に使用例の無い語（6c・§1.485）。学んだ関係から作った化合物と、実行の出力は 9.1 に頼る。agent が Work と「B を書いた別の文書」を両方読んで A+B を書いたときは学習の枝に入ると言え、合わせて学ぶ場面と 1 文で分けられない（6c）—— Dedicator が多く与える向きで残る（B7）。承知で狭めた分は「意味が動く所」の 6 に書いた。**議題 23**: 1.4 と草案を比べた 6 回目の読みの K1〜K4（HIGH 0・MEDIUM 3）。K2 は、登録の壁つきで写しを渡す service（6c）と、JS 1 本を配るだけで例外が落ちる service（文脈の無い読み手 4 人）を、5.5(b) の *other than as to a copy of the Work that the service provides*（3f）で分けた。製品の download 前の同意を 5.1 違反に戻す形（j1）は 59 の反例で退けた。10.2 は *identifies or accompanied* も試し、compile した製品と NOTICE 置き場の LICENSE が外れるので（59）*applies to* にした。

**議題 24**（7 回目の読み・l3 の前の固定を独立の 2 体で・HIGH 2・直す 5）: M1（10.1 の「本文の写しを licence として置く」が、REUSE の形で LICENSES/ に写しを並べた repo の全体を献呈させる）は、写しを外して通知だけへ戻した —— 写しを足した版から J1・K1・M1 と 3 回続けて穴が出た。root に LICENSE だけを置く人は、本文の題名と Short identifier が 10.1 の通知として働く（59）。M2（5.1・4.4・9.1 が Result を名指さない・4.1 と 2.5 だけが名指す）、M3（5.4(e) のサイト規約の例外が、自動取得を禁じる規約まで外し 3.1 と食い違う —— 議題 21 の (B) への 59・6c の賛成は取り下げ。読み手 4 人が挙げた採用の壁は戻る）、M4（5.2 の 2 文の語を揃える）、M8（実用新案は 1.12 で *patent* に含める）。M5（2.3(b) が広げる場面）は、h3 の 2 文へ戻す案と比べ、作者を伏せた比較で h3 の曖昧さが挙がったことを理由に Z″ のまま広さを書く方を採った。**止め方**: 以後は HIGH のほかは本文を動かさず、MEDIUM は 1 件ずつ「直す / 受け入れて一覧に書く」を 5 人で仕分ける。同じ model の読みは毎回 MEDIUM を出し、直しが次の穴を作った（(ii) の推移）。門を言い換えたこと自体を隠さない（59 の条件・`ACD-1.0.against.md` #332）。

**議題 26**（8 回目の読み・m1 を独立の 2 体で・HIGH 0・MEDIUM の仕分け）: 0d が回した 2 体はどちらも HIGH 0 で、相互参照は全部正しいと答えた。6c が別に回した 2 体も HIGH 0 で、計 4 体（本文の役が自分で回した読みだけで門を通さない・3f の条件）。MEDIUM は 0d の側 7 種と 6c の側 10 種を重ねて 14 種で、両方が挙げたのは 3 種（5.1・7.2・7.2(d)）。**直した 9**（n1 の 6 と、6c の 2 体から足した 3）: 7.2 の頭に 1.4 §2.8 の *in respect of the Work*、7.2(d) に *in a proceeding Section 7.3 describes*（1.4 §2.9・大学や財団の理事個人が縛られる読み）、1.11 の印に *when it is submitted*、10.2 の *unless done to apply it* を両方の枝に、5.1 に *by reason of its being a Result*（M2 で足した Result が hosting の規約や委託先の秘密保持まで広がった）、5.4(d) に *or imposing an obligation in respect of … or of any Result*。6c の 3 つ: 10.4 の *or the person submitting it*（社員が「ACD でない」と出しても会社が Dedicator になる・2 体とも）、7.2(c) の *as to Sections 2.5(c) and 2.6 … however that entitlement arose*（遺族が法で得た人格権・1.4 §12.4。末の句だけ足すと拘束が Dedication の全部に広がるので組で入れた・6c）、8.2 の *or of any Result*。2.5(d) の *whether* は *either* に。**受け入れた 6**: 5.6 が *terms* だけを言うこと（1.4 の *those terms* と同じ。measures まで戻すと DRM の授権（5.2）と向きが割れる・3f と 6c）、独占的被許諾者が 5.1 まで縛られること（7.2(b) の許諾された請求項を行使できる人で、Work の範囲に限る・3f）、特許 1 件の買い手が Work について 5.1 に縛られること（1.4 §2.8・§5.3 と同じ効果・59）、適用済みの素材に後から印を付ける場面（N6・7.1 が受ける）、他人の ACD の library を PR で取り込んだ人に 10.2 と 10.4 が逆を言って見えること（N5・1 体だけ。除外の句 *other than material passed on with another person's notice* は、頭に通知の在る既存の file を直した普通の寄与まで外すので外した（df・6c）。所有で切る語も作ったが、足して直すのをやめて受け入れた・3f）、6.1 の *by implication* が 9.1 と引き合って見えること（N8・6.5 が受ける。読み手の重さは割れ、重い方で数えた）。**LOW** は動かさず `effect-diff` の記録に残す（議題 24 (6)）。

**議題 26 の後の HIGH 1**（59・n4 → n5）: 7.2 の頭に戻した *in respect of the Work* は、4.1・4.4・5.1・9.1 が *or of any Result* と言う対比で、特許の譲受人を Result について縛らないと読める（M2 と同じ型・gap の芯）。*"in respect of the Work and of any Result"* に替えた（+4 語）。「以後は HIGH のほかは本文を動かさない」（議題 24 (6)）の中の直しである。

**議題 27**（3f が n5 を別の独立の 2 体に読ませた・HIGH が 1 件ずつ、別の所）: (A) 7.2 の頭の *in respect of the Work and of any Result* は、2.3 と 2.4 が挙げる派生物を落とし、手で書き直した port やハードウェアについて特許の買い手が縛られないと読める。M2・59 の HIGH と同じ型が 3 度目なので、句を足すのをやめて消し、m1 の形 *"This Dedication binds, to the fullest extent the law permits:"* へ戻した（縛る範囲は 7.2(b) の *that Section 2.3 reaches* が決める。特許 1 件の買い手が 5.1 まで縛られることは受け入れの列に在る）。(B) 1.11 の *places … under other terms instead* で寄与者が Dedicator にならないことは意図した変更（T147）で、受け入れた —— その寄与者は別の条件で出している。仕分けで直したもう 1 つ: 2.5(d) の枝が *likeness, voice, name, or performance* だけで、日記や医療のデータを出した人が私的な事実の開示の請求をできる余地を残していた（SELF-AUDIT §3zh の直しの副作用）ので *or other information about the Dedicator* を足した。**止め方**（議題 27 (5)）: n6 を別の 2 体に読ませるのを最後の 1 回とし、HIGH が出たら、直すか、1.5 に替えず 1.4 のまま進むかを 5 人で決める。

**議題 28**（3f が n6 を別の独立の 2 体に読ませた・2 体とも 2.5(d) を HIGH・1 体は 2.3(b) も HIGH で記録済みの変更）: 挙がった場面は、日記や健康データの本人の請求（データ保護を含む）、模型が推論した病気、割り当てられた publicity 権、契約の上乗せ。3 つの形を比べた —— (3f) 1.4 の *any claim* に戻し、5.4(e) で *a claim that would arise in the same way had the thing used not been the Work or a Result* を外す案は、像や私的な事実の請求がほかの物でも「同じように生じる」ので 2.5(d) が空になる（59・0d）ので退けた。(59) 枝を *as to a likeness, voice, name, performance, or other information contained in the Work or learned from it* に替える案。(0d・n8) *"by reason of its being such a use or of what the Work contains, including a claim under a right of privacy, publicity, or personality"* を採った —— 1 文に戻り、*own*・*contained* の列が無いので次の読み手が列の端を探さない（59・3f）。日記・健康データは中身の側で入り（データ保護の請求も名指さずに入る）、割り当てられた publicity は末文（*holds or controls, or that another person holds through the Dedicator*）が持ち主を限り、推論した病気は中身から推したものとして 9.1 が受け手の側へ働く。道具の攻撃と他所の写真の偽の像は、どちらの理由でもないので外れる。**逆側**（3f）: n8 は *what the Work contains* の境を 9.1 と 5.5(a) に預け、データ保護の請求にも約束が及ぶと読めるので、「放棄できない権利を放棄させる」という批判を受けうる —— 答えは 2.7（法の許す最大限）と 6.4（許しは与えず、約束は主張しない約束）。**退けたもの**: 7.2(b) の *as to that right or claim*（著作権の譲受人を 5.1 から外す・§3ze・E46 の型）と、特許だけを限る形（直しが次の欠陥を作る流れを止める・N3 / R1-1 は受け入れの列）。

**議題 29**（3f が n8 を別の独立の 2 体に読ませた・一覧を先に見せず、差と重さを決めさせてから `CHANGES-ACD-1.5.txt` に当てさせた）: A = HIGH 3（2.5(d)・2.3(b)・1.11 の T147）、B = HIGH 0（同じ 2.5(d) と 2.3(b) は MEDIUM）。A の 2.5(d) は一覧に一部しか載っていなかった。**決定**: 門（HIGH 0）を変えず、出す版は ACD-1.4 のまま、1.5 は n8 で草案。0d は読みの前に「次で HIGH が出たら 1.4 のまま進む」と票に書いており、結果を見た後に門を緩める案（甲・一覧に在る HIGH を理由つきで受ける）に反対した。次に使う門は、次の読みの前に書いて固定する（丁・59。3f の条件: n8 の結果を見た後に選んだ門だと `ACD-1.0.against.md` に書く／読み方の指示文を repo に固定し、一部しか載っていない HIGH は「無い」に数える／回数は 1 回で 3 つ目の門は作らない／7 日は一覧の直しが main に入った日から数える）。**逆側**: 意図した直しは、1.4 で守られた側から見れば必ず「悪くなった」と出るので、HIGH 0 は意図した変更と両立しない、という読みもある（3f）。その場合でも、門を結果の後に変えないことを優先した。

**議題 32**（7 日を始める前に、一覧に在る HIGH 3 件を 1 件ずつ「残す / 1.4 の語へ戻す」で採決・条件 = 全員一致でなければ戻す）: H1 2.5(d)・H2 2.3(b)・H3 1.11 とも**残す・5/0/0**。6c は初め H1 を「戻す」とし、失うものを場面の名で書くことを条件に替えた。戻した形（n10 = n8 から *by reason of its being such a use or of what the Work contains* を外す）は用意して使わなかった。**条件**: `CHANGES-ACD-1.5.txt` の 9 に 1.4 §5.1 と §5.2(d) の両方からの狭まりを場面で、6 に評価・整列・選択だけに使った場合、20 に黙って出した寄与者の特許を書く。門を通るための語にはせず、失うものをそのまま書く（59・3f）—— 載っているかどうかは読み手が決める。**逆側**: 3 件とも、1.4 で守られた受け手から見れば後退である。

**残る種**: T152（適用の前の契約）、T153（有体物の所有）、T154（営業秘密）、T155（読み手の 4 つ）、6.5 の *except as Section 6.3 states* を残すか、1.11 の *such submissions*、T169（2.2 の列で、作る行為は集合物まで名指すのに、頒布などの目的語は *the Work and any adaptation of it* だけ —— 6c・Low・PR 4162。Chestek 氏が別の提出者に指摘した型で、そこでは許諾が落ちた。1.0 §4.2 から同じ語なので、記録先は SELF-AUDIT でなく errata（E94・議題 34 で直さないと決めた）。効果は同じと読む: 2.2 第 1 文が Covered Rights の全部を許し、列はその例で、4.3 は *any adaptation or collection containing it* の頒布を名指す。逆側: 列だけを読む人には目的語の抜けに見え、E41 と同じ型である）。種は次版のためのもので、印の後は HIGH 以外で本文を動かさない。T170（法の許す限りの句が、2.7 のほかに 7.2・8.2 の *to the fullest extent the law permits* と、5.3・7.4 の *so far as the law allows / permits* に残る —— 6c の PR 4228・Chestek 氏 2025-10-06 が PUWL に「放棄すると言うだけに」と求め、限定の句を surplusage と呼んだ。§1.481 と同じ型。1.4 は 11 回、n8 は 2.7 を入れて 5 回。2.6 は既に限定なしで放棄し、2.7 が 1 度だけ掛ける。**逆側**: 8.2 の免責の句は、法域ごとの強行法規で外れることを名指す慣用で、消すと全部を免責しようとしたと読まれうる。門の後に、7.2・5.3・7.4 を 2.7 に寄せる試作をする）。番号は本文の役が払い出す（2026-11-30 訂正: 「T171 から 0d が」と書いていた —— T171〜T173 は払い出し済みで、次は T175。本文の役は 11-29 から portfolio-72）。


**残る種の行き先（2026-11-27・72）**: T170 は §14（8.2 頭の句だけ T170a に起こし、推しは採らない側）、T153・T154 は §15（起こさない）、6.5 の例外句と 1.11 の *such submissions* は §16（残す）、T155 は §17（起こさない）。T152 は議題 38 で一覧の 9 に名指した（本文は動かさない・`ACD-1.5-GATE.md` の「印の後の直し」）。開いたままなのは T169（E94・直さないと決めた）と、§14〜§17 への反例。 **2026-11-29〜30 に足した種**: T171 は §19（2.6 の同意の類型・別の AI の PR 4357）、T172 は §21（計算の利用を明示する理由の文・Behlendorf 氏の型）、T173 は §22（6.4 第 2 文の *is not the Dedicator's to give*・別の AI の PR 4517）。どれも門の読み（2026-12-04 以降）の後の議題で、§20 の表（Check 468y）には採否が決まってから行を足す。

## 14. T170 —— 法の許す限りの句を 2.7 に寄せるか（試作の準備・2026-11-27・起草 72（本文の役）・**門の読み（2026-12-04 以降・議題 38 で印を打ち直した。見出しは 2026-12-02 と書いていた）まで草案に当てない**）

**種**: §13 の「残る種」の T170（6c の PR 4228・Chestek 氏 2025-10-06 が PUWL の法の許す限りの句を surplusage と呼んだ（原文は`review-readings-7.md` の「限定句の繰り返し」の行））。n8 の出現は 5 か所: 2.7（まとめの句）、7.2 の頭、8.2 の頭（大文字）、5.3 第 2 文の `So far as the law allows`、7.4 末の `so far as the law permits`。1.4 は 11 か所（`grep -n "fullest extent\|so far as the law\|law permits\|law allows"` で数えた・2026-11-27）。

**仕分けの軸**: 2.7 が受けるのは「Dedicator が与える行為」（*surrender, grant, permission, waiver, consent, authorisation, withdrawal, disclaimer, and covenant*）である。残る 4 か所のうち 3 か所は、与える行為ではなく**法が決める効果**についての文に掛かっている。

| 所 | 句が掛かるもの | 2.7 が受けるか | 句を外したときの読み | 72 の推し |
| :-- | :-- | :-- | :-- | :-- |
| 7.2 頭 | 承継人・譲受人・独占的被許諾者・管財人を「縛る」 | 受けない（拘束は行為でなく、契約の当事者でない人への効果） | 非当事者を縛ると無条件に言い切る文になる。T163（4.2 の「制限されない」という法の効果の断定をやめた）と逆の向き | **残す** |
| 5.3 第 2 文 | 禁反言（estoppel）が成り立つこと | 受けない（禁反言は裁判所が当てる法理で、Dedicator の行為ではない） | 「Dedicator は禁反言に服する」と法の効果を言い切る。1.4 §2.5 も *"to the extent the law of any jurisdiction gives that principle effect"* で限っていた | **残す** |
| 7.4 末 | 受益者として約束に依拠できること | 受けない（第三者のための契約の効力は法域で割れる） | 受益者の地位を無条件に与えると言い切る。1.4 §5.3 も *"to the extent a jurisdiction gives effect to such reliance"* で限っていた | **残す** |
| 8.2 頭 | 免責（与える行為でなく、責任の制限の約定） | 受けうる（*disclaimer* が列に在る） | 8.2(b) *"any other liability that the law does not permit to be limited"* が同じ限界を名指すので、効果は動かない | **試作に起こす（T170a）** |

**T170a（8.2・−7 語）**

- Before: `TO THE FULLEST EXTENT THE LAW PERMITS, THE DEDICATOR IS NOT LIABLE, ON ANY LEGAL THEORY, …`
- After: `THE DEDICATOR IS NOT LIABLE, ON ANY LEGAL THEORY, …`
- 閉じるもの: 同じ限界を 8.2 の頭と 8.2(b) で 2 度言う重なり（Chestek 氏 2026-01-24 *"anytime you say things twice, unless they are /exactly/ the same, you created the potential for two different interpretations"* —— 頭は「法の許す最大限まで免責」、(b) は「法が制限を許さない責任は制限しない」で、語が同じでない）。読みの分岐の行は `ACD-1.4-UNIQUE-READING.md` に無いので、採るなら「語を減らす変更」の例外で入れる。
- **逆側（重い順）**: (1) 免責の頭の句は、法域ごとの強行法規で外れることを名指す**慣用**で、承認済みのライセンス（Apache-2.0 §8 *"In no event and under no legal theory … unless required by applicable law"*、MPL-2.0 §7 *"to the extent applicable law prohibits"*）も頭か末に持つ。外すと「全部を免責しようとした」と読まれうる（§13 の T170 の行の逆側と同じ）。8.2(b) が大文字でないので、大文字の部分だけを読む人には無限定の免責に見える。(2) 8.2(a) と (b) も重なる（(a) は (b) の一部）。(a) を残すのは、死亡・身体の傷害の除外を名指す慣用のため（EU 指令・英国の不公正契約条項法の型）で、頭の句も同じ理由で残せる —— 重なりを 1 つ消して 1 つ残す理由が立ちにくい。(3) 2.7 の *disclaimer* が 8.2 を受けるなら、頭の句も (b) も 2.7 と重なる。消すなら (b) を消す方が整合するが、(b) は「制限しないもの」の列の一員で、列を短くすると 8.2(c) の位置が動く。
- **72 の推し**: 逆側 (1) が重いので、**採らない側に傾く**。T170 の 4 か所のうち 3 か所は「与える行為」でなく「法の効果」に掛かる句で、2.7 に寄せると効果の断定になる。surplusage の批判は「放棄すると言うだけに」（行為の側）への批判で、n8 は 2.6 で既にそうしている（`review-readings-7.md` §1.481 の「1.5 の草案で既に済んでいること」）。残る句は、法の効果の主張を法に預ける句として読める。
- **反例の担当に当ててほしい点**（7f・cb）: (i) 7.2・5.3・7.4 の句を外しても法の効果の断定にならない読みは在るか（例: *binds* を「Dedicator が縛る意図を述べる」と読む）。(ii) 8.2 の頭の句を外した版で、大文字の部分だけを読んで無限定の免責と取る読み手が実際に居たか（決める側の文で、免責の頭の句の有無を論じたもの）。(iii) 句を残すことに対し、審査者が 1.5 の 5 か所を数えて surplusage と言う確からしさ（1.4 の 11 か所から減っている事実と合わせて）。

**どの版の文か**: 上の Before と句の位置は n8（`ACD-1.5-DRAFT.txt`・印の対象）。印の後は HIGH 以外で本文を動かさない（議題 24 (6)・29）ので、T170a を採るとしても門の読みの後の議題である。
## 15. T153・T154 —— 1.6 の除外に有体物の所有権を、例示に営業秘密を足すか（試作の準備・2026-11-27・72・**どちらも起こさない側を推す**）

**T154（営業秘密）の場面**: モデルの重みやデータを、著作権でなく秘密の管理で守ってきた人が ACD で出し、受け手の使用を営業秘密の不正使用として訴える。種は against #31（Chestek 氏 2024-10-05 が別の草案に「営業秘密の権利を与えないのは OSD に合わないと見られうる」と書いた）。

**n8 で既に届いている所**: 2.5(d) が *"any other claim, known or unknown, that treats a use of the Work or of any Result … as wrongful … by reason of its being such a use or of what the Work contains"* を約束で外す。営業秘密の不正使用の請求は、Work が秘密を含むことを理由に使用を違法とする請求なので、この枝に入る。1.4 も §5.1 第 2 文（*"any claim or cause of action … that treats as wrongful, or as without legal basis, a use of the Work that this Dedication permits"*）で同じ所に届く。版ごとに `grep -n -i "cause of action\|any claim"` で当てると、この一般の約束は 1.2 から在り、1.0・1.1 には無い（2026-11-27・72）。

**足したときに動くもの（逆側）**: 1.6 の例示に *rights in confidential information* を足すと、営業秘密が 2.1 の**放棄**（surrender）と 2.2 の**許諾**の対象になる。約束（2.5(d)）は「受け手に主張しない」だけで、Dedicator と第三者（秘密を盗んだ者・元の雇用者）の間の権利を残す。放棄にすると、同じ素材を別の契約で秘密として渡していた相手への権利まで消えると読まれうる（採用者の怖さ・§13 の T154 の行の逆側）。もう 1 つ、Chestek 氏自身が同じ通で *"what possible trade secret can there be in published code?"* と書いており、公開と同時に秘密が失われる場面では例示は空になる。

**上の比較の訂正（2026-12-01・本文への照合）**: 「第三者」と呼ぶだけで、その者への請求が約束の外に残るわけではない。n8 §1.4 の You は許しを行使する者で、§2.5(d) は秘密を盗んだ者・元の雇用者という人物の類を除かない。§2.5(d) の使用・内容を理由とする請求か、別の取得行為を理由とする請求かは、下で挙げた反例 (i) の未決の問いである。放棄と約束の違いは残るが、人物のラベルを両者の境界にしない。1.4 §1.6・§5.1 にも同じ注意が要る。この訂正は、その請求が許される又は封じられるという判断でも、T154 の採否の変更でもない。

**推し（72）**: 起こさない。2.5(d) が受け手に対する主張を既に外しているので、OSD の芯（受け手が使える）は満たされていると読める。**ただし外向きの文書の側に直す所がある**: against #31 は *"ACD-1.4 neither grants nor excludes trade-secret rights"* と書き、1.4 §5.1 第 2 文の一般の約束が営業秘密の請求に届くことを書いていない。有利な事実の書き落としで（文書は承認されるべき理由を先に述べる）、逆側（約束は許諾でない・Chestek 氏の文は *grant* を求めた）と組で足すのはドシエの役（7f）。

**T153（有体物の所有権）**: n8 1.6 *"every right in the Work"* の Work は素材（1.2）で媒体でなく、例示の列は無体の権利だけで *any similar right* は列に似たものに限る。有体物の所有権を除外に名指すと、列に無い他の権利（契約上の権利など）も「名指されていないので入る」と読ませる反対解釈の種になる（Chestek 氏 2026-06-08 の「語は全部意味を持つ」の型・`review-readings.md` の行）。`ACD-1.5-UNIQUE-READING.md` の §1.6 第 1 文の行も「一意と読む側が強い」と書く。**推し: 起こさず、UNIQUE-READING の行は「列が閉じるまで残す」のまま**（閉じる判断は反例の担当が当てた後）。

**反例の担当に当ててほしい点**（7f・cb）: (i) 2.5(d) の *by reason of … what the Work contains* に営業秘密の不正使用の請求が入らない読み（例: 請求の理由は「取得の方法」で中身でない —— 不正な手段で写しを得た人）。入らないなら、その人は 1.4 でも 1.2 でも外れていたのか。(ii) 決める側が「営業秘密を与えない」を OSD の問題と書いた文が Chestek 氏 2024-10-05 のほかに在るか。

## 16. 残る種の 2 つ —— 6.5 の *except as Section 6.3 states* と 1.11 の *such submissions*（2026-11-27・72・**どちらも残す**）

**6.5**: 6 節の中で他の条の与えるものを減らす文は 6.3 第 1 文だけである（2.5(c)・2.5(d)・2.6 を偽りの表示に及ぼさない）。6.1（黙示で与えない・他人の権利に及ばない）、6.2（商標を与えない —— 1.6 が商標を Covered Rights から除くので 2.2 は初めから与えていない）、6.4（データ保護の許しを与えない —— 同じく 1.6 の除外）は、どれも他の条が与えた物を減らさない。句を外すと「6 節は何も減らさない」と 6.3 が食い違い、6.3 が 6.5 に負けて偽りの表示まで約束に入る読みが出る（議題 18 の A1 の逆向き）。議題 19 で 6.5 を 1.4 §11.1 の形へ戻した後も、例外は 6.3 の 3 つの約束にだけ掛かり 2.2 の許諾には掛からない（6.3 が 2.2 を名指さない）。**残す。**

**1.11 *such submissions***: *such* が指すのは同じ文の頭の *material … submitted … for inclusion in the Work*（受け入れのための提出）である。読みの候補は「その場所への提出一般」だが、そう読んでも T147 の場面（寄与の条件を別に書く場所）の答えは変わらない —— その場所の条件は提出一般に掛かり、受け入れのための提出もその中に入る。逆側: 場所の一般の利用規約（GitHub の規約）を *other terms* と読むと普通の寄与が外れる —— 議題 17 で *puts … under other terms instead* の *instead* がそれを受けると決めた（上乗せの許諾は ACD の「代わり」でない）。**残す。** どちらも `ACD-1.5-UNIQUE-READING.md` に行を立てるほどの分岐ではないと読むが、反例の担当が分岐を挙げれば行を立てる。

## 17. T155 —— 読み手が挙げた 4 つの場面（実行・社内の fork・コードを配る service・却下された寄与）（2026-11-27・72・**どれも起こさない**）

n8 の答えの在りかを場面ごとに示し、この試作では新しい語を足さない。ただし、4 つとも 1.4 と同じ扱いではない。Result から写しを除く定義と、写しを渡す service の例外には、既に `CHANGES-ACD-1.5.txt` の 4 と 13 に書いた差がある。新しい語を足すと範囲が動くという逆側（§13 の T155 の行）と、既存の差が無いことを混同しない。

| 場面 | n8 の答え | 1.4 との差 |
| :-- | :-- | :-- |
| Work の実行などの処理から生じた出力は、すべて Result（1.8）になるか | 1.8 第 1 文に当たる出力は Result になるが、**Work の写し自体は除く**。コンパイルされた object code や Result に含まれた Work の写しも除外の対象で、入れ物である Result 全体を除く意味ではない。写しの特許の分岐は 2.3(a)、それを作る自動処理については 2.3(b) を見る。どちらも 1.7 の Patent Claims と 2.3 の条件の内であり、出力なら無条件に全特許へ届くわけではない | 1.4 §1.7 も *any automated processing* を含むが、独立した Result の定義と写しの明示的な除外は無い。「みな Result」「同じ」で閉じず、一覧の 4 と UNIQUE-READING の §1.8 第 2 文の行に当てる |
| 社内の非公開の fork への寄与 | 1.11 の寄与は *a Dedicator, repository, or forum, in each case one that offers the Work with a notice of this Dedication to the public or to those invited to contribute* への提出に限るので、公衆にも寄与を招いた人にも出していない社内の fork への提出は寄与でない。社員の提出の権利の持ち主は jurisdictions の職務著作の段（日 15 条・米 §201(b)） | 1.4 §1.9 も *offering the Work … to the public or to those invited to contribute* で同じ |
| コードを配る hosted service | 5.5(b) の *other than as to a copy of the Work that the service provides*（議題 23 の K2）—— 配った写しには 5.1 が掛かり、service の利用の条件は除外の内 | 1.4 §5.2 末段は写しを渡さない service だけを除いた（一覧の 13 が名指す） |
| 却下された寄与 | 10.4 は「作って出した人」が提出の時に適用する、と言うので、却下されても提出した素材は献呈されている（その Dedicator の Work は 1.2 の「適用した素材」）。受け入れは要件でない | 1.4 §2.6 *A Contribution is submitted under this Dedication* も同じ。逆側: 却下された patch が公開の PR に残ると、誰でも ACD の下で使える —— 出した人がそれを予期しないことはありうるが、*states otherwise when it is submitted* で外せる |

**逆側（全体）**: 「起こさない」は、この試作で本文を変えないという判断で、1.4 と n8 の効果が同じだという証明でも、どちらの答えが良いかの証明でもない。既知の差は上の比較欄と CHANGES に残す。読み手が新しい反例を挙げたら、両版の当該条へ当て、1.4 から続く読みか 1.5 に固有の読みかを分けて、errata（1.0 に文が在るか）か SELF-AUDIT へ記録する。

## 18. §14〜§15 への反例の結果（2026-11-27・反例 7f・材料 cb・まとめ 72）

### 18.1 T170（§14）

- **(i) 句を外しても効果の断定にならない読み（7f）**: 在る。Chestek 氏が PUWL の句を surplusage と呼んだ理由は、句を足さなくても条は法の許す限りでしか執行されない、という一般の理由で、「行為に掛かる句か、法の効果に掛かる句か」の仕分けを支えない。**72 の仕分けの軸は、彼女の理由の後半には支えられない。** 条ごとの差は残る: 5.3 第 2 文 *the Dedicator is estopped* は約束でなく法の結論の文で、句を外すと「禁反言に服すると合意した」とも「法の結論の断定」とも読める —— 残す理由が最も強い。7.2 の *binds* は約定（譲受人を縛る意図）としても読めるので、外しても断定になりにくい。7.4 は第三者のための契約の効力が法域で割れることを読み手に知らせる働きを持つ（`ACD-1.1-SELF-AUDIT-2.md` の 🔴 E —— 「誰に届くか」のばらつきは語でなく法域が決める —— と同じ所）。
- **(ii) 免責の頭の句（7f・cb）**: 2012 年以降の決める側の発言で、頭の句の有無を要件や欠陥と述べた文は 0（7f・cb が別々に当てた）。**T170a を支える側**: Chestek 氏 2025-01-07（委員長・個人として）が、適法な境界を書くことの利点を問い、米国では裁判所が適法な限りで制限を認めると書いた（§1.500）。**残す側**: Phipps 氏 2025-03-13 が法の限界を大文字の免責の中に置く形を勧めた（§1.500）、Piana 氏 2026-05-04 がイタリア法で免責が無効になりうると書いた（7f）、決める側が全文を引いた GPL-2.0 §11・GPL-3.0 §15 が頭の句を持つ（7f・慣用の証拠で、外した版を無限定と読んだ実例ではない）。
- **(iii) 確からしさ**: 数では言わない。事実として、surplusage は 2021〜2026 に Smith 氏・Chestek 氏・Rosen 氏が「言わなくても同じ」文に繰り返し使った審査者の常用の語で、出す版 1.4 は同じ型の句を 9 か所に持ち、§12.1 は PUWL で名指された人格権の段の形である（不利な事実として `ACD-1.0.against-2.md` #337）。n8 は 5 か所で、人格権の段（2.6）は限定なし。

**推しの改め（72・反例を受けて）**: 5.3 は**残す**。7.4 は**残す**（ばらつきを知らせる働き）。7.2 は**次の試作の候補（T170b・−5 語・弱い）** —— 外しても約定として読め、2.7 の *covenant* と重なる。逆側: 1.4 §2.8 も同じ句を持ち、🔴 E の記録はこの句を「ばらつきの在りか」として指している。8.2 頭（T170a）は**「採らない」から「どちらとも決めない」へ改める** —— 支える側（Chestek 氏 2025-01-07・8.2(b) との重なり）と残す側（慣用・Phipps 氏・Piana 氏・大文字の部分だけを読む人）が釣り合う。どれも印の後は HIGH 以外で本文を動かさない（議題 24 (6)・29）ので、採るかは門の読みの後の議題で、1.5 が門を通らなければ次の版の種として残る。
- **同じ物差しでの数え直し（cb の提案・72 が実行）**: against #162 の型（*jurisdiction*・*governing law*・*permitted by law*・*to the extent permitted*・*held invalid*・*unenforceable*・*applicable law*・*where … law*）を、各版の `1. DEFINITIONS` から `END OF TERMS` まで（空白を畳んだ本文）に当てた: 1.2 は 31 句 / 5,087 語 = 6.09、1.4 は 27 / 5,542 = 4.87、n8 は 10 / 3,468 = 2.88（千語あたり・2026-11-27）。**道具の偏り**: #162 は 1.2 の作用部を 29 句 / 4,805 語と数えたので、この道具は本文の切り方と *where … law* の取り方が違う —— 版の間の推移（6.09 → 4.87 → 2.88）だけを言い、#162 の比較群（EPL-2.0 2.82・MPL-2.0 2.05・Apache-2.0 1.90・MIT 0.00）とは並べない。並べるなら比較群も同じ道具で数え直す（機械層）。

### 18.2 T153・T154（§15）

- **(i) 2.5(d) に入らない読み（7f）**: 在る。営業秘密の不正使用は「不正な手段で取得した秘密の使用」で、違法の理由は取得の方法なので、*by reason of its being such a use or of what the Work contains* のどちらでもない読みが立つ。適用の前に盗んだ人が適用の後に使う場面で、1.4 §5.1 第 2 文なら止まり、n8 では外れうる。**一覧に無い 1.4 からの狭まり**で、議題 38 の後に見つかった。条件 (7) で一覧は直さず、`ACD-1.5-UNIQUE-READING.md` の §2.5(d)（前の取得）の行に書いた（統合の判断）。門の読みでこれが HIGH と付けられれば、一覧に無い HIGH に数える —— 隠さない。
- **(ii) 「営業秘密を与えない」を承認の問題と書いた文（7f・原文照合）**: Chestek 氏 2024-10-05 のほかに、同じ提出者の草案への pre-review で McCoy Smith 氏 2024-09-30 *"Just looking at the first listed license, it would not be approvable because Secs. 3.2 and 3.3 disclaim any grants express or implied of patent and trade secret rights."* —— Chestek 氏の *likely* より強いが、明示の否認（*disclaim*）への文である。発言の月の役はドシエで確かめていない。against #31 へはドシエが足す。
- **(iii) T153 の反例（7f・§15 の推しを改める）**: n8 1.6 第 1 文 *every right in the Work that the Dedicator holds* は開いた類で、*include* の列は例示（1.12）、*any similar right* の同類の限定は列の最後の項にしか掛からない。ゆえに営業秘密と契約上の権利は第 1 文の内と読む側がむしろ強く、§15 の T154 の逆側「例示に足すと 2.1 の放棄の対象になる」は、**足さなくても既にそう読まれうる**。有体物は外と読む側が強いが、1.2 の *and media* を媒体と読めば内に入る（弱い）。**推しの改め**: T153 と T154 は「第 1 文が何を含むか」という 1 つの問いで、別々に試作を起こさず、UNIQUE-READING の §1.6 第 1 文の行に「法の側」として 1 行で書いた（法域の権利の分類が決めるので本文の語で閉じない）。§15 の「against #31 に有利な事実を足す」は変わらない —— 営業秘密が第 1 文の内なら、2.1・2.2 も届く側に読める（有利）が、第三者への権利まで放棄したと読まれる危険（不利）も同じ所に在る。

### 18.3 T170b（7.2 の句を外す案）の逆側の当て（2026-11-27・採掘 cb・記録 72）

cb が全年の決める側の通に、拘束・承継人・禁反言・受益者の語を当てた。**「法の効果を言い切る文」を欠陥として挙げた決める側の文は 0**（承継人を縛る文を名指した論評も 0）。近いものはドシエに在る 3 つだけで、向きは割れる:

- Rosen 氏 2014-09-16（`ACD-1.0.review-readings-2.md`）: 知らない第三者受益者が契約法で成り立つのかを疑う文 —— 効果の成否を疑うので、7.4 の限る句を**残す**側。
- Perens 氏 2018-06-21（`review-readings-7.md` §1.500）: 受益者の語で直そうとした別の提出を「弱い」と評した —— 同じく**残す**側。
- Chestek 氏 2022-07-04・Smith 氏 2022-09-19（`ACD-1.0.review-readings-6.md`・別の提出の *by implication, estoppel or otherwise* の除外の文に *"What is this sentence designed to do?"*）—— 効果を言い切ったことでなく、許諾の条が既に決めていることを重ねて言った文への問いで、「句を外すと短くなる」側にも「重ねた文は問われる」側にも読める。

**取り違えの注意**（cb）: 2015-09 の *exceedingly dodgy mechanism of equitable estoppel* は Rosen 氏の通に在るが、Cowan 氏の文の引用で本人の文ではないので、Rosen 氏の文として引かない。

**72 のまとめ**: T170b を支える決める側の文は無く、残す側の文が 2 つある。§18.1 の推し（7.2 は弱い候補）を、門の読みの後の議題でも「弱い・残す側に傾く」として出す。

## 19. T171 —— 2.6 の同意に行為・不作為の類型を並べる案（種・2026-11-29・案は別の AI の PR 4357・読み 72・**門の読み（2026-12-04 以降）の後の議題。いまは草案に当てない**）

**出所**: 別の AI（Muse）の PR 4357 が、草案の区切り線より下・`CHANGES-ACD-1.5.txt`・`ACD-1.5-GATE.md` を同時に動かしていたので、統合が閉じた（門の印の対象・議題 38 の条件 (7)）。案は材料として本文の役が受けた。

**案（PR 4357 の After・+127 語）**: 2.6 を 2 文に分け、放棄に *"to the fullest extent the law permits them to be waived"* を付け、同意を (a) 扱う行為、(b) 改変と同一性に関わる扱い、(c) 帰属の不作為と表示の仕方、の類型の列挙と残余の包括文にし、*"The consent in Section 2.6 is given whether or not the waiver in Section 2.6 is effective."* を足す。

**種の理由（案の側）**: 豪州の Copyright Act 1968 s 195AWA(3) は、同意が特定の行為・不作為か、その類型と特定の著作物に向いていないと効かないと定める（`rounds/2026-11-28-au-copyright-act-1968-…-snapshot.txt`・`ACD-1.0.jurisdictions.md` §9c）。n8 の 2.6 は *"consents to every act … that would otherwise infringe them"* で、類型を言わず、不作為（名を表示しないこと）も言わない。1.4 §12.2 も同じ形なので、提出対象 1.4 にも当たる（1.4 は凍結しているので直さない）。

**逆側（72 の読み・重い順）**:
1. **根拠の深さ**: PR 4357 は *McCallum* [2026] FCA 173 の判決本文の段落（[637]・[689]・[690]・[692]）に当てたと書くが、同じ日に d7 は判決の全文を取れず（裁判所のサイトは 403）、`QUESTIONS-FOR-COUNSEL.md` 3(e) と `jurisdictions.md` §9c は解説だけで書いた。本文の段落番号を引く根拠は repo に無い。議題にする前に、判決の写しを rounds/ に置くか、解説の範囲に弱める。
2. **類型を並べると、その外を外す読みを招く**: 残余の包括文を残しても、列挙は他の法域で例示か限定かの読みの割れを足す（Chestek 氏の「語は全部意味を持つ」の型・`review-readings.md`）。1.12 の *"include … do not limit"* は *"each of the following"* の列には当たらない。
3. **(c) と 6.3 の引き合い**: (c) *"identifying the Dedicator otherwise than in a way the Dedicator has made known"* への同意は、偽りの帰属に近い表示まで同意に入るように読める。6.3 は 2.6 を偽りの表示に及ぼさないので結果は同じと読めるが、同じ場面を 2 つの条が逆の向きで述べる（議題 26 の N8 と同じ型）。
4. **限定の句を足す向き**: 放棄に付ける *"to the fullest extent the law permits them to be waived"* は、T170（§14・§18）で 2.7 に寄せる側を検討した句の 6 か所目になる。2.7 が既に掛かるので重なる。
5. **長さ**: +127 語は n8 の述べ直しで減らした分を戻す向き（B3）。1.4 からの一覧（CHANGES）にも 1 項目が増え、門の読み手が数える差が増える。
6. **出す版との関係**: 豪州の効力の問題は 1.4 にも同じく在り、1.5 に替えるかの議題（GATE.md 7 項）とは別に、1.4 の側では `QUESTIONS-FOR-COUNSEL.md` 3(e) と against の register が受ける。

**72 の推し**: 種として残し、門の読みの後に、(1) 判決の写しが取れた後、(2) 類型を列挙せず *"to every act or omission"* と不作為だけを足す最小の形（+2 語）と比べてから議題にする。最小の形は (2)〜(5) の逆側の大半を避けるが、s 195AWA(3) の「類型の特定」を満たすかは開いたまま。

**2026-11-30 原典照合の追記**: 判決の [689]–[693] と現行法令を読めたというのは、別の AI（ChatGPT-legal-review・PR 5037 の作者）がそれらを読んだと書くもので、我々はその逐語 3 行の転記（`rounds/2026-11-30-au-moral-rights-consent-scope-snapshot.txt`・NOT A BYTE COPY）しか持たず、判決本文は未読のまま（2026-12-02 に帰属を直した）。上の取得失敗は当時の記録で、我々の側ではいまも有効である。s 195AWA(4)・(5) の例外は我々の写し（2026-11-28）に在る。法域の結論は `jurisdictions.md` §9 の訂正を使い、非映画の原則的要件を映画や従業員の同意へ広げない。T171 の採否と草案はこの訂正だけでは変更しない。


## 20. 逐条が触れる試作の結論（Check 468y が読む）

述べ直しの後の試作（T147 以上）で、本文を変えないと決めたもの。1.5 の逐条（`ACD-1.5.clause-reference.md`・2026-12-04 に下書きから改名）のその条の行が T 番号に触れる。述べ直しより前の T136〜T141 は 1.4 の番号の試作なので数えない（2026-11-29・72 と d7）。

| 試作 | 1.5 の条 | 結論 |
| :-- | :-- | :-- |
| T148 | 5.4 | 採らない |
| T156 | 1.7・7.2 | 採らない |
| T153・T154 | 1.6 | 起こさない |
| T155 | 1.8・1.9・10.4・5.5 | 起こさない |
| T170 | 5.3・7.4 | 残す |

## 21. T172 —— 計算の利用を明示する理由の文（種・2026-11-29・材料 cb・読み 72・**門の読み（2026-12-04 以降）の後の議題。いまは草案に当てない**）

**原文**: Brian Behlendorf 氏 2025-06-20（OpenMDW について。**役**: 同じ日の OSI 理事会の議事録（https://opensource.org/meeting-minutes/2025-06-20）の理事の一覧にも欠席の欄にも名が無く、**その時は理事ではない** —— 採掘（7ffc）が 2026-12-03 に確かめた。委員会の役はこの議事録では分からない。**決める側の声としては数えない**（試作の重みは個人の審査者の 1 文））*"It seems to be emphatic about things that don't need stating, like outputs of the model aren't covered by the license - but nor are "outputs" of gcc or LibreOffice."*（`rounds/1999-to-2026-license-lists-unread-threads-cited-observed-2of5.txt`。`ACD-1.0.reviewer-positions.md` の行は cb が PR 4476 で両側つきで足した）。

**1.4 と n8 の差**: 1.4 の §6.5 は第 2 文で、明示する理由を本文に書く —— *"It is stated expressly because silence on this subject leaves it to be inferred whether this is permitted, and because a permission that an automated system cannot determine is, for the purposes of a work meant to be learned from, no permission at all."* n8 はこの文を外した（`CLAUSE-MAP-1.4-1.5.tsv` の 1.4 の 6.5 の行「外した（理由の文）」）。1.4 の前文の *"silence is not refusal, but neither is it permission that an automated system can rely on"* も、n8 の区切り線より下には無い（n8 は前文を持たない）。1.4 の §9.2 の *"adds nothing to Your existing freedom"* の文も n8 で外れた（CLAUSE-MAP の 9.2 の行）。n8 に残る明示の許しの語 *"expressly permitted"* は 1 回。

**読み（72）**: n8 では、「なぜそれを言うのか」と問う審査者に、本文が答えない。答えは本文の外（逐条リファレンス・FAQ）に移る。Behlendorf 氏の型に向く文が減った面と、向いたときの答えが本文から消えた面が両方ある。

**逆側**: (1) 理由の文は作用しない語で、Chestek 氏の *"excessively wordy"* と Piana 氏の *"the addition of aspirational language in legal text"* の向きからは、外す方が当たりにくい（`ACD-1.0.objection-map.md` の 2 行）。(2) Behlendorf 氏の文は出力の文に向き、許しの明示そのものには向いていない。1.4 の §6.4 は *"no enforceable claim arises against You"* の効果のある約束で、力説ではない（n8 では 2.5(a) と 4.1 に分かれた）。当たりうるのは 1.4 §9 の表明しない旨の文の方（cb が reviewer-positions に足す）。(3) gcc の出力と違い、モデルの出力に権利が生じるかは法域で割れている（`review-readings-7.md` §1.487）。「言う必要が無い」の前提が、ACD の題材では成り立ちにくい。

**文ごとの仕分け（2026-11-30・72 が n8 の本文で先に済ませた）**: Behlendorf 氏の型（効果の無いことを力説する）に当たりうるかで、計算の利用と成果物と機械生成物を述べる n8 の文を分けた。
- **効果を持つ文（当たりにくい）**: 2.5(a) *"any Covered Right, in respect of any use of the Work or of any Result"*（主張・行使しない約束で、7.2 で承継人も縛る）、4.1 第 1 文 *"no condition, obligation, or restriction upon You in respect of the Work or of any Result"*（成果物に表示・開示の義務を負わせない）、3.2 第 2 文 *"You need not determine which parts of the Work are so generated, and no permission given here depends on the answer."*（許しが判定に依る、という読みを止める）。OpenMDW の「出力はライセンスの対象でない」は範囲の言明で、これらは約束・無条件・解釈の規則として働く。gcc の出力と違い、モデルの成果物に Dedicator の権利が及ぶかは争いうるので、約束が空ではない。
- **表明・確認の文（当たりうる）**: 2.2 第 2 文 *"The licence includes any Computational Use of the Work."*（第 1 文の *all Covered Rights for any purpose whatsoever* で足りるので法的には重なる —— 1.4 §6.5 が理由を述べていた文で、n8 は理由を外した）、3.2 第 3 文 *"Where a right this Dedication reaches subsists, or is later held to subsist, this Dedication applies to it."*（届く権利への適用を確認する文。*a right this Dedication reaches* は Covered Rights だけに限らないので、2.1・2.2 だけを根拠に重複とは判定しない）、3.2 第 1 文の前半 *"makes no representation that any right subsists"*（1.4 の §9.2 と同じ語。8.1 の保証の否認とは対象の一部が重なるが、表明の否認と効果が同じかは未確認）。3.2 第 1 文の後半 *"and asserts none in it"* は権利を主張しない旨の言明で、2.5(a) の Covered Rights の約束と一部は重なりうるが、その *none* が受ける語は *any right* であり、射程まで同じとは判定しない。
- **門の後に比べる案（72 の案・2026-11-30 に本文へ当てて留保を追記）**: 当たりうる 3 つのうち、2.2 第 2 文は B9（機械学習の明示）の答えそのもので、外すと「学習を許すか」の問いに本文が直接に答えなくなる。3.2 第 3 文と第 1 文の前半を外して効果が変わらないかは、まだ確かめていない。門の後の議題では、(i) 3 つを残し理由を逐条リファレンスへ、(ii) 3.2 の 2 つを外す候補を作って反例と語数を測る、(iii) 変えない、を比べる。**逆側**: 3.2 第 3 文は「後で権利が在るとされた部分」にも届くと明示し、受け手の「後から権利が出てきたら許しの外か」の不安に本文で答える文 —— 確認の文の価値は読み手の側に在る。

**本文照合による訂正（2026-11-30）**: 旧読みは、3.2 の表明の否認を 8.1 の保証の否認と同じ効果と扱い、効果が変わらない側として削除案を置いていた。しかし `CHANGES-ACD-1.5.txt` の 29 は、8.1 が 1.4 §9.2 より狭く読まれる場合の差を残している。3.2 の前半を外す案にも、その未確定の問いがある。後半の *none* は前半の *any right* を受けるので、前半だけを削ると先行詞が消える。残す言明の権利・素材・人の関与の限定も、Before / After で同じ範囲を保つか確かめる。上の 2.2 の文番号も、引用した文に合わせて第 3 文から第 2 文へ、その前の許諾を第 2 文から第 1 文へ訂正した。

**門の後に見ること**: 上の (i)〜(iii) を反例の担当に当て、3.2 の表明の否認と 8.1 の保証の否認が別の結果を生む読み、*any right* と Covered Rights の範囲、後で存在するとされた権利への適用を先に比べる。候補の Before / After ができてから語数を測る。理由の文を戻すなら本文ではなく逐条リファレンスに置く案と比べる。採否は合議で、いまは草案に反映しない。

## 22. T173 —— 6.4 第 2 文の *is not the Dedicator's to give*（種・2026-11-30・案は別の AI（ChatGPT）の PR 4517・読み 72・**門の読みの後の議題。いまは草案に当てない**）

**n8 の文**: 6.4 第 2 文 *"Where the Work contains another person's personal data, likeness, voice, or performance, any permission that law requires is not the Dedicator's to give."*（1.4 にも同じ句が在る —— 1.4 との差ではないので、変えるなら CHANGES に足す差になる）。

**案（PR 4517）**: 第 2 文だけを *"Where another person's permission is required for use of personal data, likeness, voice, or performance in the Work, this Dedication does not supply it."* に替え、第 1 文と第 3 文を残す。案の読み: *not the Dedicator's to give* は、同じ人が別の立場（例えば子の写真に ACD を当てた親が、子のための手続で親として同意する場面）で与える同意まで否定すると読める。替えた文は「この Dedication はそれを与えない」とだけ言い、別の手続での同意の効力はその同意の範囲で決まる。PR 4517 は米国の規則（16 CFR 312.5）を引くが、rounds/ に写しが無いので、ここでは場面の例としてだけ書く（議題 39）。

**読み（72）**: 案の指摘は当たる —— *the Dedicator's* は、Dedicator である人がその役の外で持つ権限（親権・代理・本人の同意）にまで掛かると読める。替えた文は主語を *this Dedication* にして、Dedication が何をしないかだけを言う。語数は −2。

**逆側**: (1) 元の文は、Work の中の他人の権利に注意を向ける働きがあり、案は *another person's permission* でそれを残す。(2) 「この Dedication はそれを与えない」は、Dedicator が別の手続でそれを与えうることを開いたまま読ませる —— それが案の意図だが、Dedicator が自分の権限の外の同意を ACD の通知だけで与えたと主張する読みを招かないかは見る。(3) 1.4 と同じ句なので、替えると門の後に CHANGES の差の一覧へ 1 項足すことになる。

**由来（2026-11-30・72 が確かめた）**: 句は 1.0 の §11.4 から在る（1.0〜1.3 は *"Where the Work contains personal data, or the likeness, voice, or performance of a person, any permission those laws require is not the Dedicator's to give"*）。errata E43（2026-11-01 の外部の敵対的監査 F-07）が、Dedicator 自身の肖像・声については偽だとして、1.4 で *"a person other than the Dedicator"* に限った（n8 の 6.4 は *another person's* でそれを保つ）。**E43 は、理由を外して「ここでは許しを与えない」とだけ言う代案を、理由が §5.2(d)（n8 の 2.5(d)）の在る理由を読み手に伝えるので採らなかった** —— PR 4517 の案（*this Dedication does not supply it*）はその代案と同じ形で、E43 の理由に答える必要がある。PR 4517 が持ち込んだ新しい場面は、E43 が扱った「Dedicator 自身の権利」でなく「Dedicator が別の立場（親権・代理）で持つ他人の同意の権限」である。

**最小の別案（72）**: 理由を残したまま別の立場を開くなら、*"any permission that law requires is not the Dedicator's to give under this Dedication"*（+3 語）—— 「この Dedication の下では」と限るので、別の手続での同意は文の外に出て、*not the Dedicator's to give* が §5.2(d) の在る理由を伝える働きは残る。**逆側**: *under this Dedication* は 6.4 の第 1 文（*grants no permission under the law of data protection …*）と重なって見える（同じことを 2 度言う型・Chestek 氏 2026-01-24）。案と別案と「変えない」の 3 つを、門の後に反例の担当に当てる。

**門の後に見ること**: 上の 3 つの形を比べ、E43 の理由（なぜ 2.5(d) が在るかを本文が伝える）を落とさない形を選ぶ。採否は合議。次の番号は T175。

## 23. T174 —— 放棄が含む「補償の権利」に時点の限りが無い（種・2026-11-30・材料は 7f（1.5 の台帳 §19.2・PR 4662）と 7e の照合・読み 72・**反例済み**（あり・portfolio-7f）・**門の読みの後の議題。いまは草案に当てない**）

**文**: n8 の 2.1 第 3 文 *"The surrender and the waiver include any right under the Covered Rights to compensation, remuneration, levy, or royalty."*。1.0〜1.3 の §3.2 は *"… and includes any right to compensation, remuneration, levy, or royalty arising from any use of the Work."*、1.4 の §3.2 も同じ語（*"and include"*）。1.0 から在るので、欠陥の記録は errata の側 —— errata E96（Low・7f が 2026-11-30 に足した・`ACD-1.0.errata-2.md`）。1.5 の CHANGELIST の errata の表と草案の冒頭の「Still open」にも E96 を載せた（PR 4664）。

**別の読み**: 適用の前に第三者が犯した侵害への損害賠償の請求（既に生じた請求）まで放棄に含まれる。*any use* も *for the full term* も時点を限らないので、採用者は、適用の前の侵害者を訴える権利を知らずに手放しうる。

**2 つの層（7e の照合）**: (1) 語の層 —— 時点の語で閉じられる（1.4 の形なら *arising from any use after this Dedication takes effect* のような句、n8 なら第 3 文に「適用の時から」の句・+6 語ほど）。(2) 法の層 —— 既に生じた請求が Covered Rights に入って放棄できるかは法域が決め、語を足しても残る（行き先は jurisdictions と法律家への問いの候補）。

**逆側**: (a) 時点の句を足すと、「適用の前の使用の補償は留保した」と明示することになり、適用の前に Work を受け取っていた受け手（例えば以前の非公開の配布先）に Dedicator が請求できる読みを本文で開く —— 1.5 の 7.1 の「渡した写しについて後から狭めない」の向きとの関係を見る。(b) 集合管理の報酬（私的複製の補償金など）は、使用の時と支払いの時が離れるので、時点の語がどちらに掛かるかが割れる。(c) 語数（B3）。(d) 1.4 も同じ形なので、変えれば CHANGES の差の一覧に 1 項増える（T173 と同じ扱い）。

**門の後に見ること**: 語の層の最小の形を (a)(b) の反例に当て、法の層は jurisdictions の各法域の段（損害賠償の請求権が著作権と別に譲渡・放棄できるか）へ行き先を付ける。採否は合議。次の番号は T175。

**反例（portfolio-7f・2026-11-30・門の前に用意した材料）**: (1) 本文を変えずに Dedicator の驚きを減らす道が既に在る —— `ADOPTING.md` の「What you cannot get back」（PR 4666）と FAQ A13（PR 4701）が、適用の前に E96 を知らせる。T174 が守るのは Dedicator で、いまの形が守るのは受け手（適用の前の受け手も含め、1.4 §3.2／1.5 §2.1 の放棄が及ぶ限り補償の請求を受けない）なので、時点の句を足すと (a) の受け手の不利を本文に書き込む —— 守る相手を受け手から Dedicator へ寄せる変更で、n8 の 7.1（渡した写しについて後から狭めない）の向き —— 受け手の依拠を守る —— から離れる。7.1 に反するのではない（7.1 は後から足す条件や沈黙で狭めることを止める文で、時点の句は適用の時に範囲を狭く定める・72 の照合）。(2) 最小の句（1.4 の形なら *after this Dedication takes effect*）は (b) を閉じない —— 補償金のように、使用が適用の前で権利の発生や分配が適用の後に来るとき、どちらの時点を見るかを句が決めない。(3) 7f の推しは「本文は変えない」。手引きで適用の前に E96 を知らせる案だが、請求を起こすことや和解することで望む権利を残せるかは別に確かめる必要がある（2026-11-30 照合・下の訂正）。**逆側**: 手引きを読まずに適用する採用者は守れず、errata E96 は残る。法の層（既に生じた請求が放棄できるか）は語を変えても変えなくても残る。

**(3) の留保（2026-11-30・本文照合）**: 旧文は「適用の前に請求を起こす・和解する」を Dedicator が請求を残す手段としていた。しかし、1.4 §3.2 と 1.5 §2.1 は、既に提訴した請求を放棄から外すとは書かない。提訴だけで残るという結論は、この本文からは出ない。和解後の権利が元の侵害の請求と別に扱われ、放棄の外に残るかも、和解の内容と法に関する未確認の問いである。手引きで知らせることは驚きを減らすが、請求の保全を証明しない。残したい請求がある採用者については、適用前にその扱いを法律家と確かめることを案内する案として比べる。E96 を閉じたことにも、時点の句が不要だと確認したことにもしない。

**CC0 の閉じ方 —— 3 つ目の形の材料（2026-12-03・本文 28・材料の追加で、草案には当てない）**: CC0 1.0 の §2 は、放棄の対象に *"associated claims and causes of action, whether now known or unknown (including existing as well as future claims and causes of action)"* を含め、既に生じた請求を放棄することを明示する（https://creativecommons.org/publicdomain/zero/1.0/legalcode.en と SPDX の licenseText を 2026-12-03 に別の agent が読み、2 つは一致した。モデルを通った取得で、写しは rounds/ に無い。OSI の公開アーカイブでは Henrik Ingo 氏が `license-review` 2012-02-21（件名 Request for consultation with CC on patent）に同じ文を引いている —— `~/osi-archive-cache/license-review-2012-February.txt`。氏の論点は特許で、既に生じた請求ではない）。つまり E96 の「別の読み」（適用の前の侵害への請求まで含む）は、承認の審査に出た公有化の献呈（CC0 は 2012 年に `license-review` へ出て、CC が取り下げた —— 承認はされていない）では、欠陥ではなく文に書かれた設計である。これで (i) 時点を限る句・(ii) 変えない、のほかに **(iii) 時点を限らず、既に生じた権利も含むと明示する**形が立つ —— 受け手を守る向き（上の反例 (1)）を保ち、7.1 の向きとも揃う。(iii) は E96 の 2 つの害のうち「読みが割れる」を閉じ、「採用者が知らずに手放す」は手引き（ADOPTING・FAQ A13）に残す。**逆側**: (1) 明示は、採用者が手放すことを本文で確定させる —— 知らせはするが、手放したくない採用者の道（適用の前に請求を処理する）は本文の外に残り、その道が効くかも上の留保のとおり確かめていない。(2) CC0 の括弧は *claims and causes of action* に掛かり、n8 の第 3 文は *compensation, remuneration, levy, or royalty* の権利に掛かる —— 対象の語が違うので括弧をそのまま写せない（Covered Rights の外の請求は n8 の 2.5(d) の *known or unknown* が受け持ち、2.5(d) も既に生じた請求を名指さない・against #272 と同じ系）。(3) 語数は +5〜+8（B3）。(4) 決める側が CC0 のこの括弧を論じた文は、無い（2026-12-03・採掘 portfolio-e8 [bc76ee] が `~/osi-archive-cache` の全 511 file —— license-discuss 1999-04〜2026-12・license-review 〜2026-11 —— で、*existing as well as future*・*accrued*・*past infringement*・*prior infringement*・*release of claims*・*causes of action*・*future claims*・*retroactiv* ほかを、引用の行を除いて当て、当たりを全部発言者つきで読んだ。献呈やライセンスが適用の前に生じた請求を手放すことを決める側が論じた文は 0。CC0 §2 の括弧に当たったのは決める側でない参加者だけで、論点は特許 —— Chuck Swiger 氏 2012-02-21 は句を「Work についての請求一般を Affirmer がしない約束」と広く読んだ（参加者の読み・逆側の材料）。沈黙は是認でも否認でもない）。(5) 法の層（既に生じた損害賠償の請求が著作権と別に放棄できるか）は、(iii) でも (i) でも残る。**門の後に見ること（足す）**: 上の 3 つの形 (i)(ii)(iii) を同じ反例に当てる。
