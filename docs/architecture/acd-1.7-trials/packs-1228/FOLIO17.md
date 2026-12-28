# FOLIO17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `3486ecaa384dedd7…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 最初の25組と確認用の10例

OpenAI Codex（ChatGPT・AI生成）　｜　非規範の検討資料　｜　全体　｜　検索

先に **0001と0007** を読み、表示の契機と寄与者ごとの適用が区別できるかを確認する。**0016** は文書の新版の扱い、**0020–0024** はソフトウェアの自由と新しいライセンスを必要とする理由を検討する。採否の記入欄は decisions.tsv。

| Issue | PR | 最初に見る検証例 |
|---|---|---|
| 0126 | 0126 | 他人の通知を渡したUだけを保留。Vの経路を残す。 |
| 0432 | 0432 | Uの留保と独立した先行適用が併存する。素材名だけの目録からUが漏れる。 |
| 0528 | 0528 | 通知は1.7、同梱版は1.6。版の不整合と通知経路を分ける。 |
| 0558 | 0558 | 大小文字だけの差と全文未添付を理由に表示を無効扱いしない。 |
| 1300 | 1300 | 改変文書の識別子中にある予約パターンを検出する。 |
| 1190 | 1190 | 翻訳の例外が不確かな場合に判断を止める。 |
| 1429 | 1429 | 前任者の二つの既刊から版と識別子を取り出して組み直す。 |
| 1584 | 1584 | 譲渡権限の欠如と版の衝突を同時に記録する。 |
| 2182 | 2182 | 文書と作品の区別を定めた§10.7で参照番号の転記ずれを検出する。 |
| 1879 | 1879 | 受領者の許可に関する否定語を照合する。 |

### 0001　「収録したが未適用」という説明から漏れる寄与を拾う

§1.11・§10.4　／　新規3・6／OSD 7　／　Issue・PR・差分

事前に特許表示がなく、投稿者が別途、直接適用したファイルを考える。非寄与でも別経路で適用済みになり得る。項25末尾では表示の理由が未適用に限られるように見える。

> For material sent for inclusion that is not a Contribution, Section 10.4 requires a Dedicator who includes it with the Work or causes its inclusion to identify it. Check any separate application under Section 10.2 independently.

**反対の読み**　直前の文は別経路を認める。末尾だけを引用した場合に範囲がずれる。

**採否の目安**　独立した適用の有無を入れ替えても非寄与の表示契機を保つ。受領者に表示義務を移さない。

### 0002　履行命令を制限しない文から命令の可否を断定しない

§8.2・§10.4　／　新規3・4　／　Issue・PR・差分

寄与の表示漏れについて解説は裁判所が履行を命じられると説明する。§8.2末文が扱うのは責任制限が命令に及ぶかどうか。

> Section 8.2 does not limit an order to perform those undertakings. Whether an order is available is a separate question. Damages for the omission alone remain subject to the limit, except as Section 8.2(a) and (b) state.

**反対の読み**　原文も命令を保証する意図とは限らない。裁判管轄ごとの前提が省略されると差が出る。

**採否の目安**　表示漏れだけの例と故意の不正が加わる例で例外を切り分け、命令の根拠を別に確認する。

### 0003　管理者不在時の「誰も出せない」を条文の射程に戻す

§10.5(c)・§10.6　／　新規1・3　／　Issue・PR・差分

初回公表者が後任を指定せず消滅したとき、解説は同名新版の公表が不可能と断定する。条文から確認できるのは後任の決め方があるかどうか。

> Section 10.6 then supplies no replacement publisher for Section 10.5(c). This leaves succession under applicable law open. The permission to redistribute previously published texts is a separate matter.

**反対の読み**　役割が当然に終了するなら実務上同じ結果になる。承継の有無は法域を特定して確認する。

**採否の目安**　消滅と明示譲渡を別例にし、既刊版の再配布まで停止させない。

### 0004　別作品への通知と実際の適用を区別する

§1.3・§2.3(a)・§10.2　／　新規3・5　／　Issue・PR・差分

パッチ提出者が社内の別ファイルに通知を置いただけでも特許の組合せ制限が外れるように項27を読める。社内保管では適用の契機がまだない。

> If that person later applies this Dedication under Section 10.2 to another piece of their own,

**反対の読み**　適用済みの前提なら従来の例でも足りる。適用後のWorkの単位に関する二つの読みは残す。

**採否の目安**　社内保管を除き、公開後の別作品と同一作品の差、LH-144の両論を維持する。

### 0005　審査入口で1.7への切替を未決として明示する

版管理・§1.1　／　新規8／提出準備　／　Issue・PR・差分

審査入口は将来の版を断定する。内部手続では合格後も別決定が要る。

> ACD-1.4 remains the submission target. The project plans to consider a successor based on ACD-1.5 (1.7 or 1.8, previously 1.6 or 1.7 until 2026-12-21)

**反対の読み**　将来の計画も履歴の一部なので、代替候補と予定を残す。

**採否の目安**　1.4の履歴、適用版1.6、草案冒頭と照合する。将来候補を提出済みと表示しない。

### 0006　凍結履歴の1.5行に残る将来の提出先を条件付きにする

版管理・§10.5(c)　／　新規8／提出準備　／　Issue・PR・差分

版の履歴だけ読むと、1.7か1.8のどちらかを必ず提出するように見える。

> Possible later submission targets built on it are 1.7 and 1.8 (until 2026-12-21, 1.6 and 1.7). ACD-1.4 remains the target unless a separate decision replaces it.

**反対の読み**　過去の会議で定めた予定は履歴として残す。凍結日と1.6の位置付けは動かさない。

**採否の目安**　表単体でも現在の候補、適用版、後継候補を区別できる。新しい議決があれば再評価する。

### 0007　他人の通知を添えて中継した部分は誰の表示対象か

§1.11・§10.4　／　新規3・6／OSD 7　／　Issue・PR・差分

Uは第三者の通知付き関数を転送し、Vは同じファイルの修正を自分の権限で提出。事前告知、意図、収録はある。Uの転送だけが末尾の識別義務を発生させるか。

> The opening sentence excludes material merely passed on with another person’s notice from that person’s application. The identification sentence lists a contrary statement, a Section 1.11 exclusion and a submission that is not a Contribution. Does a pass-through alone meet any of these descriptions?

**反対の読み**　転送に収録の意図がなければ、そもそも同じ事例にならない。単なるミラーと区別する。

**採否の目安**　三つの契機を別に検討。どれも確認できないときはUの適用と表示を別欄に置き、第三者の権利は留保する。

### 0008　一部留保と共同提出者の表示を対応させる

§10.4　／　新規3・6　／　Issue・PR・差分

Uだけが送信時に特許を留保し、Vは留保しない。配布目録にパッチ名しか残らなければVの適用まで失ったと読める。

> Record the affected person alongside the material for a personal exclusion. Withholding a single part can withhold that person’s entire application through this submission. Test V separately.

**反対の読み**　留保者がVの権限で両名について意思表示したなら別の例になる。

**採否の目安**　本人分のみと両名分の代理権がある留保を分け、実名を要求しない。

### 0009　招待限定の記録が寄与とともに公表されたか

§1.11・§10.4　／　新規3・4・6　／　Issue・PR・差分

守秘付きで招待者にだけ見える投稿欄に非寄与の印がある。招待制の宛先と記録の公表範囲を区別できるか。

> An invitation can qualify the receiving forum. It does not settle whether a record visible only to invitees was published with the submission. Compare the same words inside the patch itself.

**反対の読み**　公表を受領集団への提示と読むなら一致する。一般公開を要するなら外部欄だけでの除外は不確実になる。

**採否の目安**　新たな公開を求めず、パッチ内・招待欄・個別連絡で結果が分かれるかを記録する。

### 0010　先行する直接適用と投稿時の除外を併存させる

§2.4・§7.1・§10.4　／　OSD 7・8／新規5　／　Issue・PR・差分

同じコミットを単独公開後、投稿時だけ非寄与と明示した。投稿欄だけから先の許諾を消していないか。

> Maintain two dated entries for the same material. A later exclusion can block the contribution route without undoing an earlier effective grant. Verify the exact revision and person.

**反対の読み**　後で追加した行は同じファイルでも先行適用に含まれない場合がある。

**採否の目安**　同一版と新規追加行を分け、別人の先行適用を流用しない。

### 0011　一人への交付で誰の代理かを固定する

§10.2　／　新規1・3／OSD 5　／　Issue・PR・差分

献呈者の配送代行者が独立した顧客へ通知付きで交付した。代行者と受領者を混同していないか。

> Identify the person applying the Dedication, the authorised messenger and the recipient. Ask whether the recipient acts for the first person and whether the recipient owes confidence.

**反対の読み**　代理関係が不明なら商流図だけで決まらない。公衆への提供も別に残る。

**採否の目安**　本人の代理、守秘義務者、独立顧客を比較し、仲介者の存在だけで除外しない。

### 0012　通知と同梱文書の版違いを別欄にする

§10.1・§10.2　／　新規3・8／OSD 7　／　Issue・PR・差分

作者の通知は1.7、同梱した規約は1.6。通知の読取りと内容の一致を一つの合否にすると不整合を見逃す。

> Report the notice as found and the text as shipped. A copy is optional for the notice route. Preserve a conflicting copy for review before identifying the governing version.

**反対の読み**　同梱の1.6が別製品向けなら矛盾はない。対象の一致を先に確認する。

**採否の目安**　本文なし、旧版、同じ草案の写しを分け、競合から優先版を自動決定しない。

### 0013　文書名と識別子を別々に検査する

§10.5・§10.7　／　新規1・4／OSD 3・8　／　Issue・PR・差分

語を改変した規約文の名称だけを変え、識別子には社内接頭辞付きのACD-7を残した。先頭一致だけでは見逃す。

> For a modified licence document, check the name for the protected phrase and the identifier for the reserved digit sequence, each as a substring. Do not apply either test to the name of the program.

**反対の読み**　ソフトの名称に同じ文字列があるだけなら§10.7の区別が先。出所表示や商標については別に確認する。

**採否の目安**　規約名のみ該当、識別子のみ該当、ソフト名のみ該当の三例を区別する。

### 0014　優先言語の記述がない翻訳を直ちに配布不可としない

§9.3・§10.5(a)　／　新規3・4　／　Issue・PR・差分

翻訳と明示したが英語優先の記述がない日本語版。明文の例外を使えないことから、異なる名称での配布まで禁止と結論できるか。

> Section 10.5(a) expressly covers a translation labelled as such and stating that English controls. If either statement is missing, check the general modified-text rule and the proposed labels separately.

**反対の読み**　英語本文の優先自体は§9.3にある。ただし翻訳中の表示を省けるという結論には直結しない。

**採否の目安**　二要件を別々に落とした例と、両方を備えた例を比較。表示不足では例外の確認を保留する。

### 0015　再符号化の表示と整形だけの変更を分ける

§10.5(b)　／　新規3・4・8　／　Issue・PR・差分

段落の改行だけを変えたプレーンテキストと、語を変えずに別符号へ変換した版とで、同じ表示が必要か。旧§16.4の機械可読という語も確認する。

> Line breaks, indentation and markup have their own rule. A re-encoding has an express route when identified and word-preserving. The draft drops the former reference to machine-readable form.

**反対の読み**　文字コードの変更が常に再符号化に該当するかは別問題。語の順序や否定語が変われば整形だけとは扱えない。

**採否の目安**　改行、表示付き再符号化、語の脱落を別にテストする。#21702が既に扱う機械可読性の差は再提案しない。

### 0016　版番号だけを再利用した新版で二通りの読みを示す

§10.5(c)・§10.6　／　新規3・4・8　／　Issue・PR・差分

前任者が版2.0と識別子Xを公表。現任者が版2.0と識別子Yを使う。二つの値の組だけが新しければ足りるか。

> Does freshness attach to each field or only to the pair? Record collisions on version number, identifier and the exact pair independently. A reused version with a new identifier separates the two readings.

**反対の読み**　1.4の固定した一つの本文という説明は、個別の未使用を支持し得る。1.7本文は旧版の理由をそのまま含んでいない。

**採否の目安**　版だけ、識別子だけ、既存二版からの組み替え、両方が同一の四例を明示。個別未使用と組単位で結論が割れた例を残す。

### 0017　大文字と小文字の同一視を適用通知から版履歴へ持ち込まない

§10.2・§10.5(c)　／　新規3・8　／　Issue・PR・差分

旧識別子と新識別子が大文字小文字だけ異なる。適用時の識別子照合と管理者による未使用判定の規定が同じかを問う。

> Section 10.2 points to Section 10.1 identifiers. Section 10.5 has case language for restricted labels. Preserve an exact publication history and flag case-only differences without assuming the rule for one task decides the other.

**反対の読み**　同じ系列で衝突を防ぐ目的なら表記揺れを一つに扱う理由がある。これは運用方針として明示できる。

**採否の目安**　完全一致、大小差のみ、番号違いを保存し、誤って新規と確定する例をゼロにする。

### 0018　草案という表示を失った再掲を版履歴で追う

§10.5(c)　／　新規1・8　／　Issue・PR・差分

草案と明示して出された版を第三者のミラーが冒頭なしで再掲。管理者の初出とミラーを同じ公表記録にすると、草案例外が消える。

> Keep the original publisher and whether that publication was identified as a draft. A mirror may omit status information. Check the original before treating a number as used or free.

**反対の読み**　管理者自身による後日の無表示再公表なら別の記録になる。初出の表示を後続版へ自動継承しない。

**採否の目安**　管理者による草案、第三者ミラー、管理者による再公表を個別に扱い、原資料不明なら確認を保留する。

### 0019　新版を配布する者とその版をさらに改稿する者を分ける

§10.5(c)・§10.7　／　新規1・3・8　／　Issue・PR・差分

管理者が公開した新版に別の作者が新しい文を加えた。新版を受け取った人がさらに改稿するとき、旧版のthis textがどこまで及ぶか。

> Permission to distribute a qualifying new version does not by itself answer whose permission covers editing newly contributed words in it. Check the new version’s own document permissions and authorship before relying on an earlier text.

**反対の読み**　新版自体に同じ改稿許可があれば実務上の差は小さい。旧§16.4の引継ぎ文の削除は#21702にも記録済み。

**採否の目安**　同じ許可がある新版と、許可を落とした架空の新版を比較。旧版ファイルには変更を加えない。

### 0020　改変したソースから生成したバイナリの配布を明示して検証する

§1.2・§1.8・§2.2・§4.3　／　OSD 2・3・4　／　Issue・PR・差分

翻訳したソースから実行形式を生成し、元と同条件で配る。規約文の改名規定やResultの定義から、バイナリの配布許可を推測していないか。

> Trace the right to modify and distribute the adaptation in source and object form through Sections 2.2 and 4.3. Test a rebuild from edited source expressly. Inspect source availability separately from the licence grant.

**反対の読み**　§2.2が改変ソースからのビルドを一文で明示するかには反論があり得る。別の文書でしか補えないなら本文の問題として扱う。

**採否の目安**　原ソース、改変ソース、再ビルド版それぞれの語を特定し、ソース取得経路は実配布物で別途確認する。

### 0021　無表示配布だけで新設理由を立てない

§2.2・§4.2　／　新規7／OSD 1　／　Issue・PR・差分

小型ライブラリを表示なしで含めたいだけの配布者に、ACD固有の必要はあるか。

> For unrestricted redistribution without a carried notice, compare MIT-0, 0BSD and the Unlicense first. Identify an actual deployment requiring a further express permission before presenting a gap.

**反対の読み**　既存文面に特許の語がなくても、すべての法的保護が欠けるとは言えない。明記が必要な場面を証拠で分ける。

**採否の目安**　既存案で足りれば新設理由から外す。必要性の証拠と利用者の同意を推定しない。

### 0022　UPLのLarger Worksを使える場合も比較に残す

§1.7・§2.3(b)・§2.4　／　新規7　／　Issue・PR・差分

対象の製品を事前に列挙でき、表示も維持できる場合を先に想定。将来のモデル名が未知という理由だけでUPLを除外していないか。

> Try identifying the larger project under UPL-1.0 before assuming coverage fails. Separately test an unlisted downstream model, an infringing feature traceable to the Work, control of the claim and the feasibility of carrying notice.

**反対の読み**　ACD側も処理したという事実だけでは足りない。必要な支配と特徴の出所が証明できない事例では優位を主張しない。

**採否の目安**　製品指定が可能な例と不可能な例を並べ、実際の必要性が未確認なら未確認のままにする。

### 0023　BSD+Patentと寄与が組み込まれなかった場合を比較する

§1.11・§2.3(a)・§10.4　／　新規7／OSD 9　／　Issue・PR・差分

公開投稿は受け付けたが採用しなかった。パッチ単独と、投稿時点の本体との組合せについて両方の許諾範囲を問う。

> Compare the contribution alone and the combination separately. For an unmerged submission, check the submission-time fallback in the draft and the addition-based wording in BSD-2-Clause-Patent. Verify every remaining predicate before claiming either grant.

**反対の読み**　投稿そのものが§1.11を満たさない場合がある。採用されなかっただけで他の経路の権利が失われるとは限らない。

**採否の目安**　事前表示、収録有無、結合先、請求項の支配を別欄にし、隣接する第三者ソフトへ条件を拡張しない。

### 0024　提出候補の英文を一つに特定してから証拠を付ける

§1.1・§9.3・§10.1　／　新規8／提出手続　／　Issue・PR・差分

草案の表紙、旧版の変更一覧、投稿用資料が別々に動く。添付する英文本体の版だけを変えるとOSD適合表と既存比較が古い版を指す。

> Bind the proposed plain-text attachment, the OSD analysis, comparisons and legal-review disclosure to one version. Keep the submitter, steward, deployments and review history factual. The draft has not been submitted or legally reviewed.

**反対の読み**　内部試験の合格は提出決定を意味しない。実在する提出者の確認や第三者による採用実績を架空の記録で埋めない。

**採否の目安**　OSD 3・5・6・9を個別に追跡し、版違いと未確認欄が消えるまで送信用の完成物と扱わない。

### 0025　ローカル検査器

Issue・PR・差分。単独の入力も分野別の採用分も検査できる。全件を試す場合は 軽量版 に同じ検査器を収録した。
