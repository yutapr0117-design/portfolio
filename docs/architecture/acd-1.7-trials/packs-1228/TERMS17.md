# TERMS17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex（ChatGPT）／取り込み: Claude（採掘 d23fd4・2026-12-28）／元の zip: `ACD-1.7-TERMS17-2064-OpenAI-Codex.zip`（sha256 の頭 `9c5b6a1ed5f7e4a0`）。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。下の 2 節は zip の `review/edits.md` と `review/OSI.md` の字のままで、zip の中を指すリンクだけを番号の字に替えた。2,064 組の元の文書は `terms17.xz`（`extract_packs.py TERMS17-0013` で出る）。

## 採掘の読み（2026-12-28）

この zip は 2026-12-28 に未受領と分かった 8 本の 1 つで、8 本のうち 1.8 の材料が出たのはこれだけだった（ほかの 7 本 = TRACE17-2020・FACT17-2036・RLY17-2063・SCOPE17-2080・SCOPE17-2076・DIFFCASE17-2023・SWITCH17-2276 は置かない。理由: 手書きの差分は固定の前の書き直しで字が消えていたか、変更一覧の言い換えで、場面は循環の型だった。読みの表は統合の台帳へ渡した）。

| 番号 | 判定 | 渡した先 |
| :-- | :-- | :-- |
| 0013 | 1.8 の材料 —— §5.5(b) の取得の速さの例外が受領後の制限を含まないと字で言う（+17）。審査での重みは下位（議題 195） | 本文（重みの順で後に） |
| 0014 | 1.8 の材料 —— §4.3 の末尾で「5 が禁じるかは課す人と素材で決まる」（+8）。READ28-2061 の 75020 と同じ条 | 本文（75020 と同じ枠で） |
| 0015 | 1.8 の材料 —— §5.4(d) の 2 つの除外の並び（+5） | 本文（重みの順で後に） |
| 0016 | 1.8 の材料 —— §10.1 の通知の例に単純な受領者の立場（+7） | 本文（束 1 の 10.1 の反例へ・別の字として重ねない） |
| 0001〜0008 | 固定した 1.7 の変更一覧への言い換え・補い。1.4 の原文に当てた限り事実の誤りは無い。0005（1.7-32 が 1.4 §6.4 を書かずに "Wider for recipients"）がいちばん近い | 本文（1.7 は直さず、1.8 の変更一覧で直す材料・本文が受けた） |
| 0009〜0012 | 開示（known-limits・errata）への足し。消す字の一部が今の main に無い（古い基準） | 採らない（向きはドシエが必要なら引く） |
| 0017〜2064 | 条件を組み合わせて作った場面 2,048 組。答えも同じ作成者が出す（循環）ので独立の確かめにならない | 採らない（1 つの型で・機械層の判断に揃える）。条を変えるときの場面の引き出しとして残す |

**逆側**: 条文の案 4 は語を足す向きで（計 +37）、上限 5,644 と議題 195 の順に照らすと、採るのは 0014 と 0016 の 2 つまでになりうる。手書きの 16 組は Codex 自身の見立てで、決める側の誰かが問うた記録ではない。

## 英文修正と本文試案を比較する16組

作成者　OpenAI Codex（AI生成）

**先に0002、0010、0007を確認。** 修正案の採否は一件ずつ決める。基準は[このコミット](https://github.com/yutapr0117-design/portfolio/commit/ed4cbf0a7268b87a2d02744af9e704fdb2873b43)。各案の差分は同じ基準からの独立案。

| ID | 変更先 | 提案 | 語数差 |
| --- | --- | --- | ---: |
| 0001（`TERMS17-0001` の pr.md） | CHANGES-ACD-1.7.txt L352 | 1.7-39で取得後の配布を速度例外から切り離す | +16 |
| 0002（`TERMS17-0002` の pr.md） | CHANGES-ACD-1.7.txt L360 | 1.7-40に旧§5.2末文の適用範囲を戻す | +26 |
| 0003（`TERMS17-0003` の pr.md） | CHANGES-ACD-1.7.txt L343 | 1.7-38で名称の用途と対象の約束を明示する | +21 |
| 0004（`TERMS17-0004` の pr.md） | CHANGES-ACD-1.7.txt L154 | 1.7-17で解析と抽出の参照先を分ける | +24 |
| 0005（`TERMS17-0005` の pr.md） | CHANGES-ACD-1.7.txt L306 | 1.7-32に旧§6.4の帰属表示に関する留保を加える | +26 |
| 0006（`TERMS17-0006` の pr.md） | CHANGES-ACD-1.7.txt L245 | 1.7-23で識別の約束と再配布時の義務を分ける | +18 |
| 0007（`TERMS17-0007` の pr.md） | CHANGES-ACD-1.7.txt L279 | 1.7-28と既知の制約第2部16項の読みをそろえる | +34 |
| 0008（`TERMS17-0008` の pr.md） | CHANGES-ACD-1.7.txt L396 | 1.7-46で沈黙と追加条件の比較範囲を分ける | +29 |
| 0009（`TERMS17-0009` の pr.md） | ACD-1.7.known-limits.md L123 | 第2部23項で保有・支配・他者経由の三経路を残す | +18 |
| 0010（`TERMS17-0010` の pr.md） | ACD-1.7.known-limits.md L179 | 第3部26項で後日の承諾と支払条件を別々に判定する | +19 |
| 0011（`TERMS17-0011` の pr.md） | ACD-1.7.known-limits.md L133 | 第3部3項で署名の対象と公表の限界を示す | +33 |
| 0012（`TERMS17-0012` の pr.md） | ACD-1.0.errata.md L156 | 正誤表から候補版自身の固定記録へ案内する | -2 |
| 0013（`TERMS17-0013` の pr.md） | ACD-1.7-DRAFT.txt L380 | §5.5(b)で取得後の行為を速度例外から明示的に外す | +17 |
| 0014（`TERMS17-0014` の pr.md） | ACD-1.7-DRAFT.txt L317 | §4.3の末尾で対象物と配布者の立場を分ける | +8 |
| 0015（`TERMS17-0015` の pr.md） | ACD-1.7-DRAFT.txt L368 | §5.4(d)の二つの除外要件を並列に置く | +5 |
| 0016（`TERMS17-0016` の pr.md） | ACD-1.7-DRAFT.txt L536 | §10.1の要約で単純な受領者の立場を明記する | +7 |

## 0001　取得の速さと再配布の回数は同じ上限か

`TERMS17-0001` の issue.md　`TERMS17-0001` の pr.md　`TERMS17-0001` の change.patch

実行サービスが「毎分1件取得可、月1回のみ再配布可」と書く。後半にも速度例外が及ぶか。

**基準の文**

> 1.7-39. Section 5.5 [ACD-1.4 Section 5.2, 7.2]. Narrower for recipients. A Dedicator's service that runs the Work for others and does provide a copy of it may set its own terms too, other than as to that copy, and may, by a term that does only that, limit the rate at which the copy is obtained. ACD-1.4 left out only a service that runs the Work "without providing a copy of the Work", and let You extract the contents "repeatedly and systematically, without limit" so far as the Dedicator's Covered Rights are concerned.

**修正案**

> 1.7-39. Section 5.5 [ACD-1.4 Section 5.2, 7.2]. Narrower for recipients. A Dedicator's service that runs the Work for others and does provide a copy of it may set its own terms too, other than as to that copy, and may, by a term that does only that, limit the rate at which the copy is obtained. A restriction on redistribution after receipt is not a limit on obtaining the copy. ACD-1.4 excluded only a service running the Work without providing a copy. Its Section 7.2 allowed repeated, unlimited extraction and re-utilisation of database contents as far as the Dedicator's Covered Rights were concerned. It did not promise unlimited delivery.

毎分の取得枠だけを残した例と、受領後の転送回数だけを残した例を別々に読む。後者に取得の例外を当てず、旧§7.2から配信量の保証も導かない。

**留保**　月間の取得量が速度制限かどうかは残る。一文が可分かも決めない。

## 0002　複合物の中のコピーに1.4でも残った保護が見落とされる

`TERMS17-0002` の issue.md　`TERMS17-0002` の pr.md　`TERMS17-0002` の change.patch

有料の教材に作品の一部が入る。教材の規約がその部分の複製を禁じる例を1.4と比べる。

**基準の文**

> 1.7-40. Section 5.5 [ACD-1.4 Section 5.2]. Wider for recipients. What is left out for the Dedicator's other material and its own service is left out of Sections 2.5(d), 5.1, and 5.2 only, so the covenant of Section 2.5(a) on Covered Rights in the Work holds there too. ACD-1.4 left it out of the whole of its Section 5, the covenant on Covered Rights included; its covenants on patents (Section 8.6) and on Moral Rights (Section 12.2) stood outside Section 5 and held already.

**修正案**

> 1.7-40. Section 5.5 [ACD-1.4 Section 5.2]. Wider for recipients. What is left out for the Dedicator's other material and its own service is left out of Sections 2.5(d), 5.1, and 5.2 only, so the covenant of Section 2.5(a) on Covered Rights in the Work holds there too. ACD-1.4 left it out of Section 5 as a whole, the covenant on Covered Rights included, but the last sentence of its Section 5.2 brought terms back within Section 5 to the extent they restricted what could be done with a copy inside that material. Its patent and Moral Rights covenants (Sections 8.6 and 12.2) stood outside Section 5 and held already.

旧§5.2の最後の二文と照らす。教材の他の部分への条件と内部のコピーへの条件を分けたまま、§2.5(a)が1.7で除外されない点を読めること。

**留保**　ここで戻るのは該当範囲の規約だけ。教材全体への権利行使まで1.4で禁じたと広げない。

## 0003　単なる個人名と出所を示す名称が比較表で混ざる

`TERMS17-0003` の issue.md　`TERMS17-0003` の pr.md　`TERMS17-0003` の change.patch

人名を作者の事実表示に用いた例と、同じ人名を商品の出所として用いた例で名称の例外を比べる。

**基準の文**

> 1.7-38. Section 5.4 [ACD-1.4 Section 5.1, 5.2, 11.1]. Wider for recipients. Three exceptions that ACD-1.4 already had shrink. The one for patents covers only what Sections 2.3 and 2.5(b) do not reach; the one for trademarks and names does not cover a claim that rests only on keeping a notice that came with the Work, leaving out attribution, or nominative reference, or an obligation not to do one of those things, nor a right of privacy, publicity, or personality in a name; and the one for payments covers only a copy or a service that the Dedicator itself provides.

**修正案**

> 1.7-38. Section 5.4 [ACD-1.4 Section 5.1, 5.2, 11.1]. Wider for recipients. Three exceptions that ACD-1.4 already had shrink. These exceptions qualify Sections 2.5(d) and 5.1. The one for patents covers only claims outside Sections 2.3 and 2.5(b). The one for trademarks and names specifies use of a name as an indication of origin. It does not cover rights of privacy, publicity, or personality in a name, a claim resting only on keeping a notice that came with the Work, omitting attribution or making a nominative reference as in Section 6.2, or an obligation not to do any of those things. The agreed payment must be for a copy or service the Dedicator provides, not for permission to use the Work.

作者を事実どおり示す文と出所を偽る文を交換する。§6.2で事実の参照を残し、§6.3の虚偽表示まで保護しないこと。

**留保**　商標利用の許可は発生しない。例外から外れても元の約束の要件が別途必要。

## 0004　解析が例示から消えたとの説明を定義まで追えるか

`TERMS17-0004` の issue.md　`TERMS17-0004` の pr.md　`TERMS17-0004` の change.patch

自動解析を行う人が旧版の analyse が新しい列挙に無いので対象外と読む。

**基準の文**

> 1.7-17. Section 2.2 [ACD-1.4 Section 4.2, 6.1]. Wider for recipients. The purpose is stated to be that every use, known or unknown, is permitted as fully as if no Covered Right subsisted, which speaks to a law that reads a grant by its purpose or asks that kinds of use be named; ACD-1.4 named "any means now known or later devised". Extracting, re-utilising, arranging, and broadcasting are named in this list; inspecting, analysing, storing, and caching no longer are, and the list is not exhaustive.

**修正案**

> 1.7-17. Section 2.2 [ACD-1.4 Section 4.2, 6.1, 7.2]. Wider for recipients. The purpose is stated to be that every use, known or unknown, is permitted as fully as if no Covered Right subsisted, which speaks to a law that reads a grant by its purpose or asks that kinds of use be named; ACD-1.4 named "any means now known or later devised". Extraction and re-utilisation, already named for databases in ACD-1.4, appear in the general list, alongside arranging and broadcasting. Inspection, analysis, storage and caching drop out of that list. Analysis remains an example of Computational Use in Section 1.9, which Section 2.2 expressly includes. Neither list is exhaustive.

両版で analysis と analyse を探す。新§2.2自体からの削除と、新§1.9に残る自動解析を同時に説明できること。

**留保**　自動処理以外の解析まで§1.9で処理しない。

## 0005　モデルへの謝辞が旧版では必要だったように読める

`TERMS17-0005` の issue.md　`TERMS17-0005` の pr.md　`TERMS17-0005` の change.patch

学習モデルの公開時に作者が引用を希望した。1.7で初めて無条件になったといえるか。

**基準の文**

> 1.7-32. Section 4.4 [ACD-1.4 Section 10.3]. Wider for recipients. A request by the Dedicator about a Result, or about something derived from the Work, is no condition under the Dedication either; ACD-1.4 spoke of requests about the Work.

**修正案**

> 1.7-32. Section 4.4 [ACD-1.4 Section 6.4, 10.3]. Wider for recipients. A request by the Dedicator about a Result, or about something derived from the Work, is no condition under the Dedication either; ACD-1.4 spoke of requests about the Work. Its Section 6.4 already said that You owed nothing under it for models, outputs or the other data it listed, including no duty to attribute.

同じモデルに対する引用希望を両版で読む。旧§6.4の効果を消さず、新§4.4で希望の扱いが明文化された範囲を言えること。

**留保**　別個の合意の効力を判断しない。

## 0006　管理団体の識別を単純な再配布者も維持するのか

`TERMS17-0006` の issue.md　`TERMS17-0006` の pr.md　`TERMS17-0006` の change.patch

公開前に委託した録音を第三者がコピーして配る。最初に識別情報を添えた人と、単に転送した人を比べる。

**基準の文**

> 1.7-23. Section 2.5 [ACD-1.4 Section 5.1]. Heavier for the Dedicator. A Dedicator who assigned or entrusted a right to a collective management organisation before applying the Dedication must identify the organisation, the material, and the right, in a form that accompanies the Work and from which a person or an automated system can determine them, when it applies the Dedication to that material or includes it in the Work.

**修正案**

> 1.7-23. Section 2.5 [ACD-1.4 Section 5.1]. Heavier for the Dedicator. A Dedicator who assigned or entrusted a right to a collective management organisation before applying the Dedication must identify the organisation, the material, and the right, in a form that accompanies the Work and from which a person or an automated system can determine them, when it applies the Dedication to that material or includes it in the Work. This undertaking does not require someone who merely passes on a copy to retain the identification (Section 4.2).

最初の適用者には団体・素材・権利の識別が残り、単に配る人にこの約束だけから通知保持が生じないこと。

**留保**　後の移転に対する§7.5の適用は別に確認する。団体からの請求が消えるとは言えない。

## 0007　例外を二つと断定すると§4.1の係り受けの留保が消える

`TERMS17-0007` の issue.md　`TERMS17-0007` の pr.md　`TERMS17-0007` の change.patch

譲受人が献呈者にならず、受け手と後の権利者を兼ねる。§7.2の句を独立に読んだ場合だけを結論としてよいか。

**基準の文**

> 1.7-28. Section 4.1 [ACD-1.4 Section 2.8, 10.1, 14.1]. Narrower for recipients. Beside Your capacity as a Dedicator, two exceptions are named: a person whom Section 7.2 binds, such as a later owner of the rights, so far as it binds that person, and what Section 8 states. ACD-1.4 bound such later owners in Section 2.8 and limited liability in Section 14, but did not name either as an exception here.

**修正案**

> 1.7-28. Section 4.1 [ACD-1.4 Section 2.8, 10.1, 14.1]. Narrower for recipients. Beside Your capacity as a Dedicator, two exceptions are named: a person whom Section 7.2 binds, such as a later owner of the rights, so far as it binds that person, and what Section 8 states. ACD-1.4 bound such later owners in Section 2.8 and limited liability in Section 14, but did not name either as an exception here. This comparison reads the reference to Section 7.2 as a separate exception. Whether it instead qualifies the reference to a Dedicator is disputed. Section 8 itself does not prescribe how to redistribute the Work.

§7.2を独立の例外とする読みと、献呈者の資格だけに掛ける読みをそれぞれ当てる。通常の受領者の配布条件がどちらの読みでも増えないこと。

**留保**　別の読みで§7.2と緊張が残る。変更一覧だけで曖昧さは解消しない。

## 0008　旧§2.2の二文で公開済みコピーという限定の位置が違う

`TERMS17-0008` の issue.md　`TERMS17-0008` の pr.md　`TERMS17-0008` の change.patch

非公開のコピーについて、長い沈黙と後からの規約追加が同じ条で同じように扱われるか。

**基準の文**

> 1.7-46. Section 7.1 [ACD-1.4 Section 2.2, 2.5]. Narrower for recipients. The rule that silence, delay, and non-enforcement narrow nothing is stated for a copy of the Work that has been made available; ACD-1.4 stated it of anything the Dedication gives away. The sentence that nothing permits the Dedicator to withdraw is gone; the word "irrevocably", which ACD-1.4 also used, stays.

**修正案**

> 1.7-46. Section 7.1 [ACD-1.4 Section 2.2, 2.5]. Narrower for recipients. The rule that silence, delay, and non-enforcement narrow nothing is stated for a copy of the Work that has been made available; ACD-1.4 stated it of anything the Dedication gives away. For further terms or restrictions, ACD-1.4 Section 2.2 already referred to a copy made available. Here Section 7.1 states their lack of narrowing effect, and Section 5.1 separately addresses imposing restrictions. The sentence that nothing permits withdrawal is gone. Both texts say that the Dedication is made irrevocably.

旧§2.2のコピー限定の直後に文の切れ目を置き、後文の沈黙には同じ限定がないと追えること。両版にある irrevocably を新設としないこと。

**留保**　コピーを誰が入手可能にしたかは第2部2項に残す。§4.1の不縮減も併読する。

## 0009　独占許諾後に保有の経路まで消えると仮定してよいか

`TERMS17-0009` の issue.md　`TERMS17-0009` の pr.md　`TERMS17-0009` の change.patch

独占許諾を出したが対象の請求をなお保有する事実を置く。支配の否定だけで結論できるか。

**基準の文**

> so an exclusively licensed claim comes in only as one that *"another person holds through the Dedicator"*

**修正案**

> so that control route can fail. Ask separately whether the Dedicator still holds the claim. If neither route applies, the remaining question is whether the claim is one that *"another person holds through the Dedicator"*

支配なし・保有ありと、双方なし・他者経由ありを分け、前者が保有経路だけで検討対象に残ること。

**留保**　保有の有無は事実と適用法次第。既存の授権が継続行為かという本問も未解決。

## 0010　後日承諾と同時に従量課金が残る場合の説明がない

`TERMS17-0010` の issue.md　`TERMS17-0010` の pr.md　`TERMS17-0010` の change.patch

権利者が再許諾を後日認めたが、仲介者は許諾のたびに共同権利者へ支払う。

**基準の文**

> so it reaches a right once the upstream owner consents

**修正案**

> so later consent may open that route, but only for what the Dedicator can then grant without breaching any remaining obligation to, or incurring a payment to, another person

承諾後も支払がある例と、支払義務も消えた例を比べる。前者で直ちに許諾済みとせず、後者でも過去の行為へ遡及させないこと。

**留保**　既払金、承諾前への遡及、終了後の効力は決めない。

## 0011　登記に必要な署名の説明に費用負担と非公開の限界がない

`TERMS17-0011` の issue.md　`TERMS17-0011` の pr.md　`TERMS17-0011` の change.patch

登録簿が署名に加え、未公表の実名を公にすることを求める。どこまで依頼できるか。

**基準の文**

> and a promise to sign what a register requires (Section 7.6). Nobody has to register,

**修正案**

> and a promise, on request and at the requester's expense, to sign documents a public register requires for the requester's Section 2.2 or 2.3 licence. The Dedicator need not thereby disclose publicly an identity it has not already disclosed publicly (Section 7.6). The Dedication does not require registration,

公的登録に必要な署名と、自主的な私的証明の請求を比較する。未公表の氏名の公表や費用負担まで献呈者へ移さないこと。

**留保**　登録要件や成否を保証しない。登録しない影響と契約上の義務を分ける。

## 0012　正誤表の末尾が固定済みの1.5を現在の草案と案内している

`TERMS17-0012` の issue.md　`TERMS17-0012` の pr.md　`TERMS17-0012` の change.patch

1.7を点検する人が旧1.5の読みの状態を今の状態と誤認する。

**基準の文**

> A draft may itself be fixed for a gate reading, as the current 1.5 draft is under `ACD-1.5-GATE.md`; any eventual text change must follow that version's gate and `REVISION-PROTOCOL.md`, not this paragraph alone.

**修正案**

> A draft may itself be fixed for a gate reading. Check the candidate's own gate file for its pin and result before proposing a change. Follow that version's gate and `REVISION-PROTOCOL.md`.

旧文を検索して現在の草案という記述が消え、1.5の過去の記録が維持されていること。候補の固定印は別ファイルで確かめる。

**留保**　当時の履歴、正誤表の数、固定済み本文は変えない。

## 0013　取得速度と取得後の制限を一つの条項に包めるか

`TERMS17-0013` の issue.md　`TERMS17-0013` の pr.md　`TERMS17-0013` の change.patch

ダウンロード頻度と下流への転送頻度を同じ画面で制限する。

**基準の文**

> term limiting only the rate of obtaining it.

**修正案**

> term that limits only how fast that copy is obtained. No such exception covers a restriction on what may be done with it after receipt.

毎秒の転送量、1時間の件数、取得後の配布件数をそれぞれ当てる。最初の二つの判断が意図せず分かれたら旧文を残す。

**留保**　how fast が帯域のみを意味し得る。頻度や期間枠を含める合意がなければ見送る。

## 0014　配布者が同梱物の一部だけの献呈者ならどこを調べるか

`TERMS17-0014` の issue.md　`TERMS17-0014` の pr.md　`TERMS17-0014` の change.patch

拡張機能だけを献呈した再配布者がパッケージ全体に規約を付ける。

**基準の文**

> Section 4.3 permits no person to impose what Section 5 forbids that person to impose.

**修正案**

> Whether Section 5 bars a term depends on the person imposing it and the material concerned. Section 4.3 does not override that bar.

変更していない部品を配る人と、その部品の権利を後から譲り受けた人を比較する。どちらも同じ資格と機械的に扱わないこと。

**留保**　二要素が全要件だと読まれ得る。対象外のサービスや対価の検査が抜けるなら解説だけにする。

## 0015　投稿手続と利用に掛かる条件の境界が分かりにくい

`TERMS17-0015` の issue.md　`TERMS17-0015` の pr.md　`TERMS17-0015` の change.patch

投稿時にテスト結果を求める場合と、配布の都度テスト結果を求める場合を比べる。

**基準の文**

> a term, asked of the person submitting a Contribution, about that Contribution, other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result.

**修正案**

> a term about a Contribution that the person submitting it is asked to accept, but only if it neither restricts use of the Work or any Result nor imposes an obligation in respect of such use.

投稿時のテスト添付だけなら寄与を除外せず、配布の都度の報告を求める場合は例外に含めない。置換条項の有無を独立に検査する。

**留保**　asked to accept が一方的な申請規則を狭める可能性がある。§1.11の判定が動くなら採らない。

## 0016　告知例だけで第三者の権利までなくなると読めないか

`TERMS17-0016` の issue.md　`TERMS17-0016` の pr.md　`TERMS17-0016` の change.patch

別ライセンスの素材と同梱されたコードの告知を見た人が、第三者への義務も消えたと考える。

**基準の文**

> Commons Dedication 1.7 (ACD-1.7). No rights in this work are reserved. No conditions are imposed on the work. No trademark or

**修正案**

> Commons Dedication 1.7 (ACD-1.7). This notice covers only what the Dedicator can give. Merely receiving or redistributing this work carries no conditions under this Dedication. No trademark or

同梱素材の権利、受け手自身が献呈者になる場合、特許を含む投稿前告知の三点を元の告知例と照合する。

**留保**　§7.2の拘束や将来取得する権利、§3.1の留保撤回を要約し切れない。短い例を優先する場合は解説だけに残す。


## ACD 1.7を審査者に説明する前に

作成者　OpenAI Codex（AI生成）　／　内部検討用　／　2026年12月26日

**最初の問いは、既存のライセンスでは具体的にどの配布が難しいか。** 草案の強みとして検証する候補は、作品の計算利用から生まれた結果に、特定の要件の下で特許許諾が及び、通常の受領者に表示や再配布条件を課さず、特許訴訟だけを理由にその許可が終了しない、という組合せである。モデルに言及したという事実だけでは需要も独自性も示せない。実在の配布工程、権利者の説明、代替策で欠ける許可の三つをまだ必要とする。

## 実例を崩す順番

1. 1553（`TERMS17-1553` の issue.md） の辞書を含む翻訳モデルでは、辞書に明示された分割手順を使う。献呈者が請求項を無負担で許諾できるという仮定で、§2.3(b)の候補にする。成果物の他の権利の処理は残る。
2. 1556（`TERMS17-1556` の pr.md） では機能の体現はあるが、先行する独占契約がある。所有だけでは§2.3の許諾を説明できない。§2.5(b)で献呈者からの行使が制約されることと、相手の独占的ライセンシーに対する抗弁を区別する。
3. 1562（`TERMS17-1562` の pr.md） では辞書は選定用に処理されただけで、他の経路もない。§2.3(b)の必要性の実例から外す。記録が足りない場合は 1564（`TERMS17-1564` の pr.md） のように保留する。
4. 旧版の§8.4にもモデル・出力、教示・体現、量の閾値を置かない規定がある。1.7で初めてモデルが許諾対象になるとは説明できない。1.7の§1.8で原作品のコピーは結果から切り分ける。§5.5の例外は§2.3や§2.5(b)を丸ごと外さない。

## 既存の選択肢を先に試す

| 比較先 | 残る問い | ACDの必要性が弱まる例 |
| --- | --- | --- |
| [0BSD](https://opensource.org/license/0bsd) と [MIT-0](https://opensource.org/license/mit-0) | 簡潔な許可で足りるか。ともに特許を独立に明記する条項を置いていない。黙示の許諾の有無は別問題。 | 対象になる特許が存在せず、目的が表示条件のないソフトウェアの配布だけ。 |
| [Apache-2.0 §§3–4](https://opensource.org/license/apache-2.0) | 寄与単体や提出先との組合せによる必然的な侵害を対象とした許諾で足りるか。特定の特許訴訟での終了と、配布時の条件を検討する。 | 寄与と作品の範囲で必要な行為が覆われ、配布者が通知等を維持できる。 |
| [CERN-OHL-P-2.0 §§1.4、3、6](https://opensource.org/license/cern-ohl-p-2.0) | Product の広い定義は有力な反例。仮に結果が入っても、配布された対象ソースについて権利行使が必然的に侵害する請求項か。通知維持や§6.2の終了も比べる。 | 定義に当てはまり、その特許範囲と条件で具体的な配布が完結する。 |
| 既存の承認済みライセンスと権利者の追加許諾 | 追加の許可の主体・対象・版と移転後の扱いを追えるか。 | 同じ相手から必要な特許の許可を別に得られ、受け手が追跡可能。 |

この比較は候補の絞込みに限る。市場の全ライセンスを調べたという主張や、組み合わせた別文書が承認されるという主張には使えない。実際に新規性を示せない場合は比較先の採用を優先し、独自性の記述を取り下げる。

## OSDを確かめる表

[Open Source Definition](https://opensource.org/osd) の項番号。リンク先の設例は反例を探すためのもの。**外部規約の問題がそのままACDの違反になるとは判定しない。** 作品、配布者、献呈者の立場と、規約を実際に課す主体を特定する。

| 項 | 反例となる場面 | 草案と確認点 | 設例 |
| --- | --- | --- | --- |
| 1 | コピー取得の上限で販売まで制限 | §2.2、§5.4(c)、§5.5(b)。提供代金と利用料を区別する。 | 0017（`TERMS17-0017` の issue.md） |
| 2 | ソースを一律に外部へ出せない | §§2.2、4.2。許諾の射程と、実際の配布物で改変に適したソースを入手できるかを両方調べる。 | 0019（`TERMS17-0019` の issue.md） |
| 3 | 変更はできても同じ条件で派生版を配れない | §§2.2、4.3。原権利者の範囲、E94に残る adaptation の読み、同条件での配布を別々に確認する。 | 0530（`TERMS17-0530` の issue.md） |
| 4 | パッチ流通まで禁止 | §§2.2、4.2、6.2。作者名、変更、名称利用を区別する。 | 0022（`TERMS17-0022` の issue.md） |
| 5 | 利用者の属性で制限 | §§1.4、4.2。企業や競合への適用を比べる。 | 0025（`TERMS17-0025` の issue.md） |
| 6 | 商用利用の禁止 | §§2.2、4.2、10.2。追加文と別ライセンスによる置換を切り分ける。 | 0026（`TERMS17-0026` の issue.md） |
| 7 | 受領の都度、別契約への署名を要求 | §§2.4、4.2、7.2。受領者本人の許諾経路、法が承諾を要求する場合の申込み、移転後の効力を分ける。 | 0028（`TERMS17-0028` の issue.md） |
| 8 | 特定製品に入ったままの利用しかできない | §§1.2、5.6。切り出したコピーを調べる。 | 0029（`TERMS17-0029` の issue.md） |
| 9 | 無関係な同梱ソフトにも同じ条件を要求 | §§4.1、4.3、5.1。別作品と派生物の区分を確認する。 | 0030（`TERMS17-0030` の issue.md） |
| 10 | 画面や端末を強制 | §§2.2、4.2。機械的処理にクリックが要るか。§1.11の投稿前告知と区別する。 | 0031（`TERMS17-0031` の issue.md） |

## 新規ライセンスとして残る論点

[OSIの審査手順と新規基準](https://opensource.org/licenses/review-process) に沿う。次の順は作成者による検討順。

- **重要な曖昧さ、読みやすさ（3、4）**　0007（`TERMS17-0007` の pr.md） で§4.1の二通りの読みを試す。通常の再配布者の許可や承継人の負担に差が出るときは、解説の追記だけで済ませない。
- **適用の全パターン、履行可能性（5、6）**　0010（`TERMS17-0010` の pr.md） と 0011（`TERMS17-0011` の pr.md） で、支払が残る権利や非公開の本人情報を要求する登録を調べる。仮想例を採用実績に算入しない。
- **再利用性、構造上の優遇（1、2）**　§§1.3、7.2、10.3、10.5–10.7。別の組織が本文を変えずに使えるか、Steward の改版権限が作品の利用権に波及しないかを確認する。特許の持ち方で実際の許諾が異なる例も示す。
- **既存ライセンスとの差、自己完結性（7、8）**　上の比較で一例ずつ根拠を特定する。変更一覧やこのZIPを読まない人にも条文だけで必要な権利と負担が分かることが目標。

提出時に必要になるのは人間の提出者による確認、版を特定した英語の全文、OSD全体と特に3・5・6・9への説明、既存の利用実態、管理者・連絡先、識別子の扱い、最も近い承認済みライセンスとの比較、法的レビューと起草者の開示など。1.7は草案であり、今回の作成物は審査依頼の文面ではない。原稿はAI生成で、法律家による確認も独立した審査も行っていない。
