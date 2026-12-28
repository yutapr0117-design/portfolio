# REWRITE17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `f68403e6190ab224…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-D.md](READINGS-D.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## OSIの審査を意識した読み方

### 判断の優先順位

1. **誰が、何を根拠に、いつから使えるか。** §2.7、§2.4、§4.2を一度に読む。権利放棄が認められないときにも明示許諾を読めるか、受領者が追加の契約や特定の操作を強いられないかを試す。§4.1の例外、§7.2により拘束される立場、§8の条件は併読する。
2. **通常の配布でどこまで追跡が必要か。** §7.1、§1.3、§3.2を確認する。著作者の権限や第三者の権原が実際に存在するかという問いと、下流への手続の追加を区別する。
3. **文書そのものに何ができるか。** §6.1、§6.4、§7.3、§9.2で、黙示の許諾、個人の同意、強行法、他の法域での効力を保証していないかを調べる。特定の法域で必ず有効だと断言する説明は避ける。
4. **例示を本文に置く必要があるか。** 説明を足しても読者の答えが変わらなければ基本文か現行文を残す。例示を限定列挙と読めるようになった場合も戻す。公開草案に検討過程をそのまま転記しない。

### 番号の読み方

[Open Source Definition](https://opensource.org/osd) の項目を O、[The License Review Process](https://opensource.org/licenses/review-process) の「Standard for new licenses」の項目を N と略した。この略記はこの資料用で、点数や判定ではない。条ごとの番号は関連する問いに絞った。最終案では全文について全項目を確かめる。

| O | 何を確認するか | この案での読み方 |
|---|---|---|
| 1 | 自由な再配布 | 販売した写しにも無償の写しにも元の許諾が及ぶか |
| 2 | ソースコード | §2.2のソースとオブジェクトコードの扱いを維持し、実際の配布方法も別に検討する |
| 3 | 派生物 | 改変、派生物の作成、同じ条件での配布を妨げないか |
| 4 | 原著者のソースの完全性 | 通知や表記変更を改変内容の制限へ転化していないか |
| 5・6 | 人・集団、利用分野による差別 | 自動化、非営利、商用のいずれに対しても差を作っていないか |
| 7 | 下流への権利の移転 | 個別の再契約や同意画面を新設しないか |
| 8 | 特定製品からの独立 | モジュールを取り出した後にも適用されるか |
| 9 | 他ソフトの制限 | 同梱した別のソフトへ本条件を課していないか |
| 10 | 技術中立性 | 端末画面や特定の信号形式に依存していないか |

| N | 問い | 残すべき証拠 |
|---|---|---|
| 1 | 他の許諾者も条文を変えず同じ結果を得られるか | 管理者が交代した他プロジェクトの適用例 |
| 2 | 許諾者だけに構造的な優位がないか | 受領者の立場から見た一方的変更・撤回の可否 |
| 3 | 曖昧さにより適用結果が変わらないか | 同一事例で結論が分かれた英文とその理由 |
| 4 | 英文の主語、例外、参照先が明確か | 誰の行為をどの時点で評価するかを示した対訳メモ |
| 5 | どの適用形態でもOSDに適合するか | 権利者・配布経路・処理方法が変わる対照例 |
| 6 | 現実に条件を守れるか | 署名、登録、記録、送付を誰が要するかの実演 |
| 7 | 既存ライセンスが満たさない用途があるか | 次節の比較と利用者の実例 |
| 8 | 全文だけで許諾を読めるか | 任意の補足資料を取り除いた全文での再確認 |

### 新しいライセンスが必要な理由を試す

検討の仮説は、公開者が可能な範囲で権利を放棄し、放棄の効力を確認できない場合にも、下流が明示の著作権・特許の許諾を参照でき、通常の再配布で通知の同梱を条件とされない、という組合せに実需があること。§1.9の自動処理とResultの扱いは、その必要性を試す一つの例として使う。下表は条文にある仕組みの比較に限る。

| OSI掲載の比較対象 | 既存の仕組み | ACDの必要性に対する問い |
|---|---|---|
| [The Unlicense](https://opensource.org/license/unlicense) | 著作権の公有化の意思と広い利用の自由を記す | ソフトウェアを自由に使いたいだけならこの短い文で足りるか。独立した明示許諾と特許の条文が必要な実例はあるか |
| [Zero-Clause BSD](https://opensource.org/license/0bsd) | 簡潔な利用・複製・改変・配布の許可があり、通知保持を条件にしていない | 通知の負担をなくす目的だけで新しい文書を増やす合理性は乏しい。供給行為と明示の特許許諾の区別が利用判断を変える事例はあるか |
| [UPL 1.0](https://opensource.org/license/upl-1.0) | 著作権と一定の特許を扱い、著作権表示と許諾表示またはUPLへの参照を求める | UPLの特許範囲と表示条件で解決できない具体的な配布形態はどれか。ACD §2.3の対象と制限を同じ事例に適用すると差は出るか |

三例だけで他の全ライセンスに代替手段がないとはいえない。匿名化した配布物、対応する権利者とその権限、実際に困った条件、既存の選択肢を使えなかった理由を記録する。結果が同じ場合はその反例も保存し、新規性の主張を狭める。ACDの特許許諾を「全特許について無条件」と説明しない。§1.7、§2.3、§2.5、§6.1に戻って対象を確かめる。

### リポジトリに取り込む場合

基準は [main の比較コミット](https://github.com/yutapr0117-design/portfolio/commit/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d)。この時点でリポジトリに適用中なのは1.6、提出対象は1.4、1.7は未適用・未提出の草案。今回のパッチは比較用で、これらの指定、凍結版、審査結果は変更しない。

- [草案](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-DRAFT.txt)の対象箇所だけを変える。採用案を決めた後で、[変更記録](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-CHANGELIST.md#L12)に従って1.4からの最終差、1.6からの変更別語数、1.0からの全体差をそれぞれ見直す。
- 対象は `CHANGES-ACD-1.7.txt`、`CHANGES-ACD-1.7-FROM-1.6.txt`、`CHANGES-ACD-1.7-FROM-1.0.txt`。現行の「効果に変化なし」欄にある条も、方向別の記載が必要にならないかを再判定する。未検証のまま同じ効果と記載しない。
- [逐条表](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md)、[既知の限界](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7.known-limits.md)、台帳と参照先、[5,644語の上限](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-CHANGELIST.md#L69-L71)を照合し、採用時点のCIを回す。既知の限界へのリンクは周辺の反例も含み、すべてを解消するという意味ではない。
- [固定と審査の規則](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-GATE.md#L13-L18)では固定開始が2026年12月27日（UTC）。本文など固定対象を変更すると再固定し、7日を数え直す。ZIPを読むだけでは状態は変わらない。今回の検討資料を独立審査の入力に追加しない。
- [OSIの申請手続](https://opensource.org/licenses/review-process)上の提出主体、既存ライセンスとの比較、実際の法務レビューの有無は別に説明する。AIの作成名義は法律家の確認や自然人による申請を代替しない。本資料に承認率の推計や承認済みとの表示は含めない。

[変更記録の議題179](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/ACD-1.7-CHANGELIST.md#L79) は、AI起草に関する行動規範改定の可能性にも触れている。これはリポジトリに記録された懸念であり、現に一律禁止されているとの判断には用いていない。提出を検討する時点で適用される規則を再確認し、作成経緯と実際に人が判断した範囲を正確に示す。

## 推奨16案の読み合わせ

最初に §2.7、§2.4、§4.2 を一緒に読む。3条の統合差分は本文に23語を加える。残りの13条も含めた16条の統合差分を試すときは元の草案に戻す。

### 最初に通す事例

ある開発者が改変したソフトをミラーへ渡した。元の権利者が行った放棄の効力は分からない。仲介会社は自社の再許諾を終えた。さらにミラーの利用者は追加の保証を提案していた。利用者が画面のない機器で元の条件に基づき配布を続けられるかを検討する。

1. §2.7 で、放棄が無効だと判定されるまで許諾を行使できないという前提を置いていないか見る。
2. §2.4 で、仲介会社の再許諾と献呈者から受ける直接許諾を分ける。別会社のサービス契約は範囲外に置く。
3. §4.2 で、反対提案、法が要求する承諾、画面操作の三点を区別する。利用者が知らないうちに契約が成立したと断定しない。
4. 対照として第三者所有の素材を足す。§6.1の例外を個別に確認し、上の三条だけで第三者の許諾を取り付けたことにしない。

**採否の目安**　現行と改稿案を別々に読み、答えと根拠条文を記録する。誤読が減り、新たな義務や無根拠な権利の拡張が生じない案を残す。効果を変える選択は別に記録する。この読み合わせは草案の編集作業で、リポジトリが定める独立審査の代用にはしない。

### §2.7　権利放棄と許諾の独立性

REWRITE17-0026 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +14 語

許諾を放棄失敗時の予備手段と誤読しにくい。 放棄に失敗した場合だけ許諾が生じるという読みが実際に起きるなら採る。現行の “in its own right” だけで区別できるなら現行を維持する。

#### 基本文に加える英文

> No grant depends on a finding that surrender failed.

#### 改稿後の段落

> Independence. Each surrender, grant, permission, waiver, consent, authorisation, withdrawal, disclaimer, limitation and covenant in this Dedication operates independently and cumulatively. No grant depends on a finding that surrender failed. In each jurisdiction, each of the measures listed above applies to the fullest extent permitted there, whether or not any other is effective. You need not determine which measures are effective where. None depends on the outcome of that inquiry.

**確認**　§2.2の許諾を単独でたどれるか。放棄の有効性に関する判決や先行手続を要求したら再稿。

**残る論点**　放棄の成否に左右されないことを明記しても、消滅済みの権利は復活しない。 1.4からの比較箇所は [No change in effect](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L596-L607)。

### §2.4　直接許諾の起点と持続

REWRITE17-0502 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +5 語

中間の再許諾と直接の権限が混ざる例を明示する。 仲介者が発行した再許諾の終了を直ちに直接許諾の終了と読まない。後発権利の遡及や無権限の素材について積極的な保証を足さない。

#### 基本文に加える英文

> Ending an intermediary's sublicence does not itself end this direct grant.

#### 改稿後の段落

> Terms of the licences. Each licence granted in Section 2.2 or 2.3 is worldwide, royalty-free, non-exclusive, sublicensable and transferable. Each licence is irrevocable for the full term of each Covered Right or Patent Claim it reaches, including extensions, restorations and revivals. Non-use causes no lapse. From the moment the Dedicator applies this Dedication, each person holds both licences directly from the Dedicator, regardless of who supplies Covered Material and without prior receipt or action by that person. Ending an intermediary's sublicence does not itself end this direct grant.

**確認**　顧客に対する直接許諾の起点を、仲介会社との契約日やファイル取得日と分けて説明できるか。

**残る論点**　後発の権利を過去にさかのぼって必ず行使できるとの断定は避ける。 1.4からの比較箇所は [1.7-20](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L202)。

### §4.2　承諾と反対提案

REWRITE17-0131 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +4 語

承諾のために特定の画面を要求する読みを抑える。 申込みの存続、法律上必要な承諾、単なる受領を分ける。クリックの不要性を明示しても、承諾が法的に必要となる場面のほうまで消していないかを試す。

#### 基本文に加える英文

> This Dedication requires no particular interface for acceptance.

#### 改稿後の段落

> In particular, You need not know of or accept this Dedication, give attribution, reproduce notices, state changes, disclose source, license anything on any terms or inform anyone of anything. To the extent the law requires acceptance for a licence, consent, waiver or covenant here to arise or bind, this Dedication is an irrevocable offer to everyone. The Dedicator waives notice of acceptance. An act permitted by this Dedication may constitute acceptance. This Dedication requires no particular interface for acceptance. The offer also binds and is made on behalf of everyone named in Section 7.2. It survives any transfer or the Dedicator's death or dissolution. It remains open for the full term of each right concerned, including any right underlying a claim it concerns. Proposing different terms does not end the offer. This Dedication limits no permission by field of endeavour, jurisdiction, purpose, scale or the identity of any person, group or technology.

**確認**　保証の提案後にも申込みが残る文と、現地法が承諾を求める場合の行為の文を別々に指せるか。

**残る論点**　申込みを存続させたいという意思と、その法域で実際に存続するかは別に残る。 1.4からの比較箇所は [1.7-30](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L314)。

### §7.1　後日の変更と既存の写し

REWRITE17-0262 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +35 語

公開元が停止した後の実務で、許諾の存続と再取得を分ける。 公開元が消えた場合を例にする。私的に流出した写しの扱いに踏み込むなら§5.2も併読し、今回の案だけで決着したとは扱わない。

#### 基本文に加える英文

> Withdrawing the Work from distribution does not end an existing permission.

> This protection does not require continued supply of a copy.

#### 改稿後の段落

> The Dedicator makes this Dedication irrevocably and intends others to rely on it. Under this Dedication, no further term or restriction, silence, delay or non-enforcement by the Dedicator narrows what this Dedication gives for any copy of the Work made available. Withdrawing the Work from distribution does not end an existing permission. For this purpose, the Work includes each separable part as Section 1.2 provides. This protection does not require continued supply of a copy.

**確認**　旧版の写しを受け取った人に対して、原配布元の停止だけで許諾を失わせていないか。

**残る論点**　新しい部分への自動適用や、未公開物を引き渡す義務を作らない。 1.4からの比較箇所は [1.7-46](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L425)。

### §9.2　無効部分をどこまで直すか

REWRITE17-0377 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +19 語

別地域の受領者へ切離しが波及しないことを明示する。 特定の国で補正された文が他国へ広がるとの誤読を確認する。裁判所の裁量に踏み込みすぎるなら末尾の一文を省く。

#### 基本文に加える英文

> The original provision continues elsewhere to the extent valid there.

#### 改稿後の段落

> If a Section or a part capable of standing alone is held invalid or unenforceable in a jurisdiction, the following rules apply there. Where lawful, the affected provision is reformed only as far as necessary for validity and enforceability while preserving its purpose. Reformation narrows Your permissions only as that jurisdiction requires. If the provision cannot be reformed, it is severed only in that jurisdiction. The remainder stays fully effective everywhere. The original provision continues elsewhere to the extent valid there.

**確認**　Aで独立して扱える単位、最小限の修正、修正不能な場合の切離しを順に確認できるか。

**残る論点**　法が許す範囲を越えて裁判所や仲裁人に結果を指図できない。 1.4からの比較箇所は [No change in effect](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L596-L607)。

### §1.3　委任と自動公開の帰属

REWRITE17-0651 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +9 語

技術的に公開できる事実を法的権限の証拠と取り違えない。 自動公開の権限という用語が運用担当者を献呈者と扱う誤解を防ぐかを調べる。§10.4の寄与のみなし適用が独立して働くことも残す。

#### 基本文に加える英文

> Technical ability to publish does not by itself confer that authority.

#### 改稿後の段落

> "Dedicator" means each person who applies this Dedication to the Work, either directly or by an act done with that person's authority. Technical ability to publish does not by itself confer that authority. For each Dedicator, the Work consists of the material to which that person applied this Dedication. This Dedication operates separately for each Dedicator. Failure of one Dedicator's act does not affect another's. Neither succession to a Dedicator nor inclusion in Section 7.2 makes anyone a Dedicator. Section 7.2 determines how those persons are bound.

**確認**　AとBの各権限を一件ずつ確認し、無権限の行為だけで他の有効な適用まで失わせないか。

**残る論点**　実際の代理権の成立は条文だけで確定できない。投稿者の署名とも区別する。 1.4からの比較箇所は [1.7-2](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L44)、[1.7-3](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L52)。

### §1.6　後から生じる権利と定義の残存

REWRITE17-0753 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +13 語

法律上の帰結まで断定する読みを抑える。 後の譲受人に対抗できるかを定義で決めず、§7.2へ戻す。§2.1の放棄や§2.2の許諾が当初どこまで及ぶかとは区別する。

#### 基本文に加える英文

> That classification alone does not decide whether Section 7.2 binds a new holder.

#### 改稿後の段落

> "Covered Rights" are all rights in the Work that the Dedicator holds now or later anywhere, whether known or unknown and whether or not already in existence. Covered Rights include copyright, rights in performances, recordings and broadcasts, sui generis database rights, rights against unfair extraction and any similar right. They exclude patent rights, Moral Rights, rights in trademarks and names, and data protection, privacy, publicity and personality rights. A right within this definition at application or at any later time remains a Covered Right after the Dedicator ceases to hold it. That classification alone does not decide whether Section 7.2 binds a new holder.

**確認**　取得の前後で定義に入るかを確認し、譲渡後も定義に残る旨と§7.2の拘束範囲を区別できるか。

**残る論点**　定義上残ることは第三者への対抗力や再許諾の存続の保証にはならない。 1.4からの比較箇所は [1.7-6](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L68)。

### §3.2　人の編集と自動生成の混在

REWRITE17-0881 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +17 語

編集履歴を保存していない利用者にも同じ権限が届くようにする。 生成記録のないコードで試す。自動生成物であることの調査不要と、権利不在の保証や第三者由来部分の調査とは区別する。

#### 基本文に加える英文

> This Dedication does not require You to obtain or preserve generation logs.

#### 改稿後の段落

> For any part of the Work generated by an automated system, the Dedicator neither represents that rights subsist in that part nor asserts any rights in it, regardless of human direction, review or editing. You need not identify the parts generated in this way. No permission here depends on which parts are so generated. This Dedication does not require You to obtain or preserve generation logs. Every right within the scope of this Dedication is covered whether its existence is recognised now or later.

**確認**　生成部分を復元しなくても権限を説明でき、権利が後に認められたときも本来の対象範囲を使えるか。

**残る論点**　権利が存在しないという断定は避ける。人が加えた部分の境界と他者の権利は別に残る。 1.4からの比較箇所は [1.7-26](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L288)、[1.7-27](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L293)。

### §6.1　供給行為と黙示の特許許諾

REWRITE17-1006 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +0 語

供給行為の効果を保留したまま、法が何かを認めたとの誤読を減らす。 機器を供給した場合の法的効果を文書が作り出すと誤読されるなら採る。§2.3の特許許諾要件そのものを緩めない。

#### 基本文に加える英文

> This Section does not decide whether any such licence arises.

#### 改稿後の段落

> No patent licence beyond the express grant is implied by this Dedication. This Dedication preserves exhaustion, statutory exceptions and statutory limitations on rights. It excludes no licence implied by law from the Dedicator's own supply of the Work or anything else. This Section does not decide whether any such licence arises. Except as Sections 2.3, 2.5(d) and 7.2 provide, this Dedication leaves rights held by others unaffected. It gives no assurance that the Work is free of them.

**確認**　文書上の明示許諾と、実際の供給に外部の法が与えるかもしれない効果を分けて説明できるか。

**残る論点**　黙示許諾が存在するとも特許権が消尽するとも保証しない。 1.4からの比較箇所は [1.7-42](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L401)、[1.7-43](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L405)。

### §6.4　個人データの許可と請求放棄の違い

REWRITE17-1131 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +15 語

個人情報の写しを持つ事実と代理の権限を区別する。 他人の声を収めた媒体を適法に保有する人でも、他の人の同意を与える権限を当然に持たないと読めること。データ処理の許否自体は確定させない。

#### 基本文に加える英文

> Possessing a copy alone does not establish authority to speak for the person concerned.

#### 改稿後の段落

> This Dedication grants no permission under data protection law or under rights of privacy, publicity or personality. Status as Dedicator does not by itself confer authority to give any permission required by that law for another person's personal data, likeness, voice or performance in the Work. Possessing a copy alone does not establish authority to speak for the person concerned. Section 2.5(d) is a covenant against assertion. It grants none of those permissions.

**確認**　§2.5(d)で対象となる請求を指し、他方の話者の同意まで文書から推定していないか。

**残る論点**　受領者が従うべき外部の規律まで条文で確定させない。 1.4からの比較箇所は [1.7-45](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L418)。

### §7.3　倒産手続による自動停止の否定

REWRITE17-1252 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +22 語

清算中にも存続を意図しつつ法の優先を明示する。 清算の開始と管財人の行為を別の原因として読む。開始だけで効力が消えるとの理解を避け、外部法に基づく処分への抗弁を作らない。

#### 基本文に加える英文

> This Section does not displace mandatory law governing the proceeding.

#### 改稿後の段落

> Under this Dedication, no insolvency, dissolution or similar proceeding ends, narrows or suspends anything given here. An act of an officer in such a proceeding cannot end, narrow or suspend anything given here either. Both rules concern this Dedication alone. This Section does not displace mandatory law governing the proceeding.

**確認**　清算手続と担当者の行為を別に取り上げ、いずれにも本文上の自動停止を結び付けていないか。

**残る論点**　外部の否認権や裁判所の命令を消すとは主張しない。 1.4からの比較箇所は [No change in effect](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L596-L607)。

### §5.3　対価・方式による撤回主張

REWRITE17-1377 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +25 語

無効を争わない約束と有効性の保証を区別する。 対価と方式を各行、撤回と無効を各列として四つの組合せを点検する。保証と禁反言を同一視する人がいなければ短い案を優先する。

#### 基本文に加える英文

> Neither covenant warrants legal effectiveness.

#### 改稿後の段落

> The Dedicator covenants not to claim that this Dedication is revocable or ineffective for lack of consideration. The Dedicator also covenants not to claim that a missing formality makes this Dedication revocable or ineffective. To the fullest extent the law permits, the Dedicator is estopped from making any assertion covered by either covenant. Neither covenant warrants legal effectiveness.

**確認**　二つの理由のそれぞれについて撤回と無効の両方を扱い、禁反言には法による限界を残すか。

**残る論点**　主張を禁じる約束だけでは方式上の不備を当然には治癒しない。 1.4からの比較箇所は [No change in effect](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L596-L607)。

### §9.3　準拠法・裁判地と翻訳の優先順位

REWRITE17-1502 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +21 語

翻訳の利用可能性と規範文の優先順位を区別する。 英語版優先、裁判地未指定、準拠法未指定の三点を訳文で再現する。翻訳が改変文書に当たらないための§10.5(a)の二条件に注意する。

#### 基本文に加える英文

> This priority does not restrict distribution of translations that meet Section 10.5(a).

#### 改稿後の段落

> This Dedication chooses no governing law. This Dedication selects no forum. If a translation differs from this English text, this English text controls. This priority does not restrict distribution of translations that meet Section 10.5(a).

**確認**　英語が優先するという文だけで準拠法や裁判地を選ばず、翻訳の配布条件は§10.5(a)で確認できるか。

**残る論点**　翻訳しか受け取れない人の法的保護は、本文の優先規定だけで排除しない。 1.4からの比較箇所は [No change in effect](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L596-L607)。

### §10.3　献呈文書の再利用と管理者の権限

REWRITE17-1631 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +28 語

起草者と現在の管理者が異なる場合にも再利用への入口を保つ。 管理者が交代した想定で、素材への適用権限と新しい文書の発行権限を分ける。管理者不在のままの承継問題は別に残す。

#### 基本文に加える英文

> It likewise requires neither permission from nor notice to the Steward.

#### 改稿後の段落

> Anyone who holds or may hold rights of their own in material may apply this Dedication to that material. Applying this Dedication requires neither permission from nor notice to the authors of this text. It likewise requires neither permission from nor notice to the Steward. Sections 10.1, 10.2 and 10.4 govern how this Dedication is applied.

**確認**　起草者や管理者への手続と、対象素材に対する通知及び公開の手続を区別できるか。

**残る論点**　新たな素材に必要な通知の手続や文書そのものの改称規則を消さない。 1.4からの比較箇所は [No change in effect](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L596-L607)。

### §1.9　自動処理と処理結果の独立した利用

REWRITE17-1752 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +25 語

結果を渡す人と処理した人が別の場合を明記する。 学習に参加しない人による配布を明示する価値を確認する。§1.8の複製の除外と§2.3(b)の特徴の由来の判定を飛ばさない。

#### 基本文に加える英文

> A person distributing a Result need not have performed the processing.

#### 改稿後の段落

> "Computational Use" means any automated processing of the Work and the acts concerning a Result specified below. Processing includes reproduction, indexing, retrieval, analysis, and text and data mining. Examples include using the Work as input to train, fine-tune, evaluate, align, distil or otherwise develop a machine learning model. Computational Use also includes making, distributing or using a Result. A person distributing a Result need not have performed the processing.

**確認**　処理した主体と配布する主体が異なっても、定義のどこで結果の配布を扱うかを示せるか。

**残る論点**　定義に含めても、第三者の権利や特許の因果要件を取り除くことはできない。 1.4からの比較箇所は [No change in effect](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L596-L607)。

### §1.10　機械可読の信号と権利留保の定義

REWRITE17-1901 のIssue案　｜　PR案・新旧全文　｜　差分　｜　具体例を足す前の案　｜　現行比 +14 語

効力が確定するまで定義の適用を待つという誤読を避ける。 留保らしい表示と留保の法的な有効性を別に扱う。§3.1が第三者による留保まで無条件に撤回すると読まれたら再稿する。

#### 基本文に加える英文

> A measure can meet this definition even if it has no legal effect.

#### 改稿後の段落

> "Reservation" means any measure by which a rightsholder purports to withhold or opt out of permission for text and data mining or for developing a machine learning model. A measure can meet this definition even if it has no legal effect. Measures include acts, notices, metadata, protocol elements, signals and contractual terms. Reservations include those under Article 4(3) of Directive (EU) 2019/790 or under laws of similar effect.

**確認**　権利者が何を拒む意思を示すかを確認し、信号の形式だけで権利留保の有無を決めないか。

**残る論点**　誰の行為か、法的に有効か、§3.1が何を撤回できるかの三点を別に残す。 1.4からの比較箇所は [No change in effect](https://github.com/yutapr0117-design/portfolio/blob/e5237fa17c230d0e1ed5dc1f4bb3133ff5669c7d/LICENSES/CHANGES-ACD-1.7.txt#L596-L607)。
