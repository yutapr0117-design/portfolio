# MIX17A の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `c3b0c0e0d52988ed…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `MIX17-NNNN` で、同じ回の `MIX17B` と重なる。元の zip では、1 組が `MIX17-NNNN.issue.md`・`.pr.md`・`.patch` の 3 つの file で、分野の dir に分かれている。ここでは名の後ろの部分だけを file の名にした。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 重点20案　｜　ACD 1.7

Aは0001〜0006、Bは0007〜0020。番号は読む順を示す。英語は内部検討用の短文。2026-12-27に固定された草案・変更一覧・手続文・指示文は変更しない。固定版1.7-22の留保は0016の確認対象に取り込んだ。

### MIX17-0001　項目14を「分岐なし」と「分岐あり」の両方で数えている

包括通知の下で一ファイルだけがACDを否定する。既知の問題25行目は14を分岐なしの列に含め、直後に同じ項目の分岐を記す。56行目も残り全部を単一の読みと扱う。

一覧の分類から14を外し、17件の横断検討と、項目14で行った個別検討を分ける。

> The added-term case in item 14 is distinct from a bare exclusion. The latter is discussed in that item, outside the seventeen comparisons above.

**反対の読み・限界**　17件を検討した記録は維持する。単に数字を18へ置換すると同じ手順で追加審査したという誤記になる。

**受入条件**　14の両事例を追い、分岐なしの列から14が消え、17件という既存の集計と個別検討が両立する。

[既知の問題 L25](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L25) ・ [既知の問題 L56](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L56) ・ [既知の問題 L125](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L125) ・ [草案 §10.2 L567–576](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L567-L576)

PR案 ・ 差分 ・ 説明文の修正候補

### MIX17-0002　Result以外の派生製品を§9.1の外と断定しない

モデル以外でも派生物ならCovered Materialになり得る。項目26の読み方がResultとそれ以外の製品だけに二分し、派生製品の枝を落とす。

判定の中間に派生性を入れ、出力でないという理由だけで解釈規則を外さない。

> For other products, first ask whether the product is derived from the Work. Section 9.1 can also matter on that route, subject to its own exceptions.

**反対の読み・限界**　物理製品が派生物かは別の未決点。製品全体への特許許諾を増やす修正ではない。

**受入条件**　派生すると仮定した製品、独立製品、派生性不明の三つを試し、第三の結果を保留できる。

[既知の問題 L23](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L23) ・ [既知の問題 L146](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L146) ・ [草案 §1.13 L147–148](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L147-L148) ・ [草案 §9.1 L511–517](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L511-L517)

PR案 ・ 差分 ・ 説明文の修正候補

### MIX17-0003　告知を見る人と適用する本人を分ける

会社の授権で従業員が投稿する。従業員にだけ事前表示しても§10.4は会社にも届き得る。項目25の「誰も告知なしで献呈しない」は本人にまで表示したように読める。

告知の対象を送信者に限定して書き、本人への効果は代理の事実で確かめる。

> The notice must be shown to the submitter. A different person who authorised the submission may also become a Dedicator under Section 10.4 without having seen that screen.

**反対の読み・限界**　本人が授権していなければ会社には及ばない。代理人に知らせる法的効果の判断は留保する。

**受入条件**　従業員に同じ画面を示したまま会社の授権だけを変え、会社の結論だけが動く。

[既知の問題 L145](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L145) ・ [草案 §1.11 L125–128](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L125-L128) ・ [草案 §10.4 L584–595](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L584-L595) ・ [1.4比較 L577–587](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L577-L587)

PR案 ・ 差分 ・ 説明文の修正候補

### MIX17-0004　情報除去の説明から貼付者・目的・提供済みの条件が落ちる

配布前のコピーに第三者が付けた権利者情報を例にすると、項目冒頭の要約だけで誰でも除去できると誤読し得る。

許しの対象の列を残し、添付者・コピーの提供・目的の三点を一文に戻す。

> The permission concerns information attached by or for the Dedicator to a copy made available, for a use the Dedication permits or purports to permit.

**反対の読み・限界**　情報の種類だけを説明した短縮とも読める。権限のない第三者が貼付した表示まで許すと読める費用を比較する。

**受入条件**　同じ著作者名の表示で、貼付した者だけを第三者へ変える。§5.2の許しと別の法的根拠を分離できる。

[既知の問題 L84](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L84) ・ [草案 §5.2 L333–345](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L333-L345) ・ [1.4比較 L348–357](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L348-L357)

PR案 ・ 差分 ・ 説明文の修正候補

### MIX17-0005　条件付き再許諾の二読を変更1.7-16に接続する

上流が献呈者にだけ、表示を条件に再許諾を許した。変更一覧の上限説明だけでは、条件付きで届くかゼロかで受領者の答えが変わる事実が見えない。

内部メモに上限の説明と分岐を並べ、直接許諾が別にある事例と分ける。

> If only the Dedicator is licensed and sublicensing requires a notice, it is unsettled whether the recipient gets a conditional licence or none for that part.

**反対の読み・限界**　直接の上流許諾があれば実務差は縮む。本文による許諾を一律に無条件と表現しない。

**受入条件**　直接許諾あり・献呈者のみ・再許諾禁止の三列で、中央だけを未決とし、上流条件をACD自身の義務と表示しない。

[1.4比較 L152–159](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L152-L159) ・ [既知の問題 L135](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L135) ・ [草案 §2.2 L174–178](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L174-L178) ・ [草案 §4.2 L300–304](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L300-L304) ・ [草案 §6.1 L401–403](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L401-L403) ・ [1.4 §2.7 L184–188](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.4.txt#L184-L188)

### MIX17-0006　変更1.7-28が接続詞の読みを確定させている

単に対象権を譲り受けただけの者は献呈者ではない。§4.1の例外が並列か献呈者への限定句かで、§7.2との整合が変わる。

一覧と対照するメモで、例外の並列は採用した読みであることを明示する。

> We read the reference to Section 7.2 as a separate exception. If it qualifies only the Dedicator’s capacity, the position of a later owner under Section 4.1 is less clear.

**反対の読み・限界**　受領者一般に新条件が生まれるとは言えない。§7.2で拘束される者の範囲だけを再判定する。

**受入条件**　献呈者、単純受領者、後の権利者の三者を置き、争点を譲受人の行だけで再現する。

[1.4比較 L301–306](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L301-L306) ・ [既知の問題 L129](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L129) ・ [草案 §4.1 L294–298](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [草案 §7.2 L433–444](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L433-L444) ・ [1.4 §10.1 L471–473](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.4.txt#L471-L473)

### MIX17-0007　変更1.7-18の寄与限定を素材別か人別かで試す

ある会社がAを寄与し、その後に独立のBを通常通知で公開した。Aの組合せ相手の範囲がBによって広がる読みがある。

初回収録を検討するメモに適用単位の留保を加える。

> It is unclear whether a separate notice for different material by the same person removes this limit for an earlier Contribution.

**反対の読み・限界**　同じAそのものを通常通知でも公開した場合と区別する。素材別に固定すると現在の広い読みを失う可能性がある。

**受入条件**　Aだけ、Aに通常通知を追加、無関係のBに通常通知を追加の三記録を比較し、最後に二読を残す。

[1.4比較 L181–188](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L181-L188) ・ [草案 §1.3 L64–66](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L64-L66) ・ [草案 §2.3 L200–205](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L200-L205) ・ [既知の問題 L147](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L147)

### MIX17-0008　後の権利者に支払例外も付いて行くかを明記する

買手が取得後にコピーそのものを有償提供する。§7.2で約束を承継しても§5.4(c)の主語は献呈者なので例外の引継ぎが決まらない。

変更1.7-31の説明で有償の媒体と利用許可への課金を分け、未決の範囲を示す。

> Whether the exception for an agreed copy price follows a later owner is open. A fee for permission to use the Work is outside that exception in either case.

**反対の読み・限界**　買手が別途適用すればその立場での検討が要る。一般再配布者に同じ拘束を作らない。

**受入条件**　元の献呈者、単なる再配布者、譲受人を並べて、コピー対価の問いだけを譲受人で未決とする。

[草案 §1.3 L67–68](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L67-L68) ・ [草案 §5.4 L364–366](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L364-L366) ・ [草案 §5.5 L377–380](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L377-L380) ・ [草案 §7.2 L433–444](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L433-L444) ・ [1.4比較 L322–327](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L322-L327) ・ [既知の問題 L148](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L148)

### MIX17-0009　毎秒の取得量と事実上の提供拒否を分ける

取得に千年を要する配信がソースの唯一の窓口なら、速度だけという字面と実際の入手可能性がずれる。

書かれた速度条項、設定だけの制御、取得後の用途制限を分けて1.7-39との対照メモに記す。

> The text sets no numerical floor. A near-refusal and a server setting without a contractual term raise distinct questions. Neither changes rights in a copy already obtained.

**反対の読み・限界**　可用性の保証をライセンスに新設しない。別の現実的なソース経路があれば配布実態の評価は異なる。

**受入条件**　同じ条項で利用可能な別ミラーだけを変化させ、許諾範囲と配布実態の記録が別々に動く。

[1.4比較 L375–382](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L375-L382) ・ [既知の問題 L149](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L149) ・ [草案 §5.5 L377–385](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L377-L385) ・ [草案 §8.1 L488–489](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L488-L489)

### MIX17-0010　持分が外部者に移る仮説と移転否定の一文を整合させる

1.6比較は持分が外部者に移ると言い切るが、§2.1は献呈による権利移転を否定する。外部法の効果と意思表示の効果を区別しないと衝突して読める。

比較文の帰属先を仮定法に限定して記述する。

> If applicable law itself reallocates the share to a non-co-owner on surrender, the exception would not prevent that result. The instrument itself transfers no rights.

**反対の読み・限界**　該当する法域が見つかったと読ませない。全共同保有者が揃うまでの例外は保持する。

**受入条件**　帰属移動なし、共同保有者へ、仮想の外部者への三分岐とし、実在法の断言を含めない。

[1.6比較 L61–79](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt#L61-L79) ・ [草案 §2.1 L152–163](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L152-L163) ・ [既知の問題 L141](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L141) ・ [1.6 §2.1 L148–152](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.6.txt#L148-L152)

### MIX17-0011　初回提供と同時の通知を期限内の例として残す

守秘付きで送信した後、収録版が独立の一人に初めて届く瞬間に限定通知を付す。until だけでは同時を外す実装があり得る。

変更1.7-61の期限を明確にし、全面拒否の時点とは分ける。

> For this narrower notice the deadline includes the first qualifying release with the contribution included. The separate opt-out under Section 10.4 is made at submission.

**反対の読み・限界**　初回の社内受領が代理人によるものなら提供時点とは限らない。§7.5の遡及基準は動かさない。

**受入条件**　送信時、初回提供の直前、同時、直後を並べ、同時だけの取りこぼしと全面拒否の誤延長を検出する。

[草案 §10.2 L568–570](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L568-L570) ・ [草案 §10.4 L588–600](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L588-L600) ・ [1.4比較 L564–576](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L564-L576) ・ [1.6比較 L22–32](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt#L22-L32) ・ [1.6 §10.2 L566–569](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.6.txt#L566-L569) ・ [既知の問題 L139](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L139)

### MIX17-0012　§8.2(c)の列挙を単なる約束違反全般に広げない

管理団体を識別しない不履行と権利主張を同じ§2.5違反として、賠償制限の外に置く誤りが起き得る。

1.7-55の検討メモに、違反態様の限定と履行命令を分ける負例を加える。

> A failure to identify material alone is distinct from asserting a claim. The separate rule for performance orders still applies.

**反対の読み・限界**　故意や法による例外を消さない。制限から外れたとの判断は賠償成立の判断ではない。

**受入条件**　識別漏れだけ、禁止された請求、識別の履行命令の三つで別々の根拠を示せる。

[草案 §2.5 L228–232](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L228-L232) ・ [草案 §8.2 L501–507](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L501-L507) ・ [草案 §10.4 L602–608](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L602-L608) ・ [1.4比較 L499–510](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L499-L510) ・ [既知の問題 L85](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L85) ・ [1.4 §14.2 L594–599](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.4.txt#L594-L599)

### MIX17-0013　再符号化の変更を「効果なし」の中に埋めない

1.4は機械可読の形式を指定した。1.7ではその形容が消え、変更一覧も括弧で認める。Workへの効果と文書配布への効果は別の問いになる。

見出しの射程をWorkについてと明示し、文書だけに関わる留保を独立に示す。

> The Work is unaffected. For the document, Section 10.5(b) retains identification and unchanged words but omits the former machine-readable-form qualifier.

**反対の読み・限界**　再符号化は常に機械可読との反論があるため、実例なしに実質拡張と断定しない。

**受入条件**　語句を変えた変換と語を保った表示済み変換で結論を分け、どちらにもソフト本体の条件を付けない。

[1.4 §16.4 L669–689](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.4.txt#L669-L689) ・ [草案 §10.5 L614–630](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L614-L630) ・ [草案 §10.7 L636–639](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L636-L639) ・ [1.4比較 L601–607](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L601-L607)

### MIX17-0014　§10.7末文の許諾者を比較表でも追えるようにする

1.4の§16.6には文書と作品の分離がある。1.7の§10.7は§6.1との関係と許しを与える主体も名指す。変更なしの対照欄ではその追加が見えない。

著者とStewardを分け、許しの出所の明文化を非効果変更の補記として記録する。

> Section 10.7 attributes the permissions in Sections 10.3 and 10.5 to the authors of the text and addresses Section 6.1. Succession to the Steward role is a separate question.

**反対の読み・限界**　明文化のみの可能性を維持する。著者の同定や後任の権利まで解決済みとしない。

**受入条件**　役割だけが移った例を置き、既存の文書改変許諾者と新版の発行資格を取り違えない。

[1.4 §16.6 L696–698](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.4.txt#L696-L698) ・ [草案 §6.1 L401–403](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L401-L403) ・ [草案 §10.7 L636–639](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L636-L639) ・ [1.4比較 L405–410](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L405-L410) ・ [1.4比較 L607](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L607) ・ [既知の問題 L131](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L131)

### MIX17-0015　特許の必要性を学習データと学習手法で切り分ける

1.4用の比較で特徴が作品に由来するとだけ書くと、データセットに由来しない学習方法まで1.7が明示許諾するように見える。

1.7用の内部比較に、許諾が実際に働く例と外れる例を並べる。

> Assume control of the claim. A feature taught by the Work can satisfy Section 2.3(b). An unrelated training technique does not qualify merely because the dataset was processed.

**反対の読み・限界**　別の経路が届く可能性は残る。既存ライセンスが学習を禁止すると推論しない。

**受入条件**　同じ入力・同じ権利者で侵害特徴の由来だけを変え、許諾根拠の有無を記録する。

[草案 §2.3 L180–198](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L180-L198) ・ [1.4 §8.4 L411–425](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.4.txt#L411-L425) ・ [1.4比較 L168–201](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L168-L201) ・ [既知の問題 L115](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L115) ・ [審査案内 L50–67](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/REVIEWERS.md#L50-L67)

### MIX17-0016　権利を行使できるだけの請求項を許諾済みと表示しない

所有なし、許諾権限なし、行使可能というケースは§2.5(b)で初めて現れる。さらに献呈者の別製品だと§5.6の列との競合がある。

固定版の1.7-22には§5.6の留保が入った。再度同じ説明を足さず、許諾、不行使、別製品の三欄でこの留保が残るか試す。

> Enforcement power alone does not establish a patent licence. Check the covenant separately and flag the Section 5.6 issue for other material supplied by the Dedicator.

**反対の読み・限界**　契約上強制された援助は別の例外である。本人が実際に訴えることまで同じ例外に含めない。

**受入条件**　作品そのもの、受領者の出力、献呈者が提供する別製品を入れ替え、最後だけで項目26の留保を出す。

[草案 §1.7 L90–100](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [草案 §2.3 L183–186](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L183-L186) ・ [草案 §2.5 L234–245](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L234-L245) ・ [1.4比較 L168–174](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L168-L174) ・ [1.4比較 L240–264](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L240-L264) ・ [既知の問題 L146](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L146) ・ [草案 §5.6 L385–388](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L385-L388)

### MIX17-0017　翻案と呼ばれない派生物で同条件配布を検査する

派生物を作る例示はあるが、配布リストにはadaptationだけがある。これを閉じた列と読むと元の条件で配れるかに疑問が出る。

§2.2冒頭の一般許諾、§1.12の例示、§4.3の選択を順に辿るテストを置く。

> Test distribution under the original terms of a derivative that a reader would not call an adaptation. Identify the grant relied on before consulting the examples.

**反対の読み・限界**　別作者の追加部分の権利を元の献呈者が許諾するわけではない。元の範囲と自己の追加分を分ける。

**受入条件**　派生物、単なる集成、改変済みバイナリの各例で元の部分への許諾根拠と追加部分の出所を区別する。

[既知の問題 L113](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L113) ・ [草案 §2.2 L165–172](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L165-L172) ・ [草案 §1.12 L140–141](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L140-L141) ・ [草案 §4.3 L314–318](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [1.4 §4.2 L226–232](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.4.txt#L226-L232)

### MIX17-0018　一経路の表示確認を全投稿への証拠にしない

Web経由で表示に成功しても、通知なしのメールから来た修正を収録すれば非寄与分の識別が残る。

経路、版、提示日時、告知の二要素、授権、収録範囲を一記録にする。実際の採用数と区別する。

> Record what the submitter was shown, where and when. Track included material that failed this route even if another submission path passed.

**反対の読み・限界**　表示がなかったことを、他の経路からも権利が来ないとの断定に広げない。個人名の公開は不要。

**受入条件**　画面経由の成功とメール経由の失敗を同じ配布版に並べ、失敗側だけを追加確認へ送る。

[草案 §1.11 L121–135](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L121-L135) ・ [草案 §10.1 L543–547](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L543-L547) ・ [草案 §10.4 L600–612](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L600-L612) ・ [既知の問題 L145](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L145) ・ [1.4比較 L99–109](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L99-L109) ・ [1.4比較 L588–594](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/CHANGES-ACD-1.7.txt#L588-L594)

### MIX17-0019　既存許諾との差を反証できる一問にする

無表示、出力に関わる明文の特許範囲、献呈者による許諾終了の不在を、別々の既存許諾から一つずつ借りると比較が崩れる。

同じ事実、同じ受領者、同じ一つの承認済み文書で三つを同時に満たせるかを記録する。

> Withdraw the gap claim for this use case if one existing approved instrument supplies the same permissions on these facts with no additional recipient condition.

**反対の読み・限界**　明示規定の欠如から黙示の許諾もないとは言えない。比較対象五本は全承認文書を網羅しない。

**受入条件**　0BSD・MIT-0・UnlicenseとUPL・Blue Oakを同じ軸で比較し、特許の不要なケースでは既存手段を残す。

[審査案内 L50–67](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/REVIEWERS.md#L50-L67) ・ [草案 §2.3 L180–198](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L180-L198) ・ [草案 §2.4 L207–214](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [草案 §4.1 L294–302](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L294-L302)

### MIX17-0020　独立した法的確認へ渡す事実を一枚に限定する

実際の条件付き再許諾で結論が割れるとき、比較案を何件数えても法的な確認は完了しない。社内の一回限りの読解手続にも入力制限がある。

上流条項と仮定、直接の許諾の有無、二つの読み、結果が変わる行為、未確認の日付欄に絞る。

> Can a recipient redistribute this component, and on what terms, if only the Dedicator was licensed and the upstream grant requires retention of a notice? Record authority and assumptions for the answer.

**反対の読み・限界**　具体的な法域と契約を得るまで一般的な結論にしない。独立の読解手続に本資料を入れない。

**受入条件**　未回答を維持した状態でも提出済み、弁護士確認済み、手続合格のどれも自動的に立たない。

[草案 §2.2 L174–178](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L174-L178) ・ [草案 §2.4 L211–214](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L211-L214) ・ [草案 §4.2 L300–304](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L300-L304) ・ [既知の問題 L135](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md#L135) ・ [審査案内 L68–70](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/REVIEWERS.md#L68-L70) ・ [内部手続 L15–17](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-GATE.md#L15-L17) ・ [内部手続 L56–60](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-GATE.md#L56-L60)

## 審査で先に確認する三点

以下は草案で試す読み方である。外部への提出文、法律家の意見、OSIの判断ではない。比較基準は[OSIの審査手続](https://opensource.org/licenses/review-process)と[Open Source Definition](https://opensource.org/osd)。草案と提出対象の版を分けた根拠は[リポジトリの案内](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/REVIEWERS.md#L42-L69)と[ACD 1.7草案の前書き](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)にある。

### 1　同じ事実で配布の可否が割れるか

最初に重点案0005を読む。上流の権利者Uは献呈者Dだけに許諾し、表示付きの再許諾を許す。受領者RはUから直接許諾を得ていない。Rが変更版を渡したいとき、§2.2で表示条件付きの権利が来るのか、そもそもこの経路で権利が来ないのか。ここで「ACD自体は表示を求めない」とだけ答えてもRは判断できない。

| 最小の事実変更 | 何を判定するか | 安易に言えないこと |
| --- | --- | --- |
| UがRにも直接許諾 | その許諾を独立に追う | Uの表示条件が消える |
| UがDだけに表示付き再許諾を許す | 条件付きと不許諾の分岐を残す | §9.1が実在しない再許諾権限を足す |
| UがDの再許諾を明示禁止 | この経路の限界を明記する | Dが持つ別の部品の権利も消える |

**判断材料**　比較0617と確認依頼の論点0020。上流契約、対象の権利、準拠する法、当事者、許諾日時、再配布時の表示を揃える。回答・回答者・確認日は未取得。文書の説明を直しても本文の曖昧さ自体が消えるとは限らない。

### 2　既存の承認済みライセンスで足りるか

ソフトウェアに関する一つの仮定を固定する。特許を支配する提供者の作品がある特徴を教える。受領者はその特徴が現れるモデルを作り、再配布する。受領者に通知の引継ぎを課さず、当の特徴に対する明示の許諾が及び、提供者が文書に基づいてその許諾を終了できない、という組合せを比較する。第三者の特許はこの仮定に含めない。

| 比較対象と一次資料 | そのまま有力な場面 | 上の仮定で別途確かめる点 |
| --- | --- | --- |
| [0BSD](https://opensource.org/license/0bsd) | 表示条件を付けずソフトの利用・変更・頒布を許したい | 特許を明示する条項はない。黙示の許諾の有無はこの表で判断しない |
| [MIT-0](https://opensource.org/license/mit-0) | 短い本文で再許諾・販売を含めたい | ソフトの広い権限と出力に及ぶ明文の特許許諾を分ける |
| [Unlicense](https://opensource.org/license/unlicense) | 著作権の公有化を意図し、ソースとバイナリを扱う | 公有化の表明から特定の特許の処理まで推定しない |
| [UPL 1.0](https://opensource.org/license/upl-1.0) | 特定されたより大きいソフトやハードを含む構成での特許条項が要る | 対象の列挙、元のソフトのコピー等に対する通知、学習後の非複製出力を分ける |
| [Blue Oak 1.0.0](https://opensource.org/license/BlueOak-1.0.0) | ソフトに関する広い特許許諾が要り、規則の受諾と通知に対応できる | コピー受領者への通知と違反時の是正・終了、非複製出力への到達を分ける |
| [ACD 1.7 草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt#L180-L214) | §§2.3(b)・2.4・4.1で上記の組合せを意図する | 支配、侵害特徴、教示等の因果が要る。所有や処理だけでは足りず、献呈者や§7.2の者の約束も別に残る |

**反証条件**　一つの承認済み文書が同じ事実で同等の範囲を同じ条件で満たすなら、その用途を独自性の根拠から外す。比較は五本に限る。すべての承認済み文書の調査や既存文書による学習禁止を主張しない。実際の利用例を伴わない条文上の相違だけでは、新しい文書を必要とする理由は弱い。データと独立の訓練手法については0015を参照する。

### 3　利用者に説明した通りのことが実際にできるか

- 0154 で事前表示と送信後のメールを比較する。表示内容・場所・版・送信時点を記録し、必要な表示を欠いた投稿の扱いを追う。
- 0511 で守秘付き寄与の二つの期限を比較する。守秘解除だけで収録を推定しない。
- 1459 で取得可能な速度と事実上の拒否を比較する。改変に使うソースを手に入れられるかも実配布物で確認する。
- 1545 で買手の既存特許と取得した権利を分ける。承継の事実だけで買手の全特許が対象になるとは扱わない。

### 軸の凡例

OはOSD、NはOSIの新規ライセンス基準の掲載順に付けた内部用の記号。各案の記号は検討の入口であり、違反の認定や合格の印ではない。

| O | 確認する内容 | N | 確認する内容 |
| --- | --- | --- | --- |
| O1 | 有償を含む再配布 | N1 | 他の提供者がそのまま利用できるか |
| O2 | ソースとその取得手段 | N2 | 提供者への構造的な優遇 |
| O3 | 改変と同条件での派生物の配布 | N3 | 曖昧さが適用結果を変えるか |
| O4 | 原ソースの保全と変更版の扱い | N4 | 文法と構文の明確さ |
| O5 | 個人・集団の差別の有無 | N5 | 適用方法が変わってもOSDを満たせるか |
| O6 | 利用分野に対する制約 | N6 | 提出時点で履行可能か |
| O7 | 追加の契約なしで権利が届くか | N7 | 既存の文書で満たされない必要性 |
| O8 | 製品に依存しない許諾 | N8 | 完結した本文か |
| O9 | 同梱した他ソフトへの影響 | | |
| O10 | 技術への中立性 | | |

正式な審査に進む際は、人間の提出者が対象版を確認し、平文の完全な本文、OSDへの適合説明（特に3・5・6・9）、使用例、連絡先、識別子、既存文書との比較、法的レビューの実状等を確認する。AI作成の本資料を実採用例・法律家のレビュー・OSIへの提出と数えない。
