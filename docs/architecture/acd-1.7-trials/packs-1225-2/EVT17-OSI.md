# EVT17 の手書きの冊 —— 審査のメモ 28（OSD 10・新規基準 8・既存 8・申請の準備 2）（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `74ffa5cbf80b6a45…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。冊の中の相対の link は元の zip の中を指す。

## 審査のための内部メモ 28件

「新規基準」はOSIの審査手続にある新規ライセンスの基準の掲載順。英語は検討用の記述案。投稿用の文面や審査結果ではない。

## EVT17-0025　OSD 1　販売対価と許諾料を別の取引に分ける

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

独立業者が複数由来のソフトを有償で同梱する。献呈者はサービス費用を別に取る。

### 英語の審査メモ案

The distributor may sell the bundle. The licences are royalty-free. A charge agreed with the Dedicator for supplying a copy or service is distinct from a fee for permission to use the Work.

### 受入条件と反例

使用1件ごとの許諾料に置き換えて§5.4(c)の境界を説明する。第三者の権利処理と混ぜない。

### 出典

§2.2 ・ §2.4 ・ §5.4 ・ §4.3 ・ 1.7-17 ・ 1.7-37 ・ 1.7-38 ・ OSI

## EVT17-0026　OSD 2　ソースの配布許可と実際の入手経路を二欄にする

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

バイナリだけを入れた媒体を受け取った。ビルド前に人が保守している入力ファイルの在処は未確認。

### 英語の審査メモ案

The grant covers source and object forms. A distributor need not disclose source under these terms. Record separately where the preferred form for modification of the particular program is actually available.

### 受入条件と反例

公開リリースの入手先、版、編集可能な入力、取得費用を採取する。中間生成物しか確認できなければ配布実態は未確認とする。

### 出典

§2.2 ・ §4.2 ・ §8.1 ・ 1.7-17 ・ 1.7-53 ・ OSI

## EVT17-0027　OSD 3　派生物を同条件で再配布できるか反対の読みで試す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

原作を含む翻案、原文をほぼ残さない派生物、独立部分を含む集合物の三つを比較する。

### 英語の審査メモ案

Section 2.2 expressly names preparation of derivative works. Trace distribution separately through the words on adaptations and collections in Section 4.3. The remaining question is whether a derivative outside both descriptions is covered on the same terms.

### 受入条件と反例

適用条件を変えずに全形態の再配布を示せないときはE94を残し、EVT17-0020の文案と比較する。

### 出典

§2.2 ・ §4.3 ・ §6.1 ・ 1.7-17 ・ 1.7-31 ・ OSI

## EVT17-0028　OSD 4　変更済みソースとそこから作った実行物を分けて読む

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

名称を維持して修正済みのソースと実行物を配布する。ライセンス文書そのものは変更しない。

### 英語の審査メモ案

The text permits modification and distribution in source and object form. Restrictions on the name of an edited licence document do not rename a fork of the software. No patch-only channel is specified.

### 受入条件と反例

変更済みライセンス本文の配布に切り替えた場面だけ§10.5を調べる。商標の許諾を推論しない。

### 出典

§1.8 ・ §2.2 ・ §4.2 ・ §10.7 ・ 1.7-8 ・ 1.7-17 ・ OSI

## EVT17-0029　OSD 5　人・組織・自動システムの受け手を取り替える

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

個人、法人、代理処理システムの順に同じファイルを受け取る。最後に法人だけが別途権利を譲り受ける。

### 英語の審査メモ案

The permissions extend to people and entities, including the operator and principal of an automated system. Obligations attached to a specific transfer of rights should be traced to that transfer, independently of the identity of the recipient.

### 受入条件と反例

権利の譲渡を外すと利用者ごとの差が残らないこと。所属だけで§7.2に入れる説明なら戻す。

### 出典

§1.4 ・ §1.12 ・ §4.2 ・ §7.2 ・ 1.7-4 ・ 1.7-28 ・ 1.7-30 ・ OSI

## EVT17-0030　OSD 6　計算用途の例示が他分野を狭めないかを試す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

非営利の索引と商用の手作業の翻訳を対照にし、作者の希望として研究用とだけ表示する。

### 英語の審査メモ案

The general grant covers any purpose. Listing computational uses does not confine it to them. Evaluate a separate field restriction as a separate assertion and check how the notice was placed.

### 受入条件と反例

用途を入れ替えても§2.2の入口が変わらないこと。独立した第三者の利用規約と権利者の希望を区別する。

### 出典

§1.9 ・ §2.2 ・ §4.2 ・ §4.4 ・ 1.7-17 ・ 1.7-32 ・ OSI

## EVT17-0031　OSD 7　二次取得者に追加の同意画面を要求しない

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

再配布先がオフラインでコピーを得る。仲介業者は独自規約を付けた。

### 英語の審査メモ案

The direct grant is traced to each Dedicator. Terms added by a distributor govern what it gives. Where acceptance is legally required, identify the standing offer and a possible act of acceptance without inventing a sign-up step.

### 受入条件と反例

申込の存続、行為による承諾の可能性、受益者の範囲を分ける。あらゆる法域で自動成立とはしない。

### 出典

§2.4 ・ §4.2 ・ §4.3 ・ §7.4 ・ 1.7-20 ・ 1.7-30 ・ 1.7-49 ・ OSI

## EVT17-0032　OSD 8　製品から切り出した部品に直接許諾を追跡する

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

共通ライブラリを元のアプリから取り出して移植する。ライブラリ内の1ファイルだけが別条件である。

### 英語の審査メモ案

A separable part of the identified Work need not stay inside a named product. First establish that the part was within scope when released. A timely, narrower notice can change that starting fact.

### 受入条件と反例

製品からの切離しに起因する変化と、当初から対象外だったファイルの差を記録する。

### 出典

§1.2 ・ §2.4 ・ §10.2 ・ 1.7-1 ・ 1.7-20 ・ 1.7-59 ・ OSI

## EVT17-0033　OSD 9　同梱物のライセンスと原作の条件を切り離す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

同じ媒体に独立の非公開ツールを収録する。別の場面ではツールの中に原作のコピーも埋め込む。

### 英語の審査メモ案

A separate program in the bundle may keep its own terms. Identify any embedded copy of the Work separately. Trace the promises about that copy to the party making them before inferring a constraint on other software.

### 受入条件と反例

独立ツールへの公開要求を作らない。埋込部分の抽出に関する献呈者の約束と同梱だけの場面を分ける。

### 出典

§4.2 ・ §4.3 ・ §5.1 ・ §5.6 ・ §6.1 ・ 1.7-31 ・ 1.7-34 ・ 1.7-41 ・ OSI

## EVT17-0034　OSD 10　端末やWeb画面を経ない配布を確認する

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

紙の媒体、端末、Webで同じソフトを配る。寄稿の受付だけは別の場所で行う。

### 英語の審査メモ案

Ordinary exercise of the permissions has no required interface. The format of an application notice and the evidence of a pre-submission notice for contributions answer separate questions.

### 受入条件と反例

閲覧ソフト、アカウント、送信UIがない利用者を排除しない。寄稿経路の証拠不足を通常利用の拒否にしない。

### 出典

§2.2 ・ §4.2 ・ §10.1 ・ §10.2 ・ §1.11 ・ 1.7-10 ・ 1.7-17 ・ 1.7-58 ・ OSI

## EVT17-0035　新規基準1　別の献呈者が原文を編集せずに使えるか検証する

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

独立した2者が別プロジェクトに適用する。例示の氏名・日付と本文の変更を混同しない。

### 英語の審査メモ案

Use the same terms for both adopters. Put names, dates and locations in their own notices. Test that neither needs permission from the authors of the licence to apply it to material in which they hold or may hold rights.

### 受入条件と反例

通知の差を除けば本文が同じであること。管理者限定の許諾手順が必要なら失敗。

### 出典

§10.1 ・ §10.3 ・ §10.6 ・ §10.7 ・ 1.7-58 ・ 1.7-59 ・ OSI

## EVT17-0036　新規基準2　献呈者だけが受ける保護を不利な側から記述する

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

素通しの配布者と自作の変更を献呈した配布者について、責任制限と改訂文書の命名を比較する。

### 英語の審査メモ案

Identify who benefits from the warranty and liability provisions. A pass-through distributor is not named as a Dedicator merely for passing on a copy. Assess that asymmetry even if distributors can add their own disclaimers.

### 受入条件と反例

非対称性を明記し、受け手に条件がないことだけで優遇なしとは判定しない。管理者例外も別に扱う。

### 出典

§4.1 ・ §8.1 ・ §8.2 ・ §10.5 ・ 1.7-28 ・ 1.7-53 ・ 1.7-54 ・ OSI

## EVT17-0037　新規基準3　複数の読みが結論に響くかを受領者別に判定する

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

譲受人には§4.1の例外が及ぶ読みと及ばない読みを並べ、受領者、譲受人、元の献呈者の結果を分ける。

### 英語の審査メモ案

A split can matter even if neither reading defeats an OSD freedom. Record whose duty, remedy or permission changes and whether Section 9.1 actually decides that question.

### 受入条件と反例

§8には§9.1を使わない。相違が残る対象、反対の読み、実害の例を一行ずつ残す。

### 出典

§4.1 ・ §7.2 ・ §9.1 ・ §8.2 ・ 1.7-28 ・ 1.7-47 ・ 1.7-57 ・ OSI

## EVT17-0038　新規基準4　一文の係り先を独立に復元させる

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

寄稿の最初の収録時点と、権利移転の対象列挙を説明資料なしで読む。

### 英語の審査メモ案

Ask two readers to identify the actor, object and time of each verb before showing them the change list. Compare the two reconstructions against the text and retain disagreements.

### 受入条件と反例

回答欄は未記入で渡す。読み手の肩書、数、合意を作らない。不一致を英文改稿又は明示的な留保に戻す。

### 出典

§2.3 ・ §7.5 ・ §10.4 ・ 1.7-18 ・ 1.7-51 ・ 1.7-61 ・ OSI

## EVT17-0039　新規基準5　適用経路の組合せと権利の欠落を区別する

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

放棄が成立しない状況と授権自体がない状況で、通常適用と寄稿による適用を比べる。

### 英語の審査メモ案

Track surrender, licence and covenant independently under each route. A surviving licence may matter when surrender fails. It cannot manufacture title the Dedicator never had.

### 受入条件と反例

少なくとも各経路で失敗した効果と存続し得る効果を示す。有限の試験をすべての法域の証明にしない。

### 出典

§2.1 ・ §2.2 ・ §2.7 ・ §9.2 ・ §10.4 ・ 1.7-14 ・ 1.7-16 ・ 1.7-61 ・ OSI

## EVT17-0040　新規基準6　公開時に実行可能な識別記録を作る

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

複数の除外者、事前委託、非公開の身元を含む素材を同時に出す。

### 英語の審査メモ案

Prepare a release-side record for excluded material, affected contributors and pre-existing collective arrangements. Check separately whether a requested registry document can be signed without public disclosure.

### 受入条件と反例

実名を要求せず不足する表示を報告できること。登録義務やこの様式の採用を受領者に求めない。

### 出典

§2.5 ・ §7.6 ・ §10.4 ・ 1.7-23 ・ 1.7-52 ・ 1.7-63 ・ OSI

## EVT17-0041　新規基準7　既存ライセンスでも実現できるケースを先に残す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

必須なのが表示不要だけの場合と、計算結果に関する明示の特許条項も同時に要る場合を比較する。

### 英語の審査メモ案

Start with the least demanding real use case. Remove each claimed requirement in turn. Retain an existing alternative whenever the remaining requirements can be met, and record why the removed feature matters to an actual adopter.

### 受入条件と反例

比較相手を承認済みの単独本文に固定し、異なる本文の長所を合成しない。実需要の裏付けがなければ必要性は保留。

### 出典

§1.8 ・ §2.3 ・ §4.1 ・ §4.2 ・ 1.7-18 ・ 1.7-19 ・ 1.7-29 ・ OSI

## EVT17-0042　新規基準8　本文だけで動作するかを添付物なしで読む

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

FAQ、記述子、外部参照資料が読めない状態で許諾範囲を追う。

### 英語の審査メモ案

Identify Sections 1 through 10 as the proposed terms. Test whether an external reference defines a concept or supplies an indispensable missing permission. Keep explanations outside the text under review.

### 受入条件と反例

補足がなければ許諾が成立しないと読む箇所を列挙し、その箇所は本文側の検討に戻す。

### 出典

§1.1 ・ §1.10 ・ §10.1 ・ §10.7 ・ 1.7-58 ・ OSI

## EVT17-0043　比較　0BSDで足りる条件を先に示す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

無表示でソフトを売るだけなら短い0BSDで足りるのではないか。

### 英語の審査メモ案

For ordinary redistribution without a notice condition, start with 0BSD. An additional question is whether the adopter needs express treatment of a controlled patent claim on a feature learned from the Work. Silence alone cannot establish that a particular use is unlawful.

### 受入条件と反例

許諾段落。特許の明文を必要とする判断記録がない場合、表示不要だけでACD固有の需要と数えない。

### 出典

§1.6 ・ §2.2 ・ §2.3 ・ §4.2 ・ 1.7-18 ・ 1.7-29 ・ OSI ・ 比較原文

## EVT17-0044　比較　MIT-0で足りる条件を先に示す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

複製物を入手した人による改変・販売・再許諾なら既存文で対応できる。

### 英語の審査メモ案

MIT-0 expressly accommodates sublicensing and sale by a person obtaining a copy. Test whether a direct grant before receipt or an explicit reservation policy matters to the proposed deployment. Do not assume those features are necessary.

### 受入条件と反例

冒頭の許諾段落。コピー未受領の処理主体が実在するか、取得済みの場合と比べる。

### 出典

§2.2 ・ §2.4 ・ §4.2 ・ 1.7-18 ・ 1.7-29 ・ OSI ・ 比較原文

## EVT17-0045　比較　Unlicenseで足りる条件を先に示す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

著作権の放棄と自由な利用だけであれば別の献呈は要らない。

### 英語の審査メモ案

The Unlicense already combines public-domain language and broad permission. Test whether the adopter specifically needs a cumulative independent licence if surrender fails and express treatment of controlled patent claims. No conclusion about local enforceability follows.

### 受入条件と反例

第1〜3段落。公有化が中心なら候補に戻す。放棄だけが効かない場合の法的評価は別欄に残す。

### 出典

§2.1 ・ §2.2 ・ §2.7 ・ §4.1 ・ 1.7-18 ・ 1.7-29 ・ OSI ・ 比較原文

## EVT17-0046　比較　Apache-2.0で足りる条件を先に示す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

寄稿を組み込むプロジェクトには既に特許条項と寄稿の仕組みがある。

### 英語の審査メモ案

Apache sections 1, 3, 4 and 5 distinguish incorporated contributions, necessary infringement, redistribution duties and a patent-litigation trigger. Test an incorporated contribution first. Then isolate an unmerged submission and a learned feature absent from the distributed code.

### 受入条件と反例

§§1〜5。訴訟終了条件は対象を限る。通知維持が可能で組込み時の必須請求項で足りれば候補に残す。

### 出典

§1.11 ・ §2.3 ・ §4.1 ・ §4.2 ・ 1.7-18 ・ 1.7-29 ・ OSI ・ 比較原文

## EVT17-0047　比較　UPL-1.0で足りる条件を先に示す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

Larger Workに対象を指定できるなら、将来のモデルでも既存の特許条項で足りる場合がある。

### 英語の審査メモ案

Give UPL the strongest reasonable case. Assume an eligible larger work is listed and the licensors contributed the software to it. Then test an unlisted downstream result and separately assess the notice condition for copies or substantial portions.

### 受入条件と反例

許諾(a)(b)・表示条件。後発という理由だけで除外せず、指定ファイルと提供関係を記録する。

### 出典

§1.8 ・ §2.3 ・ §4.2 ・ 1.7-18 ・ 1.7-29 ・ OSI ・ 比較原文

## EVT17-0048　比較　CERN-OHL-P-2.0で足りる条件を先に示す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

Productを広く読めば処理で生まれた成果も比較対象にできる。

### 英語の審査メモ案

Assume for comparison that the input is Covered Source and the output is a Product. Check necessary infringement from the source as conveyed, access to applicable notices and the litigation triggers. Do not assume every weight file qualifies.

### 受入条件と反例

§§1.2〜1.5、3、4、6。該当性を保留したままでも特許の必要性と通知の違いを検討する。

### 出典

§1.8 ・ §2.3 ・ §4.1 ・ §4.2 ・ 1.7-18 ・ 1.7-29 ・ OSI ・ 比較原文

## EVT17-0049　比較　BSD-2-Clause-Patentで足りる条件を先に示す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

組込み時の組合せだけを対象にするなら、特許付BSDの方が短く説明できる。

### 英語の審査メモ案

The patent paragraph addresses the contribution alone and certain combinations at addition. Compare the same claim at first inclusion and later in a new combination. Distinguish the consequences of missing licence conditions from a litigation trigger.

### 受入条件と反例

表示条件1・2、特許(a)(b)。追加時の必須性、後発部品の由来、バイナリへの表示を確認する。

### 出典

§1.11 ・ §2.3 ・ §4.2 ・ 1.7-18 ・ 1.7-29 ・ OSI ・ 比較原文

## EVT17-0050　比較　MulanPSL-2.0で足りる条件を先に示す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

ソースと実行物の頒布と明示の特許条項なら既存文で足り得る。

### 英語の審査メモ案

Test the unmodified contribution and its original combination under section 2. Then test a later modification and an enforcement action by an affiliate. Record preservation duties under section 4 and the controlling-language rule under section 6.

### 受入条件と反例

§§1、2、4、6。英中の差が結果を動かす場合は優先する中国語の確認に戻す。

### 出典

§2.3 ・ §4.1 ・ §4.2 ・ §9.3 ・ 1.7-18 ・ 1.7-29 ・ OSI ・ 比較原文

## EVT17-0051　申請準備　実績、法務確認、提出者を別々の証拠に戻す

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

1.6の適用実績を1.7と混同すると、未適用の草案を採用済みとして扱う。AI生成の資料だけでは自然人の提出者や法的確認の履歴も示せない。

### 英語の審査メモ案

Keep the proposed version separate from the project’s current licence. Record actual deployments by version, the human submitter and steward contacts, drafting and legal review history, and any identifiers supported by evidence. A local LicenseRef is not proof of listing.

### 受入条件と反例

1.7の採用先・法務担当・連絡先に架空の値を入れない。申請時は平文、固有名と版、OSD全体と特に3・5・6・9、既存との差、利用例、判明している識別子・利用可能なタグを本人が確認する。

### 出典

§1.1 ・ §10.1 ・ §10.3 ・ 1.7-58 ・ OSI

## EVT17-0052　申請準備　申請候補を固定する前に証拠の再計算を可能にする

作成　OpenAI Codex / ChatGPT（OpenAI）　｜　AI生成・内部検討案・未投稿

### 検討する場面

複数版の試験結果を混ぜると、旧版しか読んでいないのに新しい文の適合性を確認したように見える。

### 英語の審査メモ案

Pin the text and the supporting records separately. Run the supplied examples on the recorded assumptions. Revisit changed clauses before relying on the outputs. If the text under formal review must change, distinguish withdrawal and resubmission from a silent update.

### 受入条件と反例

テスト入力、版、期待記録を同時に固定する。試験通過を承認、法的効力、法務レビューの証拠として扱わない。審査中の文を黙って差し替えない。

### 出典

§1.1 ・ §9.3 ・ §10.5 ・ 1.7-58 ・ OSI
