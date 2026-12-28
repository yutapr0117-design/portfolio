# EVID17B の手書きの冊 1/2（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `f5d7a2b4ef64239d…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `EVID17-NNNN` で、前に受けた別の zip と重なる。この置き場では `EVID17B` と呼ぶ。どれを採ったかは [READINGS-C.md](READINGS-C.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACD 1.7 を新規ライセンスとして評価するための判断材料

### 最初に決めたい三点

**1　配布できなくなる部品があるか。**　0001の英文は、追加条件なしで渡せる範囲に再許諾を限定する。受領者が追加条件を満たせる場合でも、その人は上流から直接許諾を得る必要が生じ得る。採否は、上流が献呈者だけに許諾した具体例で決める。上流が全員に直接許諾する例だけを試すと差を見落とす。

**2　誰に何を約束させるか。**　0013と0029で、権利を買った人の役割を明示する。0004の代金例外を与えるかは別の判断になる。写しの購入者だけに注目すると、その承継人自身が配布者として有償販売できるかを見落とす。

**3　同じ寄与者が別の作品を公開すると、どの特許が増えるか。**　0003では、別件の公開だけで制限が外れる読みを閉じる。0005では、行使だけができる請求項への不行使約束を維持する。前者は特許許諾の対象を狭くし得る。後者は約束の対象を広くし得る。どちらも元の特許権者の行為までは保証しない。

#### 0001に付随する表示の試案

上流から許諾された部品で§2.2の再許諾が働かない場合、範囲を通知にどう表すか。次の例はリリース記録の書式案で、認定済みの事実でも下流への義務でもない。部品、行為、権利者、別途の入手経路を一行ずつ記す。表示だけで不足する許諾を埋められない。

> The grant for our adapter covers the files in adapter/. For vendor/sdk.bin, we have no authority to grant redistribution on these terms. Obtain permission for that file from its rightsholder or build the adapter without it.

外部SDKの除去でビルドできなくなる場合は、切り離した状態でソースが実際に利用できるかも点検する。

### 公開基準に照らす

[Open Source Definition](https://opensource.org/osd) と [The License Review Process](https://opensource.org/licenses/review-process) の新規ライセンス基準を参照。以下の N はこの資料内で同ページの基準を順に指す。各行は確認すべき問いであり、適合の認定を示さない。

| OSD | 具体的な反例と確認点 | 案の番号 |
|---|---|---|
| 1 | 同梱媒体を販売する権利承継人が写しの対価を受け取れるか。使用料請求とは別に読む | 4・13・27 |
| 2 | 実行形式しか配らない事例で、変更に使う形のソースと現実の入手経路を確認できるか | 6・18 |
| 3 | 自作の改変部分も含む版を同じ条件で配れるか。上流部品に付いた条件は誰が負うか | 1・14 |
| 4 | 変更後のソースから作った実行形式を配れるか。真正な出所の説明を妨げないか | 14・25 |
| 5 | 個人、法人、権利取得者の差が、立場に伴う義務の範囲を超えないか | 7・13・29 |
| 6 | 商用処理や学習を禁じる別規約があるとき、誰の権利に対して効くか | 22・28・32 |
| 7 | ミラーから受け取る人が追加署名・登録・権利者との連絡を要するか | 19・24・30 |
| 8 | 単体モジュールを製品から抜いても同じ上流許諾に依拠できるか | 2・20・30 |
| 9 | 同梱した別プログラムの条件や第三者の表示を一律に変更しないか | 1・10・27 |
| 10 | 画面なしの利用で権利を失わないか。受付での事前提示は寄与に限られるか | 6・7・24 |

| 新規基準 | 反対の立場からの質問 |
|---|---|
| N1 再利用 | 別団体が本文に手を入れず、ファイルの一部にだけ適用できるか。管理者交代で複製許可が揺れないか |
| N2 立場の公平性 | 権利者が配布先を拘束できるのに、受領者側からは約束の履行を求められない構造がないか |
| N3 重大な曖昧さ | 肝心の一部品の許諾が消える、支払可能性が変わる、特許範囲が動くという反例を優先して判断したか |
| N4 言語の明確さ | 例文を除いて本文だけで主体、対象、例外、時点を説明できるか。長い列挙の末尾は何に掛かるか |
| N5 すべての適用形態 | 一部のファイルへの適用、守秘寄与、承継後の配布でも同じ自由を検討したか |
| N6 履行可能性 | 寄与者の非公開の意思を知らない取込者に識別不能な作業を課さないか。具体的な実装で試したか |
| N7 既存許諾で埋まらない必要 | 次の比較で、現実の採用主体が既存の選択肢ではできないことを説明できるか |
| N8 完結性 | 変更案を統合した単一の英文本体だけで権利を読めるか。補足、試験、パッチに効力を依存させていないか |

### 既存の選択肢で十分かを先に試す

この比較は公開条文の限定された観点を扱う。記載がない場合でも、適用法から何も生じないとの結論は出さない。

| 比較する公式本文 | 既存案で足りる可能性 | ACDに残る立証課題 |
|---|---|---|
| [0BSD](https://opensource.org/license/0bsd) ・ [MIT-0](https://opensource.org/license/mit-0) | 主眼が表示を課さないソフトウェアの配布なら短い許諾で実現できる | 明示の特許許諾と、処理に由来する特徴を持つ成果物への適用をなぜ同時に要するか |
| [The Unlicense](https://opensource.org/license/unlicense) | 著作権の放棄の意図と広い利用自由を伝えられる | 独立の許諾と特許に関する約束の両方が具体的に必要な場面は何か |
| [UPL 1.0](https://opensource.org/license/upl-1.0) | 対象にするより大きな作品を事前に示し、通知を付けられる場合は有力 | 事前指定の難しい成果物と通知負担が同時に問題になるか |
| [Apache 2.0](https://opensource.org/license/apache-2.0) §§3–5 | 寄与とその組合せの特許、再配布時の義務、寄与の規定がある | 特定の特許訴訟で許諾が終わる点、通知・変更表示、特徴の由来の違いを別々に比較する |
| [BSD+Patent](https://opensource.org/license/bsd-2-clause-patent) | 寄与を加えた時点の組合せを明示している | 未採用の寄与や将来の学習結果を加える必要性と第三者の費用を示せるか |
| [Blue Oak 1.0.0](https://opensource.org/license/BlueOak-1.0.0) | 後でライセンス可能になる請求項も明記する | 将来の権限だけでは差を立証できない。通知の扱いと、ソフトウェアから離れた成果物について比較する |

**反証例**　自作のコマンドラインツールを商用再配布したいだけで、特許や機械処理の具体的な必要がない。この場合は0BSD等で足りる可能性が高い。必要性の根拠には使わない。

**検証候補**　特許を支配する提供者が参照実装を配り、別の実装者がそこから学習した特徴を持つモデルを、元コードを含めず再配布する。特徴と請求項を特定し、その因果関係、許諾に必要な権限、許諾と不行使約束の違い、既存許諾で不足する点を一件ずつ記録する。元実装が単なる評価入力だった場合も並べる。これは仮想例であり、実在の採用例として数えない。

### 提出に向けて揃える情報

- 提出者本人が、版・一意な名称・連絡先・実際の利用状況・既存の識別子の有無・該当するタグ情報を確認する。今回は1.7への切替や提出を行っていない。
- 英文の完全なプレーンテキストを特定し、OSD全体と特に3・5・6・9の根拠を確認する。N3の問題は、OSD違反と断定できなくても独立に評価する。
- [草案冒頭](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L12-L23) は法的レビューを受けていないと記す。法律家の起草・確認の有無、確認範囲、残る反対意見、AIの関与を事実どおり更新する。
- 同じ仮説から作った多数のケースを外部の支持や需要に加算しない。草案の採用判断、公開討議、正式な申請はそれぞれ別に扱う。正式審査中の本文差替えについては公式手順に戻る。

この資料は内部の検討用で、送信用メールや法律意見書は含まない。

## ACD 1.7　英文差し替え案32件

### 01　上流の条件を受領者へ引き継がずに済む権利だけを再許諾する

P0 ・ §2.2 ・ +25語 ｜ N3・N5 / OSD 3・7・9 ｜ Issue ・ PR ・ 個別差分

上流が献呈者にしか許諾せず、再許諾には下流での表示を要求する場合、条件付きで届く読みと何も届かない読みが残る。　私製SDKの再配布には全利用者による表示が必要。作者自作の接続部とまとめて配ったとき、SDKの許諾根拠を接続部に流用できない。

差し替え案　L175–178

```text
       licence, Section 2.2 reaches only what the Dedicator can grant on
       these terms without imposing further terms on You, breaching a duty to
       another person or incurring a payment to another person. It suffices
       that the Dedicator can do so when Section 2.2 first reaches that right
       or at any later time. This does not limit permission You have from
       another source.
```

**判断材料**　受領者に条件を引き継がせる読みを閉じる。既存の直接許諾は残るが、条件を引き受けていた人も別途権利を確保する必要があり得る。無条件で渡せない部品の範囲表示は別案で補う。

**確かめ方**　上流が表示を献呈者だけに求める場合と、各受領者にも求める場合を比較する。後日、受領者の条件が消えた時点を再判定する。

[§2.2 L175–178](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L175-L178) ・ [開示 L135](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L135) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L152)

### 02　ファイル単位の明示的な不適用を、定型の権利留保から分ける

P0 ・ §10.2 ・ +11語 ｜ N3・N4 / OSD 7・8 ｜ Issue ・ PR ・ 個別差分

全体の適用表示と、特定ファイルだけを対象外にする一文が併存する。代替条件の名がなくても対象外になるかで配布可能な範囲が変わる。　配布物の根に適用表示があり、parser.c にだけ “This file is not under ACD-1.7” とある。単なる “All rights reserved” と区別する。

差し替え案　L570–571

```text
       submitted, puts under other terms instead of this Dedication or
       expressly excludes from this Dedication, even without naming other
       terms. Except as to a statement that Section 10.4 describes, a notice
       that adds terms to
```

**判断材料**　明示的に外した部分は別の許諾を要し得る。対象を狭める案で、既に適用済みの部分への後付け取消しを認めない。

**確かめ方**　最初の提供時に本人が明示した不適用は有効とする。同じ一文を後から追加した場合と自動生成の権利留保だけの場合は除外しない。

[§10.2 L570–571](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L570-L571) ・ [開示 L125](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L125) ・ [1.7-60](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L553)

### 03　別作品への表示で先の寄与の特許範囲を広げない

P0 ・ §2.3 ・ -9語 ｜ N1・N3・N7 / OSD 3・8 ｜ Issue ・ PR ・ 個別差分

§1.3のWorkを一人分まとめて読むと、別件の公開だけで寄与者向けの組合せ制限が外れ得る。　Pに修正を寄与した会社が無関係の辞書Qを公開。その日からPと社外装置Zの組合せに許諾が及ぶかを試す。

差し替え案　L200–205

```text
       For each Contribution to which the Dedicator applies this Dedication
       only under Section 10.4, the only combination covered by paragraph (a)
       is with the material that Contribution was submitted for inclusion in,
       as it stood at first inclusion or, if never included, at submission.
       An application to other material does not change this limit.
```

**判断材料**　対象物ごとの読みを採る。包括的な読みで保護されたはずの組合せが外れる。同じ寄与自体を別途公開した場合は再判定する。

**確かめ方**　初回取込版、未採用なら提出版を維持する。Qだけを出しても変わらず、同じ修正自体の独立した適用では限定の前提を外す。

[§2.3 L200–205](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L200-L205) ・ [開示 L147](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L147) ・ [1.7-18](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L168) ・ [1.7-19](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L189)

### 04　権利承継後も複製代金と利用料を分ける

P0 ・ §5.4 ・ +6語 ｜ OSD 1・5 / N2・N3 ｜ Issue ・ PR ・ 個別差分

§7.2に拘束される後の所有者は、承継しただけでは献呈者にならない。複製の対価の例外を誰が使えるかが残る。　会社を吸収したSが旧製品を同梱した記録媒体を販売する。媒体価格と、購入後も実行ごとに請求する許諾料を分ける。

差し替え案　L364–366

```text
       (c)  a payment You agreed to make for a copy or service supplied by
            the Dedicator or by a person bound by Section 7.2 in respect of
            that supply, but not for permission to use the Work; or
```

**判断材料**　承継した範囲で代金の例外を引き継がせる。受領者から見れば無償での引渡しを主張する余地が狭まる。第三者の再配布自由は維持する。

**確かめ方**　元の提供者、承継して提供する人、単純な転売者を区別する。許諾料の名をサービス料に替えても例外には入れない。

[§5.4 L364–366](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L364-L366) ・ [開示 L148](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L148) ・ [1.7-38](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L365) ・ [1.7-47](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L433) ・ [1.7-48](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L443)

### 05　自社提供のモデルでも行使権限だけを持つ特許の約束を残す

P0 ・ §5.6 ・ +2語 ｜ N3・N7 / OSD 7 ｜ Issue ・ PR ・ 個別差分

§2.5(b)は所有も自由な許諾もできないが行使できる請求項に触れる。§5.6の例外にはその全体が列挙されていない。　企業が他人の特許を行使でき、作品から特徴を学習したモデルを自社で提供した。同じモデルを受領者自身が作る場合と比べる。

差し替え案　L387–388

```text
       the Work, a Covered Right, a Patent Claim, or a claim that Section
       2.5(b) or 2.5(d) reaches. The Dedicator covenants not to assert rights
       in that material
```

**判断材料**　不行使の範囲を広く読む。実施許諾には変換せず、権利者本人を新たに拘束しない。先行契約に基づく援助例外は維持する。

**確かめ方**　所有なし、支配なし、行使権のみの例で約束と許諾を別々に判定する。特徴の出所が無関係ならこの変更では救わない。

[§5.6 L387–388](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L387-L388) ・ [開示 L146](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L146) ・ [1.7-21](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L209) ・ [1.7-22](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L240) ・ [1.7-41](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L394)

### 06　取得速度の例外を実質的拒否や自動取得禁止に使わせない

P1 ・ §5.5 ・ +30語 ｜ OSD 2・6・10 / N3・N6 ｜ Issue ・ PR ・ 個別差分

速度だけの約款とサーバ設定が同じか、実質的に取得できない速度まで含むかが曖昧。　公開中の同じソースを自動クライアントは完了前に必ず打ち切られ、人手だけ取得できる設定を試す。

差し替え案　L379–380

```text
            than as to a copy of the Work that the service provides. A term
            or measure limiting only the rate of obtaining that copy is
            outside Sections 2.5(d), 5.1 and 5.2 if and only if retrieval can
            in practice be completed while the copy is offered and automated
            retrieval is not precluded.
```

**判断材料**　技術的な速度制御も例外に含める一方、提供中に完了できない制御や自動取得の禁止を外す。現実的な取得時間には判断が残る。恒久ホスティングは約束しない。

**確かめ方**　通常の帯域制御、完了不能、手動限定、取得後の再配布制限を分離する。最後の三つにこの例外を使わない。

[§5.5 L379–380](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L379-L380) ・ [開示 L149](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L149) ・ [1.7-39](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L375) ・ [1.7-41](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L394)

### 07　自動投稿でも特許を含む事前提示の相手と場所を確定する

P1 ・ §1.11 ・ +31語 ｜ OSD 5・7・10 / N3・N6 ｜ Issue ・ PR ・ 個別差分

無人の投稿処理に通知を返しただけで、投稿者に示したことになるか。投稿に使う画面と実際の送信先が異なる。　人が修正を確認して配信を指図し、予約処理が夜に提出する。汎用の利用規約ページ、投稿先が指定した確認画面、完了通知を比べる。

差し替え案　L128–129

```text
       Dedication and that this includes its patent licence. For an automated
       submission, the notice must be shown to the person directing it. A
       step designated by the receiving venue for that particular submission
       counts as a place of submission. Material is excluded if it is marked,
       when it is sent, in the material or in a record
```

**判断材料**　投稿先が指定した手続で当該送信を指図する人への提示を認める。汎用の登録時同意だけで将来の全投稿を取り込まない。提示の仕組みのない経路は残る。

**確かめ方**　投稿先端末か指定された当該手続で送信前に特許まで示す。送信後のログ、ボット宛だけ、権限のない閲覧者への表示を外す。

[§1.11 L128–129](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L128-L129) ・ [開示 L145](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L145) ・ [1.7-10](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L99) ・ [1.7-11](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L110)

### 08　守秘寄与の除外範囲を送信時に確定する案を試す

P2 ・ §10.2 ・ +6語 ｜ N3・N6 / OSD 7 ｜ Issue ・ PR ・ 個別差分

現案は守秘寄与に後から狭い別条件を付けられる。取込時の確認結果が初回提供まで変わり得る。　非公開の修正を受け取り、製品に組み込んだ翌日に一部を別条件にする通知を受ける。第一の交付先が代理人か独立した受領者かを変える。

差し替え案　L569–569

```text
       than the time Section 10.2 states, or, for a Contribution, the time it
       is actually sent, even if later deemed
```

**判断材料**　現行の意図的な選択を反転する実験案。献呈者が提供前に一部を取り戻す余地を狭める。発効自体は守秘解除だけで早めない。採用時は項目21とT458を再検討する。

**確かめ方**　送信時までの狭い別条件は尊重する。送信後の変更は除外を作らない。寄与を含む適格な提供がないときは発効させない。

[§10.2 L569–569](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L569) ・ [開示 L139](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L139) ・ [1.7-60](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L553) ・ [1.7-61](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L564)

### 09　送信と同時に届いた非公開の辞退記録を扱う

P1 ・ §10.4 ・ +23語 ｜ N1・N3・N6 / OSD 5・7 ｜ Issue ・ PR ・ 個別差分

共に公開した記録に限定すると、守秘の受付窓口へ同時に届いた署名付きの辞退を取り落とし得る。　受託者が提出し、依頼主は提出番号付きの別記録で自分の特許だけを留保する。その記録は窓口に同時に届くが公開されない。

差し替え案　L588–590

```text
       another with that person's authority, states at submission that the
       person does not apply this Dedication to it. The statement must be in
       the Contribution, in a record published with it, or in a written
       record that unambiguously identifies the Contribution and reaches the
       same recipient at the same time. For Section 10.4, a statement
       withholding
```

**判断材料**　本人分を全体として辞退扱いにする経路を増やす。外から見えないため、取込者による対象表示の正確さがより重要になる。第三者の意思は変えない。

**確かめ方**　提出を一意に特定できる同時の書面だけを追加する。後日の連絡、権限のない代理、別の提出番号は除く。

[§10.4 L588–590](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L588-L590) ・ [開示 L145](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L145) ・ [1.7-61](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L564) ・ [1.7-62](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L577) ・ [1.7-63](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L588)

### 10　他人の表示ごと転送した部分の出所を区別する

P1 ・ §10.4 ・ +26語 ｜ OSD 7・9 / N3・N6 ｜ Issue ・ PR ・ 個別差分

他人の適用表示を残して転送しただけの部分について、提出者は新たに献呈しない。後段の識別対象ではこの場合が明記されていない。　自作パッチの途中に、既に他者の表示が付いた関数をそのまま含める。提出者の特許を当該関数のために使えると誤認し得る。

差し替え案　L602–604

```text
       material as to which a person stated otherwise, that Section 1.11
       excludes, that a person merely passed on as described above, or that
       was submitted for inclusion but is not a Contribution will identify
       that material and, where it is excluded only as to some
```

差し替え案　L607–608

```text
       can determine what this Dedication does not cover for each such
       person. Identifying a person who merely passed on material does not
       affect any earlier dedication. That undertaking binds that Dedicator,
       does not require the Dedicator to make public an identity
```

**判断材料**　取込側の献呈者の作業は増える。元の権利を否定せず、提出者本人から追加で何を得なかったかを示す。単純な再配布者に追跡を課さない。

**確かめ方**　自作部分、他人の表示付きの転送部分、明示辞退を別記する。転送だけを理由に元の許諾を消さない。

[§10.4 L602–604](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L602-L604) ・ [§10.4 L607–608](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L607-L608) ・ [開示 L145](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L145) ・ [1.7-61](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L564) ・ [1.7-63](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L588)

### 11　実演家や録音制作者のクレジットを情報変更の範囲に入れる

P1 ・ §5.2 ・ +21語 ｜ N3・N4 / OSD 3・4 ｜ Issue ・ PR ・ 個別差分

実演家が著者でも権利者でもない場合、献呈者が付けた情報について明示された権限が欠ける。　教育ソフトに付属する音声を別形式に移すと実演家欄が落ちる。追加したのは献呈者で、名前の本人は別人である。

差し替え案　L338–339

```text
       the Work, its author, a performer in it, the producer of a recording
       in it, a credited writer or director of a film in it, a holder of a
       right in it, or terms of its use, including any number or code
       representing that information (except an
```

**判断材料**　献呈者が許可できる範囲で対象情報を広げる。第三者本人の権利や法の要件は残り、本人による全面同意を示さない。

**確かめ方**　実演家名、制作者名、脚本家と監督の表示を含める。第三者だけが付した情報と虚偽の推薦への変更は対象に足さない。

[§5.2 L338–339](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L338-L339) ・ [開示 L187](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L187) ・ [1.7-35](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L343) ・ [1.7-36](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L348) ・ [1.7-44](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L411)

### 12　重大な識別漏れを通知後も直さない場合の損害を分ける

P2 ・ §8.2 ・ +45語 ｜ N2・N3・N6 / OSD 7 ｜ Issue ・ PR ・ 個別差分

除外部分や管理団体の識別を怠った場合、履行命令への留保と損害の制限は別に働く。　除外されたライブラリを具体的に指摘されてからも表示を直さず、31日目以降の新たな配布で受領者に直接の損害が生じる。

差し替え案　L504–504

```text
            breach of a covenant in Section 3.1, 5.1, or 7.5.

       Nor does Section 8.2 limit liability for direct loss caused by a
       material failure to identify what Section 2.5(a) or 10.4 requires, to
       the extent the loss occurs more than 30 days after the Dedicator
       receives notice specifying the failure and while it remains
       uncorrected.
```

**判断材料**　識別漏れの放置に関する免責を部分的に狭める試案。30日は提案値。新しい請求権は作らず、許諾は終了しない。小規模な献呈者への負担が重ければ見送る。

**確かめ方**　受領前の損害、期限内の訂正、因果関係のない損害を追加例外に含めない。§8.2(a)(b)の既存の除外はそのまま。

[§8.2 L504–504](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L504) ・ [開示 L85](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L85) ・ [1.7-23](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L265) ・ [1.7-55](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L499) ・ [1.7-63](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L588)

### 13　受領者の自由、献呈者の約束、免責の三つを別文にする

P0 ・ §4.1 ・ +2語 ｜ OSD 1・3・5・6・7・9 / N3・N4 ｜ Issue ・ PR ・ 個別差分

例外が並列か、承継人への拘束が献呈者の資格を修飾するのかで、誰にどの義務が残るかが変わる。免責条項まで利用条件に見える。　昨日は利用者だった会社が今日一件の特許だけを取得する。保有する別製品の配布に新しい条件が付かないか。

差し替え案　L294–298

```text
  4.1  This Dedication imposes no condition, obligation or restriction on You
       in respect of Covered Material except for duties You have as a
       Dedicator or under Section 7.2. Section 8 concerns warranties and
       liability. It does not condition any permission. No permission ends or
       narrows under this Dedication for any reason, including litigation by
       You against anyone.
```

**判断材料**　§7.2により拘束される限度を明文化する。免責の効力を維持し、権利取得前の利用を遡って条件付きにしない。

**確かめ方**　単純な利用者、献呈者、後の取得者を別々に読む。いずれでも提訴だけで既存の許諾が終わらないことを確認する。

[§4.1 L294–298](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [開示 L129](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L129) ・ [1.7-28](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L301) ・ [1.7-29](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L307)

### 14　改変版と編集物を同じ条件で配れることを動詞の直後に置く

P0 ・ §2.2 ・ +25語 ｜ OSD 2・3・4・9 / N4 ｜ Issue ・ PR ・ 個別差分

作成を認める列挙にある派生物と編集物が、後ろの再配布の目的語ではadaptationに含まれるか不鮮明になる。　改変した描画エンジンを同じ条件で配り、同じ媒体に別の辞書を収録する。辞書の権利は他人にある。

差し替え案　L172–172

```text
       sublicense the Work and its adaptations, derivative works and
       collections containing it. You may distribute all of these on these
       same terms to the extent of the Covered Rights, without limiting
       Section 4.3. The purpose of this
```

**判断材料**　列挙の欠落を埋める。無関係の部分への許諾を作らず、§4.3で他の条件を選ぶ自由も残す。

**確かめ方**　改変ソース、そこから作った実行形式、独立した辞書の三列で確認する。改変版には同一条件の道を残し、辞書の条件は変えない。

[§2.2 L172–172](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L172) ・ [開示 L113](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L113) ・ [1.7-17](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L160) ・ [1.7-31](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L322)

### 15　原稿や媒体の所有権を放棄の対象から外す

P0 ・ §1.6 ・ +13語 ｜ N1・N3・N5 ｜ Issue ・ PR ・ 個別差分

Workの範囲と「すべての権利」を合わせると、一点物の物理的な所有権まで手放す読みが残る。　署名入り回路図を美術館から借り、図面に適用表示を付した電子データを配る。原本を献呈者自身が持つ場合も並べる。

差し替え案　L86–86

```text
       personality rights. They also exclude ownership of any physical
       object, including one embodying the Work. A right that is a Covered
       Right when the Dedicator
```

**判断材料**　物そのものの所有権を定義上除外する。広い読みで原本への権利を期待する人には狭まる。デジタル複製への許諾は保つ。

**確かめ方**　自分の紙、借りた紙、デジタル複製で比較し、媒体の帰属を変えず図面の複製を許す。

[§1.6 L86–86](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L86) ・ [開示 L133](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L133) ・ [1.7-6](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L68) ・ [1.7-14](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L136)

### 16　通知例が特許の存在や全員の献呈を保証しない形に直す

P0 ・ §10.1 ・ -22語 ｜ N3・N4・N6 / OSD 7 ｜ Issue ・ PR ・ 個別差分

短い例にある全面的な権利留保の否定と特許許諾の断定だけを読むと、第三者の権利や寄与の例外を見落とす。　特許を持たない団体が対象ファイルを明示して配布し、外部の提出者が一人辞退する。適用例は受付画面にも使われる。

差し替え案　L536–545

```text
           Commons Dedication 1.7 (ACD-1.7). You may use, modify and
           redistribute the covered material, including for machine learning
           and text and data mining. Sections 2 and 6 define the rights given
           and their limits. The patent licence covers only claims and acts
           within Section 2.3. Other persons may hold rights. Material
           submitted for inclusion is dedicated under ACD-1.7, including its
           patent licence, subject to Sections 1.11 and 10.4. Section 8
           disclaims warranties and limits liability. The full text governs.
```

**判断材料**　適用範囲と例外を短い例にも残す。例文だけでは提出前の提示を立証できない。見本を使わず識別子だけで適用する経路を維持する。

**確かめ方**　作品の表示、特許範囲、辞退、免責を読み取れること。例に提出に関する特許許諾の記載を残し、単なるファイルへの記載と提示を区別する。

[§10.1 L536–545](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L536-L545) ・ [開示 L145](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L145) ・ [1.7-58](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L527) ・ [1.7-61](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L564) ・ [1.7-62](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L577)

### 17　適用範囲が先に決まらないと使えない解釈規則の循環を断つ

P1 ・ §9.1 ・ +18語 ｜ N3・N5 / OSD 7・8 ｜ Issue ・ PR ・ 個別差分

受領者に有利な読みを採る前に、その部分がCovered Materialに入るかどうかが争われる。　製品全体の表示と一つのファイルだけを外す表示がある。そもそも対象かを§9.1だけで決められるか。

差し替え案　L517–517

```text
       Dedicator or as a person Section 7.2 binds. Section 9.1 does not
       determine who applied this Dedication or to what material under
       Sections 1 and 10.
```

**判断材料**　適用の有無は§§1・10を先に読む。推定で対象が増える余地は狭まる。適用後の権利の広さを読むときだけ有利な解釈を使う。

**確かめ方**　対象外のファイルを§9.1だけで戻さない。対象と確定したファイルについて二つの許諾範囲が読めれば広い方を残す。

[§9.1 L517–517](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L517) ・ [開示 L125](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L125) ・ [1.7-56](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L511) ・ [1.7-57](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L523)

### 18　ソース形式を配れることと、現に入手できることを分ける

P1 ・ §4.2 ・ +14語 ｜ OSD 2・3 / N4・N6 ｜ Issue ・ PR ・ 個別差分

ソース提供義務がないという一文から、バイナリだけを渡しても入手経路の説明が要らないと早合点され得る。　公開元が閉鎖され、再配布者には変更に用いたソースの写しがあるが公開ページには実行形式しかない。

差し替え案　L302–302

```text
       anything on any terms, or inform anyone of anything. Permission to
       distribute source code does not imply that anyone has made it
       available. So far as the law
```

**判断材料**　提供の義務は追加せず、許諾と事実を分ける。プログラムごとに入手方法を確かめる必要は残る。条文で説明しすぎる場合は採用ガイドに移す。

**確かめ方**　現に入手不能な事例を条文だけで合格にしない。入手済みソースの配布を追加許可や報告に結び付けない。

[§4.2 L302–302](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L302) ・ [開示 L52](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L52) ・ [1.7-17](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L160) ・ [1.7-30](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L314) ・ [1.7-53](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L483)

### 19　放棄が効くかを調べる前に独立の許諾を読めるようにする

P0 ・ §2.7 ・ +9語 ｜ OSD 3・7 / N1・N8 ｜ Issue ・ PR ・ 個別差分

放棄の後に許諾が並ぶため、まず放棄の失敗を証明しないと許諾に頼れないと読まれる。　放棄の有効性は未判定で、配布者は実行形式を改変して販売したい。特許と著作権を別に扱う。

差し替え案　L271–272

```text
       another is effective. In particular, neither licence depends on the
       surrender or waiver failing. You need not determine which provisions
       take effect. None depends on the answer.
```

**判断材料**　独立性を短く明示する。存在しない権利を生むとは言わず、強行法に左右される限度は残す。

**確かめ方**　放棄が有効、無効、未判定の三通りで、いずれも許諾の発効を放棄の失敗に条件付けない。

[§2.7 L271–272](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L271-L272) ・ [開示 L155](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L155) ・ [1.7-14](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L136) ・ [1.7-16](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L152) ・ [1.7-20](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L202)

### 20　学習で生じたデータの中の複製を、入れ物と分ける

P1 ・ §1.8 ・ +11語 ｜ OSD 8・9 / N3・N7 ｜ Issue ・ PR ・ 個別差分

Resultの中にWorkの複製がある場合に、複製だけが外れるのか入れ物全体が外れるのかを明確にする。　検索用の埋め込みと、取り込んだ元コード全文を一つのレコードで配布する。

差し替え案　L106–106

```text
       is not itself a Result. Its presence does not prevent other data from
       being a Result.
```

**判断材料**　混在する記録に二つの分類を許す。新しい特徴が学習されたかという特許判断は別に残る。

**確かめ方**　純粋なコンパイル結果は複製として扱う。独立して定義を満たす埋め込みまで複製扱いしない。

[§1.8 L106–106](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L106) ・ [開示 L87](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L87) ・ [1.7-8](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L84) ・ [1.7-9](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L91) ・ [1.7-41](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L394)

### 21　先に与えた排他的な権限と、後の行使支援を分離する

P1 ・ §2.5 ・ +28語 ｜ N3・N6 / OSD 7 ｜ Issue ・ PR ・ 個別差分

献呈前に他人へ与えた権限が存続するだけで、他人への権限付与をしない約束に毎日違反し続けるかが残る。　以前から続く氏名利用契約を放置する場合と、献呈後に新しい請求を援助する場合を比較する。

差し替え案　L255–255

```text
            holds through the Dedicator. For paragraph (d), the mere
            continuation of an authorisation given before application is not
            a new authorisation. This does not excuse a renewal, extension or
            assistance after application.
```

**判断材料**　不作為だけで違反となる読みを狭める。受領者に対する既契約者からの請求は残る。更新・援助を免責しない。

**確かめ方**　権限の自然な存続だけを除き、献呈後の更新、拡張、個別請求の支援には通常の約束を適用する。

[§2.5 L255–255](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L255) ・ [開示 L143](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L143) ・ [1.7-21](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L209) ・ [1.7-22](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L240)

### 22　第三者による留保と献呈者が撤回できる留保を切り分ける

P1 ・ §3.1 ・ +15語 ｜ OSD 6・9・10 / N3 ｜ Issue ・ PR ・ 個別差分

誰が付した信号でも留保と読まないという表現が、独立した他人の留保まで取り消すように見える。　サイト全体の信号の下に、自作コードと他社の説明書が同居する。

差し替え案　L283–283

```text
       the Work. This Section does not withdraw another person's Reservation
       beyond the Dedicator's power to withdraw it.
```

**判断材料**　献呈者の権利についての効果を維持し、第三者が独自に持つ権利への過大な期待を避ける。§6.1の明記された例外は消さない。

**確かめ方**　同じ信号でも自作分と独立した他社分を分ける。献呈者による後発の留保禁止を弱めない。

[§3.1 L283–283](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L283) ・ [開示 L103](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L103) ・ [1.7-25](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L281) ・ [1.7-43](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L405)

### 23　独自に提供するResultの保証と損害制限を分ける

P1 ・ §8.1 ・ +22語 ｜ N2・N3・N4 ｜ Issue ・ PR ・ 個別差分

§8.1はWorkだけを、§8.2はResultの使用も挙げる。別途販売したモデルの保証にまで免責を拡張する読みがある。　献呈者が学習済みモデルの精度を別契約で保証した。購入者は同時に元コードも使う。

差し替え案　L489–489

```text
       keep available the Work. Section 8.1 concerns the Work, including any
       copy within a Result. It does not disclaim warranties for the rest of
       that Result.
```

**判断材料**　§8.1の適用をWorkに限定する。別契約との優先関係や§8.2による損害の範囲は別途残る。

**確かめ方**　Workのコピー部分、その他のモデル部分、損害額の制限を三つに分けて記録する。

[§8.1 L489–489](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L489) ・ [開示 L123](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L123) ・ [1.7-53](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L483) ・ [1.7-54](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L492)

### 24　公簿への記録を直接許諾の前提にしない

P1 ・ §7.6 ・ +16語 ｜ OSD 5・7・10 / N6 ｜ Issue ・ PR ・ 個別差分

公簿向け署名を請求する人の費用負担が、権利を得るための手数料に見え得る。　未公表の本名を開示しないと登録できない国で、仮名の献呈者が登録書類へ署名できない。

差し替え案　L476–476

```text
       disclosed publicly. Neither a request nor registration is required by
       this Dedication to obtain or exercise a licence.
```

**判断材料**　許諾自体に登録を求めない。法による第三者対抗の差は保存する。未公表の本名をさらす義務を加えない。

**確かめ方**　請求しない人にも許諾が届く。費用は任意の記録手続だけで検討し、後の権利取得者への効力は別扱いにする。

[§7.6 L476–476](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L476) ・ [開示 L157](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L157) ・ [1.7-20](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L202) ・ [1.7-52](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L477)

### 25　表示を残す行為だけと、新しい推薦文の追加を分ける

P1 ・ §6.3 ・ +5語 ｜ OSD 3・4 / N4 ｜ Issue ・ PR ・ 個別差分

保持だけなら虚偽でないとの例外を、表示の横に追記した虚偽の推薦まで守ると読ませない。　原作者の表示を残した改変版に「原作者公認」と根拠なく追記する。表示のみの版も作る。

差し替え案　L412–414

```text
       with a work. Neither omitting attribution alone nor retaining a notice
       that accompanied or was contained in the Work is itself such a
       representation. Any added statement is assessed separately.
```

**判断材料**　新規の虚偽表示に対して限られた約束を外すにとどめ、複製の許諾を終了させない。独自の表示義務も生まない。

**確かめ方**　表示を省略、旧表示を保持、保持して虚偽を追記の三件を試す。三件目だけを新しい主張として扱う。

[§6.3 L412–414](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7-DRAFT.txt#L412-L414) ・ [開示 L109](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/ACD-1.7.known-limits.md#L109) ・ [1.7-38](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L365) ・ [1.7-44](https://github.com/yutapr0117-design/portfolio/blob/2b46b9f0009c92c4c917ba64c27bd93a9b325630/LICENSES/CHANGES-ACD-1.7.txt#L411)
