# FLIP17B の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-27）／元の zip の sha256: `8b39ff820e69fa62…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。元の文書の中の番号は `FLIP17-NNNN` で、もう 1 つの `FLIP17` と重なる。この置き場では `FLIP17B` と呼ぶ。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACD 1.7　先に読む24案

P0 は変更一覧と草案の読みが分かれるリスクを優先した8案。P1 は説明・反例・既存ライセンスとの比較に使う16案。N は OSI の新規ライセンス基準。英文案は引用枠で示す。枠内の英語はすべて新規の説明案。

### FLIP17-0001　特許侵害の請求と、契約で課す義務を同じ例外に数えてよいか

P0　｜　N3・N4・N5　｜　作成者　OpenAI Codex (ChatGPT)

D が範囲外の特許について直接訴える場合と、Work の受け手に別契約で不使用の義務を課す場合を比べる。旧 §5.1 に特許の例外はあるが、旧 §5.2(b) の側には商標等と支払いしか列挙されていない。草案 §5.4(a) は claim と書き、同(b) は obligation まで書く。1.0 起点の一覧第40項とも突き合わせたい。

**提案**　1.7-37 の末尾への補足候補。1.7-38 の「既存の例外が狭まる」は請求側の比較に絞る。

> Separate a patent claim from a term about it. ACD-1.4 excluded patent infringement claims from Section 5.1 but did not name them in Section 5.2(b). Section 5.4(a) here names a claim outside Sections 2.3 and 2.5(b). Whether that also leaves room for a separate contractual obligation under Section 5.1 is less clear.

**確認方法**　同じ請求項について、訴訟と契約条件を別の行に置く。後者が許されるとの結論を例外の名だけで出さない。

**留保**　条文の claim を厳格に読むなら契約義務は初めから例外外となる。その読みが確定するなら1.0起点の説明だけを直す。

比較元 1.4　[§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L268-L278)、[§5.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L280-L322)
草案 1.7　[§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L327-L331)、[§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351-L370)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)
1.4起点の一覧　[1.7-37](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L336)、[1.7-38](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L343)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt) · [1.0起点の第40項](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7-FROM-1.0.txt#L303-L314)

---

### FLIP17-0002　再許諾の上限を、条件付きの許諾が必ず届くという説明にしない

P0　｜　N3・N5・OSD 7　｜　作成者　OpenAI Codex (ChatGPT)

上流所有者 U は D にだけ許諾し、再許諾には受け手による表示が必要とする。受け手には U の直許諾がない。1.7-16 の上限だけを読んでも「何も渡らない」と「条件付きで渡る」を選べない。既知の限界第2部19項（LH-135）と合わせて読む。

**提案**　1.7-16 の条件付き経路の補足と、開示の LH-135 から同じ例への参照を提案する。

> If the owner licenses only the Dedicator and permits sublicensing only on conditions, the limit in Section 2.2 may leave no sublicence or one subject to those conditions. Section 6.1 supplies no direct licence from that owner. The recipient may have to obtain permission separately.

**確認方法**　直許諾あり、直許諾なし、無条件の再許諾可能の三経路を別々に再現し、後二者を同じ結果にしない。

**留保**　補足は曖昧さを開示するだけで解消しない。適用結果が実質的に異なるなら、新規基準3について本文の再検討を残す。

比較元 1.4　[§2.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L184-L188)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L222-L224)
草案 1.7　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)、[§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)
1.4起点の一覧　[1.7-16](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L146)、[1.7-43](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L378)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21659 の開示案](https://github.com/yutapr0117-design/portfolio/blob/2d6e5bc123164be7f968de781c487f9484cadbd3/LICENSES/ACD-1.7.known-limits.md)

---

### FLIP17-0003　投稿者の一部留保と、献呈者による追加文を見分ける

P0　｜　N3・N5・OSD 6　｜　作成者　OpenAI Codex (ChatGPT)

同じ「特許は除く」という一行を、公開時に D が適用通知へ追記する場合と、寄与時に E が自分の権限で対象の修正に明記する場合に移す。1.7-60 の例外が投稿者全体に及ぶように読むと、共同提出者まで失う。

**提案**　1.7-60 の括弧書きに続ける二例。1.7-61 の本人別の効果を横に示す。

> A sentence reserving patents can have different effects. In a submission, withholding a part withholds the whole dedication for the person represented by the statement. In an ordinary application notice, an added term alone does not put the material under other terms. A timely narrower substitution is a separate question.

**確認方法**　E だけが留保した修正で S の適用が残るかを確かめ、通常の追記・部分の別条件・寄与の留保の三欄を置く。

**留保**　用語だけで不適用を決められない。通知が最初から適用意思を否定した場合は別に扱う。

比較元 1.4　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L121-L128)、[§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)、[§16.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L648-L661)
草案 1.7　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)
1.4起点の一覧　[1.7-60](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L511)、[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522)、[1.7-62](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L535)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt)

---

### FLIP17-0004　守秘中に遅れて届いた狭い通知を、全面留保と混同しない

P0　｜　N3・N4　｜　作成者　OpenAI Codex (ChatGPT)

t0 に非公開で修正を送った。t1 に一関数だけを他条件へ置く。t2 にその修正入りビルドを一社へ、自己の代理関係も守秘義務もなく渡した。1.7-61 の until だけでは、t2 と同時の表示や全面留保の期限が曖昧になる。

**提案**　1.7-61 に付ける境界例。1.6 起点の T458 と既知の限界第2部21項を参照する。

> For the narrower notice in Section 10.2, a notice placed at the first qualifying release with the contribution included can still be timely. That release may be to a single independent recipient free of confidentiality. The deeming rule is expressly for Section 10.2. Do not infer the same extension for a contributor’s refusal under Section 10.4.

**確認方法**　t2 同時と直後で対象関数の結論を分ける。修正を含まない公開を t2 と数えない。全面留保は別に記録する。

**留保**　§10.4 内部の送信と法定時点の読みはなお検討対象。狭い通知の期限だけに絞る。

比較元 1.4　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L121-L128)、[§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)
草案 1.7　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)
1.4起点の一覧　[1.7-59](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L499)、[1.7-60](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L511)、[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt) · [1.6起点の記録](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt)

---

### FLIP17-0005　別ファイルの献呈が既存パッチの組合せ特許まで変えるか

P0　｜　N1・N3・N5　｜　作成者　OpenAI Codex (ChatGPT)

パッチだけを寄与した C が、後日に無関係な説明書へ独立した適用通知を置く。組合せを最初のプロジェクトに限る条件が人単位で外れる読みと、素材ごとに残る読みで、別の実装の許諾が変わる。PR 21659 の LH-144 と照合する。

**提案**　1.7-18 の only の補足候補。1.7-19 も同一例に戻す。

> The contributor limit turns on applying the Dedication to the Work only through Section 10.4. A separate notice on a different item might remove that limit if both items are one Work for this Dedicator. Reading the two items separately keeps the limit on the first contribution.

**確認方法**　パッチ自身に別通知を置く場合、無関係な説明書に置く場合、別通知なしを分ける。狭い方で外れる具体的な相手部品を一つ示す。

**留保**　既知の限界で開示済みなら説明を一か所に集める。§1.12 の素材別の時間規則だけで Work の単位まで解決したとしない。

比較元 1.4　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L388-L395)、[§8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)
草案 1.7　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68)、[§1.12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L137-L145)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)
1.4起点の一覧　[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)、[1.7-19](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L182)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt) · [PR 21659 の開示案](https://github.com/yutapr0117-design/portfolio/blob/2d6e5bc123164be7f968de781c487f9484cadbd3/LICENSES/ACD-1.7.known-limits.md)

---

### FLIP17-0006　有料配布の例外が買い手に引き継がれるかを示す

P0　｜　N2・N3・OSD 1　｜　作成者　OpenAI Codex (ChatGPT)

D の事業を譲り受けた B が、自分で新たに献呈することなく記録媒体の実費を請求する。約束は B を拘束しても、例外にある Dedicator に B が含まれるかは別問題になる。PR 21659 の LH-145 に対応する。

**提案**　1.7-31 と 1.7-38 の接続に補足する。独立の再配布者の価格は切り分ける。

> A later owner can be bound without becoming a Dedicator. If the exceptions travel with the promises, the new owner can rely on the exception for its own supply of a copy. If the references to the Dedicator are personal, that price may fall outside the exception. Neither reading changes a recipient’s direct licence.

**確認方法**　D、§7.2 の B、単なる再配布者の三者で同じ実費を比較する。媒体供給の代金と利用許可の対価を分ける。

**留保**　例外込みで同じ約束が移るという読みには実務上の自然さがある。文言で両読が消えるまでは無条件に回収可と書かない。

比較元 1.4　[§2.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L190-L194)、[§5.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L280-L322)、[§5.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L324-L329)
草案 1.7　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318)、[§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351-L370)、[§5.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L372-L380)、[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)
1.4起点の一覧　[1.7-31](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L300)、[1.7-38](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L343)、[1.7-39](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L352)、[1.7-47](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L402)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt) · [PR 21659 の開示案](https://github.com/yutapr0117-design/portfolio/blob/2d6e5bc123164be7f968de781c487f9484cadbd3/LICENSES/ACD-1.7.known-limits.md)

---

### FLIP17-0007　コンパイル済みコピーの売買と、生成処理の特許経路を分ける

P0　｜　N3・N4・OSD 2　｜　作成者　OpenAI Codex (ChatGPT)

同じバイナリでも、バイナリ自体の販売とその生成時の自動処理は異なる行為になる。1.7-8 が複製を Work とする説明から、処理のすべてが §2.3(b) の外と誤読され得る。

**提案**　1.7-8 の直後に置ける対比例。1.7-18 の由来要件へ戻す。

> Classify the act separately from its product. A compiled copy is treated as the Work when the copy itself is sold. Processing the Work to produce it may independently be Computational Use. The feature test in Section 2.3(b) still has to be met for that route.

**確認方法**　販売と処理を二行にし、同じ特許番号でも各行で因果の資料を要求する。二重の許諾を保証しない。

**留保**　複製が Result でない点は既に明確。処理との関係を別の説明で十分扱っているなら相互参照に絞る。

比較元 1.4　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L109-L115)、[§8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L388-L395)、[§8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)
草案 1.7　[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106)、[§1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L108-L112)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)
1.4起点の一覧　[1.7-8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L79)、[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)、[1.7-19](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L182)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt)

---

### FLIP17-0008　援助を命じる旧契約と、法令で強制された援助の違いを示す

P0　｜　N3・N4・N6　｜　作成者　OpenAI Codex (ChatGPT)

D が所有せず行使だけできる特許について、旧契約が所有者への協力を要求する場合を考える。§2.5(b) の約束の例外と、§8.2(c) の責任制限の例外には異なる文言がある。

**提案**　1.7-55 から 1.7-21 へ戻す注記にする。

> First ask whether the assistance breaches Section 2.5(b). Its exception depends on the earlier contract as it stood at application and on the claim being enforceable but not owned by the Dedicator. Only if there is a breach does the separate question of assistance required by law in Section 8.2(c) arise.

**確認方法**　契約を適用後に拡張した場合と法令上の義務を分ける。約束違反なしの事案で免責の有無を先に決めない。

**留保**　契約義務がどの意味で法の強制になるかは法域に依存し得るため、同義とも常に別とも決めない。

比較元 1.4　[§8.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L435-L443)、[§14.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L594-L599)
草案 1.7　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)、[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)
1.4起点の一覧　[1.7-21](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L201)、[1.7-22](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L224)、[1.7-55](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L461)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt)

---

### FLIP17-0009　回収権だけを持つ独占先と担保権者の違いを明示する

P1　｜　N3・N6　｜　作成者　OpenAI Codex (ChatGPT)

同じ資産について独占許諾先が損害回収権だけを持つ場合と、担保権者が行使権をまだ持たない場合を比べる。D が処分時に負う約束にはこの区別がない。

**提案**　1.7-48 と 1.7-51 の読解用に、取得者側と処分者側の二列を置く。

> Section 7.5 addresses the transferor when it creates the interest. For the recipient, recovery alone can suffice on the exclusive licence limb of Section 7.2(b). The security interest limb asks whether the holder becomes entitled to enforce.

**確認方法**　担保権設定日と行使可能日を分け、例外の要件を処分者の約束へ逆輸入しない。

**留保**　現行の一覧に各要件はある。本文の変更候補にせず、二列の検証例として残す。

比較元 1.4　[§2.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L190-L194)
草案 1.7　[§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)、[§7.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L463-L470)
1.4起点の一覧　[1.7-48](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L412)、[1.7-51](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L435)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt)

---

### FLIP17-0010　直接のライセンスと受益者としての依拠を別に判定する

P1　｜　N3・OSD 7　｜　作成者　OpenAI Codex (ChatGPT)

配布開始前の利用予定者 P は Work を未受領で、後に対象の行為で作られた物だけを取得する。1.7-49 の縮小と 1.7-50 の拡大が同一の権利の矛盾に見え得る。

**提案**　1.7-49 の説明用に二時点の図を置く。

> Direct licences and express beneficiary status have separate triggers. Before receipt, Section 2.4 can already apply. Later acquisition of a thing made by an act described in Section 2.3 can bring the person within Section 7.4 even if the person never receives the Work.

**確認方法**　未受領、§2.3 の生成物取得、Work 受領の順で許諾と受益者の根拠を二列にする。

**留保**　受益者として請求できるかは別問題。受領前には一切の救済がないという言い方を避ける。

比較元 1.4　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L102-L107)、[§4.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L257-L263)、[§5.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L324-L329)
草案 1.7　[§1.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L70-L72)、[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)、[§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458-L461)
1.4起点の一覧　[1.7-4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L58)、[1.7-20](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L194)、[1.7-49](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L423)、[1.7-50](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L429)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process)

---

### FLIP17-0011　追加素材ごとに先行委託を見直す

P1　｜　N3・N6・OSD 1　｜　作成者　OpenAI Codex (ChatGPT)

コードの公開は1月、付属音源の委託は2月、音源の初回適用は3月とする。プロジェクトの日付を使うと事前委託を見落とし、団体が残す請求の説明が欠ける。

**提案**　1.7-23 の記載例に素材別の日付を加える。PR 21656 の 1.7-21 にある時間規則を再利用する。

> Use the date the audio was first dedicated. An assignment in February can predate the March dedication of that file even if the code was dedicated in January. Identify the organisation, file and rights when the file is added. Preserve the distinction between direct collection and a society’s claim.

**確認方法**　同じ音源で委託が4月になったときに、事前委託の例として扱われないことを確かめる。

**留保**　日付だけでは契約の存続や改定への同意を示せない。存続の資料を別に要求する。

比較元 1.4　[§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L268-L278)
草案 1.7　[§1.12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L137-L145)、[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)、[§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)
1.4起点の一覧　[1.7-21](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L201)、[1.7-23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21656 の一覧](https://github.com/yutapr0117-design/portfolio/blob/af5d3938c59d653de20f53efa133b4c237724fcf/LICENSES/CHANGES-ACD-1.7.txt)

---

### FLIP17-0012　共有持分の例外が終わる相手を法的な共有者に限定する

P1　｜　N3・N4　｜　作成者　OpenAI Codex (ChatGPT)

共有者二名が適用済みで、許諾だけを持つ第三者がいる。1.6 からの T577 の二か所の変更が、持分の帰属先と例外の終了時期の双方に効く。

**提案**　1.6 からの変更説明の T577 に添える読解例。1.4 起点と混同しない。

> Ask two questions about co-ownership. Would surrender pass the share to another co-owner? If so, has each other co-owner of that right dedicated its share or become bound under Section 7.2? A licence alone does not answer whether its holder is a co-owner.

**確認方法**　第三者が共有者である場合とそうでない場合を分け、独立の §2.2 の許諾も残す。

**留保**　現地法上の共有者性は確定できない。法がその帰属を認めたとの実例には使わない。

比較元 1.4　[§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L205-L208)、[§3.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L216-L217)
草案 1.7　[§2.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L152-L163)、[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§2.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L267-L272)
1.4起点の一覧　[1.7-14](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L130)、[1.7-15](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L138)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [1.6起点の記録](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7-FROM-1.6.txt)

---

### FLIP17-0013　別条件の指定と「ACDではない」の一行を分ける

P1　｜　N3・N5・OSD 6　｜　作成者　OpenAI Codex (ChatGPT)

ルートの通知と一ファイルだけの「ACDではない」が併存する。別のライセンスへ明示的に置き換えた場合や権利を留保しただけの場合とは、書かれている事実が違う。

**提案**　採用案内に置く例外処理。既存の PR 21622 と同じ判断が掲載されたら、検査例だけを残す。

> A file saying only that ACD does not apply presents a different question from a file naming substitute terms. Section 10.2 deals expressly with added terms and bare reservations of rights. For a bare rejection, record both the apparent scope of the root notice and the disputed effect of the file notice.

**確認方法**　表示なし、単純な権利留保、裸の否定、別条件への置換について判定理由を別々に出す。

**留保**　未確定の表示があるファイルは手作業で範囲を確かめる。自動処理だけで適用を拡張しない。

比較元 1.4　[§16.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L648-L661)
草案 1.7　[§4.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L320-L323)、[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)
1.4起点の一覧　[1.7-59](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L499)、[1.7-60](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L511)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21622](https://github.com/yutapr0117-design/portfolio/pull/21622)

---

### FLIP17-0014　情報を消せる範囲と、氏名を出す義務の有無を分ける

P1　｜　N3・OSD 3・4　｜　作成者　OpenAI Codex (ChatGPT)

演者の氏名が著作者や権利者を特定しない場合と、同じ氏名が権利者を特定する場合を比べる。積極的な除去許可の列に入らないことから、帰属表示義務が復活するとは言えない。

**提案**　PR 21659 で予定された列挙の限界に、許可と義務を別にする例を添える。

> The absence of an attribution requirement does not establish an affirmative authorisation to edit every metadata field. Ask what the field identifies, who attached it and whether an alteration would falsely associate the Dedicator with the result.

**確認方法**　氏名の機能だけを変えた二例、第三者が独自に付けた例、虚偽の改変例で比較する。

**留保**　列挙の隙が既に開示されていれば、同じ開示を重ねず例だけを採る。

比較元 1.4　[§5.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L280-L322)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L475-L478)
草案 1.7　[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)、[§5.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L333-L345)、[§6.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L410-L414)
1.4起点の一覧　[1.7-35](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L321)、[1.7-36](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L326)、[1.7-44](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L384)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21659 の開示案](https://github.com/yutapr0117-design/portfolio/blob/2d6e5bc123164be7f968de781c487f9484cadbd3/LICENSES/ACD-1.7.known-limits.md)

---

### FLIP17-0015　匿名の除外者を示す情報と、実名の公開を混同しない

P1　｜　N5・N6・OSD 5・7　｜　作成者　OpenAI Codex (ChatGPT)

合同パッチで一人が自分だけ適用を断った。作者の実名が不明な場合、単に「対象外」と書くと他方の寄与まで外れ、逆に実名を要求すると過大な要件になる。

**提案**　1.7-63 に対応する架空の除外表の一行。記載者は収録した献呈者とする。

> Example for a partly excluded submission — parser.c, lines 20–28. The submitter identified as River declined for River alone. No other excluded person is known to be unidentified. This entry records the scope of the submission and does not ask recipients to publish anyone’s identity.

**確認方法**　一部除外者の投稿名と未特定者の有無を両方示す。一般の再配布者に同じ記録を義務付けない。

**留保**　対象行番号が改版でずれる場合はファイルの版と合わせる。識別子がない場合は架空の実名を補わない。

比較元 1.4　[§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)
草案 1.7　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)、[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)
1.4起点の一覧　[1.7-61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L522)、[1.7-62](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L535)、[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process)

---

### FLIP17-0016　翻訳の優先言語表示をソフトの条件から外す

P1　｜　N1・N8・OSD 4　｜　作成者　OpenAI Codex (ChatGPT)

和訳だけを配る場合、英語優先を明示した和訳を配る場合、ソフトだけを配る場合で対象を分ける。1.7-1 の Work からの文書の除外と末尾の対応表の両方を使う。

**提案**　末尾の §10.5 対応表に付ける文書配布用の補足。PR 21671 の新版の扱いと併読する。

> For a translation distributed under the original name, identify it as a translation and state that the English text prevails. These directions concern the licence document. Distribution of the program does not depend on preparing or shipping a translation.

**確認方法**　和訳であることと英語優先の一方を欠いた場合に、両方を満たす例外を援用しない。Work の名称に同じ制限を移さない。

**留保**　例外に入らない翻訳がすべて禁止されるとは断定しない。別名による配布可能性を分けて検討する。

比較元 1.4　[§15.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L618-L620)、[§16.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L669-L689)、[§16.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L696-L698)
草案 1.7　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L58-L60)、[§9.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L526-L527)、[§10.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L614-L630)、[§10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)
1.4起点の一覧　[1.7-1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L40)、[1.7-58](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L487)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [PR 21671](https://github.com/yutapr0117-design/portfolio/pull/21671)

---

### FLIP17-0017　ソース取得の証拠をライセンスの許可と別に示す

P1　｜　OSD 2・3・4　｜　作成者　OpenAI Codex (ChatGPT)

バイナリ配布の例で、編集に適したソースの場所がなく中間コードしかない。§2.2 は許可を与え、§4.2 は開示を条件にしない。配布例の事実を条文だけで埋めてはいけない。

**提案**　配布実例の証拠欄に「編集用の形・入手経路・費用・対応版」を設ける。採用実績とは別の模擬例と表示する。

> Section 2.2 permits source and object redistribution. Section 4.2 does not compel disclosure. For this example, record the editable source and how a recipient can obtain it. If only intermediate code is available, leave the source evidence unresolved.

**確認方法**　無料の公開リンクと中間形式しかない例で、ACD の許諾欄は変えず配布例の確認欄だけを変える。

**留保**　実例だけではライセンス本文の評価は決まらない。全ての再配布者に公開義務を新設しない。

比較元 1.4　[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L226-L232)、[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L475-L478)
草案 1.7　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)、[§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318)
1.4起点の一覧　[1.7-17](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L154)、[1.7-29](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L285)、[1.7-31](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L300)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process)

---

### FLIP17-0018　改変物への虚偽推奨と、出所の正確な説明を分ける

P1　｜　OSD 3・4・6　｜　作成者　OpenAI Codex (ChatGPT)

フォークの配布ページで「原版は D が作成」と「D がこのフォークを推薦」を入れ替える。虚偽の推奨に関する限界から、元版の出所表示やフォークの許可まで失わせない。

**提案**　§6.3 の説明に一対の表示例を添える。商標の独立した権利の有無は別欄に置く。

> A truthful reference to the upstream project does not assert endorsement. A false statement that the Dedicator approved the fork engages the specified limits in Section 6.3. It does not by itself terminate the permission to modify the program.

**確認方法**　原版の発祥を事実どおりに示す例、虚偽の推奨、元の表示の保持、単なる非表示の四例で試す。

**留保**　事実の正確さに争いがある表示は検証待ちにする。ロゴの自由利用まで読み込まない。

比較元 1.4　[§11.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L499-L505)、[§11.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L507-L509)、[§11.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L511-L517)
草案 1.7　[§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351-L370)、[§6.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L405-L408)、[§6.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L410-L414)、[§6.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L423-L424)
1.4起点の一覧　[1.7-37](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L336)、[1.7-38](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L343)、[1.7-44](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L384)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process)

---

### FLIP17-0019　MIT-0 と 0BSD で十分な再配布を先に切り分ける

P1　｜　N7・OSD 1・3　｜　作成者　OpenAI Codex (ChatGPT)

帰属表示なしで小さなライブラリの改変版を再配布したいという目的だけなら、候補の必要性は弱い。特許の対象行為と無表示が同時に必要な実案件があるかを別に調べる。

**提案**　比較表の MIT-0 と 0BSD 欄に同じ配布例を通す。どちらも明示特許条項の有無と黙示の効力を別にする。

> For a small library whose only requirement is redistribution without attribution, MIT-0 and 0BSD are strong alternatives. A case for ACD would need to show why a stated patent grant with the particular scope of Section 2.3 matters in the same deployment.

**確認方法**　要件から明示の特許許諾を消したら新設理由が残るかを記す。利用者の証言がなければ未立証とする。

**留保**　短い許諾文の方が読みやすく導入しやすい可能性がある。文字数や機能数の多さを需要と数えない。

比較元 1.4　[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L226-L232)
草案 1.7　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)
1.4起点の一覧　[1.7-17](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L154)、[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)、[1.7-19](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L182)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [MIT No Attribution](https://opensource.org/license/mit-0) · [Zero-Clause BSD](https://opensource.org/license/0bsd)

---

### FLIP17-0020　BSD+Patent と同一の組合せ特許を照合する

P1　｜　N7・OSD 3・7　｜　作成者　OpenAI Codex (ChatGPT)

修正単独では侵害せず、採用時のソフトとの組合せが問題となる。未採用の提出に切り替えたとき、時点の根拠、必然性と原因の違い、通知の維持負担が残るかを確認する。

**提案**　既存の特許許諾と同じ機能を一度引いたうえで、未採用の修正で残る差だけを新設理由の候補にする。

> BSD+Patent already addresses patents on a contribution and a defined combination. Compare the necessity test and time of addition there with causation and the first-inclusion or never-included snapshot in ACD. Test the notice burden separately.

**確認方法**　採用した例と未採用の例を同じ事実で比較する。既存ライセンスが言及しない場面を一律に禁止と評価しない。

**留保**　未採用の段階で広く拘束すること自体が寄与を妨げ得る。利点と負担を両方記録する。

比較元 1.4　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L388-L395)、[§8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)
草案 1.7　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)、[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)
1.4起点の一覧　[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)、[1.7-19](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L182)、[1.7-62](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L535)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent)

---

### FLIP17-0021　UPL-1.0 の指定方式と予測可能な組合せを比較する

P1　｜　N3・N7　｜　作成者　OpenAI Codex (ChatGPT)

デバイスとドライバーの組合せを、明示した製品一覧からは決められる場合と、設計上は想定するが一覧に載らない場合で比較する。特定可能な範囲を先に示す。

**提案**　UPL-1.0 の行に、製品一覧の有無と §2.3 最終段の寄与限定の有無を別欄で加える。

> UPL-1.0 can name larger works in a separate file. For the same driver, identify what such a list resolves and what the design, documentation or reasonable expectation tests in Section 2.3(a) would leave for evidence. State the contributor limit separately.

**確認方法**　明記、合理的予想だけ、無関係な組合せで比較する。UPL の未改変ソフトの経路も落とさない。

**留保**　明示列挙の方が予見しやすければ、より広い可能性はそのまま新設の利点にならない。

比較元 1.4　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L388-L395)
草案 1.7　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)
1.4起点の一覧　[1.7-7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L68)、[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)、[1.7-19](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L182)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [UPL-1.0](https://opensource.org/license/UPL-1.0)

---

### FLIP17-0022　Apache-2.0 の特許訴訟条項と、範囲に入らない請求項を分ける

P1　｜　N7・OSD 5　｜　作成者　OpenAI Codex (ChatGPT)

二つの比較を混ぜない。最初から許諾のない請求項と、付与済みだが所定の特許訴訟を起こした後に扱いが変わる許諾を分ける。

**提案**　比較表に初期の範囲と提訴後の効果の二列を設ける。具体的な提訴の対象と当事者を置く。

> Apache-2.0 Section 3 specifies a patent-litigation trigger affecting certain patent licences for the Work. ACD Section 4.1 contains no such termination. This difference matters only after identifying the patent permission each text initially supplies.

**確認方法**　無関係の訴訟を対照とする。Apache の著作権許諾全体が当然に消えるとは書かない。

**留保**　訴訟による終了が防御として役立つとの反対意見も残す。終了しないことの優劣を一律に決めない。

比較元 1.4　[§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L397-L405)
草案 1.7　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)、[§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)
1.4起点の一覧　[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)、[1.7-29](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L285)、[1.7-42](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L374)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [Apache-2.0](https://opensource.org/license/apache-2.0)

---

### FLIP17-0023　Unlicense と比較し、権利放棄の成否を一つの前提にしない

P1　｜　N7・OSD 3　｜　作成者　OpenAI Codex (ChatGPT)

権利放棄を意図すること自体には先例がある。放棄が効かないと仮定した場合に、各文書でどの文言を許諾の根拠とするか、特許が問題になる例とならない例に分ける。

**提案**　比較表に放棄不成立時の根拠欄を作る。Unlicense にもソフト利用の許可文があることを先に記す。

> The Unlicense combines public-domain language with broad software freedoms. For a failed surrender, compare the words a recipient would rely on in each text. ACD separates the licence in Section 2.2 and the patent grant in Section 2.3 from the surrender through Section 2.7.

**確認方法**　著作権と特許を分け、Unlicense では何も残らないとの断言を避ける。残る差を実証できなければ代替可とする。

**留保**　法律上の有効性をこの比較では証明できない。形式の異なる条項だけで新設理由を立証したとしない。

比較元 1.4　[§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L205-L208)、[§4.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L242-L246)
草案 1.7　[§2.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L152-L163)、[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178)、[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)、[§2.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L267-L272)
1.4起点の一覧　[1.7-14](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L130)、[1.7-15](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L138)、[1.7-17](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L154)、[1.7-18](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L162)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [The Unlicense](https://opensource.org/license/unlicense)

---

### FLIP17-0024　提出候補、適用版、次期草案の証拠を取り違えない

P1　｜　N8・提出資料　｜　作成者　OpenAI Codex (ChatGPT)

1.6 の導入を 1.7 の採用事例と数えたり、1.4 の提出文に草案の条番号を添えたりすると、審査対象が再現できなくなる。草案の冒頭と GATE を照合した一行を置く。

**提案**　作業用の確認表を追加する。将来提出する版の一意の名称、本文、利用例、提出する自然人と連絡先、起草者と法的レビュー、外部識別子の実在をその版で照合する。

> At the recorded revision, the repository applies ACD-1.6. The submission target is ACD-1.4. ACD-1.7 is a working draft. No use of 1.6 is counted here as adoption of 1.7. The draft reports no legal review.

**確認方法**　OSD全項と特に3・5・6・9、既存との差、確認した採用例、英語プレーンテキストの版が揃うまで対外文案を確定しない。空欄は未確認のままにする。

**留保**　版を替える内部決定は別に必要。ガイドの確認欄を埋めても承認、法的確認、実際の提出の証拠にはならない。

比較元 1.4　[§16.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L635-L646)
草案 1.7　[§1.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L56-L56)、[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547)、[§10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)
1.4起点の一覧　[1.7-1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L40)、[1.7-58](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L487)
[Open Source Definition](https://opensource.org/osd) · [OSI License Review Process](https://opensource.org/licenses/review-process) · [GATE](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-GATE.md)

## ACD 1.7　審査前の確認表

先に問うのは、第三者のコードを含むときに受け手へ何が届くか、既存ライセンスのどこで利用上の問題が残るかの二点。以下は確認先の整理であり、合格判定欄は設けていない。数字4桁は 優先案、英字は 検証分野 を表す。

### [Open Source Definition](https://opensource.org/osd)

| 項 | 再現する例 | 1.7 の入口 | 案・ケース |
|---|---|---|---|
| 1 | 集合物を販売。コピー代と利用許可の対価、承継人の資格を分ける | §§2.2, 4.3, 5.4(c) | 0006・F/M |
| 2 | バイナリと編集用ソースを別配布。中間表現しかない場合を対照にする | §§2.2, 4.2 | 0017・M |
| 3 | 同条件で改変版を配る。上流の表示条件を履行できない一ファイルも試す | §§2.2, 4.3, 6.1 | 0002・C/M |
| 4 | 改変ソースとビルドを配布。文書の名称規則をコードに移していないか | §§2.2, 6.3, 10.7 | 0016・0018・N/P |
| 5 | 仮名で受領。寄与の一部除外を理由に実名公表を要求していないか | §§1.4, 4.2, 10.4 | 0015・R |
| 6 | 商用利用や機械処理に禁止文が添えられた場合、誰がいつ置いたのか | §§1.9, 4.2, 5.1, 10.2 | 0003・G/Q |
| 7 | 仲介者から受領。追加の署名が必要という読みと直接の許諾を照合 | §§2.4, 4.2, 7.4 | 0010・L |
| 8 | 製品から分離して単独配布。特許の組合せ限定をコードの利用禁止と混同していないか | §§1.2, 2.3, 4.3 | 0005・E/M |
| 9 | 非公開アプリと同梱。相手の許諾条件とACDの効果を別に記録 | §§4.1–4.3, 5.6, 6.1 | 0007・0017・M/Q |
| 10 | Web、メール、オフラインで同じ修正を渡す。受領の権利と寄与成立の事前表示を分離 | §§1.11, 2.2, 4.2, 10.4 | 0003・A/B |

### [新規ライセンス基準](https://opensource.org/licenses/review-process)

| 略号 | 重点 | 受け入れを留保する理由 | 案 |
|---|---|---|---|
| N1 | 再利用性 | 別の提供者に置き換えると、同じ行為に必要な文言や効果まで変わる | 0005・0006 |
| N2 | 当事者の対等性 | 原提供者に固有の優位がないと説明できず、承継時の例外も不明 | 0006・0008 |
| N3 | 重要な曖昧さ | 再許諾がない場合と条件付きである場合で必要な手続が変わる | 0002・0005 |
| N4 | 英文の明瞭さ | 請求と契約義務、送信日とみなし日が一つの段落で混じる | 0001・0004 |
| N5 | 適用の全バリエーション | 一部留保や狭い通知の読みで受け手の自由が変わる。有限例で全称は立証できない | 0003・0013 |
| N6 | 現在履行可能か | 収録時に必要な除外者や管理団体を特定できない | 0011・0015 |
| N7 | 新設の必要性 | 既存の選択肢で不足する、裏付けのあるソフトウェアの事例がない | 0019–0023 |
| N8 | 完結した本文 | 説明資料の一節を読まなければ権利を確定できず、本文と資料の境界が曖昧 | 0016・0024 |

### 新設の必要性を検証するための一例

小さな実行モジュールを機器と一緒に提供し、外部から寄与を受け、改変した組込み版も再配布するという仮説を置く。表示を残す負担を外し、特許対象の組合せと権利の継続を明示することが、本当に同時に必要かを聞く。採用実績を示す例ではない。

| 比較先 | まず認める長所 | 追加で確認する差 |
|---|---|---|
| MIT-0・0BSD | 簡潔で、帰属表示を再配布条件にしていない | 明示的な特許許諾を同時に必要とする具体的理由があるか |
| BSD+Patent | 寄与と組合せの特許を明記 | 通知の維持、採用されなかった寄与、必然性と因果のテスト |
| UPL-1.0 | 指定するハードウェアやソフトウェアを含めた許諾が可能 | 指定方式と設計・文書化・予想による判断のどちらが実務上明確か |
| Apache-2.0 | 寄与者による特許許諾を明記 | 特定の訴訟時の終了が問題になる場面と、その防御的な価値 |
| Unlicense | パブリックドメインへの意図とソフトウェア利用の許可文がある | 放棄が効かない場合の根拠の読みやすさ、明示特許の要否 |

新規性の仮説が残っても、必要性、説明の明瞭さ、寄与者の負担を独立に確認する。候補が長くなり、かえって利用も寄与も減る場合を反証として記録する。比較対象の公式本文は SOURCES.md にまとめた。
