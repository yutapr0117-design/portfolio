# ORDER17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `4c9e8fb8974660c6…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 英文修正案の比較

優先度Aは、条文にある代替経路や旧版の保護を見落とし得る8件。Bは説明を精密にする13件。全て検討用。規約本文は編集しない。下の抜粋では改行を空白に整えた。比較元の追記や行の折り返しは個別差分が示す。

### ORDER17-0001　後発の留保を置かない約束と、既に置いた留保の撤回を分ける

優先度 A　｜　[1.7-25](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L239-L242)　｜　Issue ・ PR ・ 差分

公開の翌日に学習拒否のヘッダーを付けた例で、1.4も後発の留保について撤回可能な範囲での撤回と不依拠を述べる。「後発について何も約束しなかった」では旧§6.3を見落としやすい。

**元の箇所**

> ACD-1.4 declined to make one and promised nothing about later ones. That another rightsholder's Reservation is not defeated is no longer said here; Section 6.1 leaves the rights of others as they are.

**置換案**

> ACD-1.4 did not promise to refrain from making one later. Its Section 6.3 already addressed withdrawal and non-reliance even for later Reservations. For the rights of others see Section 6.1, including its exceptions.

**確認**　1.4と1.7に共通する処理、新しい将来の不作為、識別対象の三点を取り出せること。

**反対の見方**　既存文を将来の作成禁止だけに限って読めば結論は同じ。

1.7 草案　[§1.10](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L114-L119) ・ [§3.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L276-L283) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L397-L403) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L491-L507)

1.4 比較元　[§6.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L338-L346) ・ [§6.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L348-L355)

### ORDER17-0002　独立実装が派生物に入らない場合の影響を特許だけに絞らない

優先度 A　｜　[K15](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md?plain=1#L36-L36)　｜　Issue ・ PR ・ 差分

開示の前半はderivedを§5.1と§1.13でも使うと認める。後半の「特許だけ」では、独立実装に利用規約を課した場合の約束や解釈規則への経路を落とす。

**元の箇所**

> The Dedicator has no Covered Right in that, so only the patent licence of Section 2.3 is at stake, and it still reaches the Work, as Apache-2.0 §3 reaches the Work.

**置換案**

> Assume the Dedicator has no Covered Right in that implementation. The patent licence still reaches the Work on its own terms. If the implementation is neither the Work nor a Result, the reading of "derived" can also affect the promise against collateral terms in Section 5.1 and the reach of Sections 4.1 and 9.1 through Section 1.13.

**確認**　独立実装がWorkのコピーでもResultでもない例で§5.1と§1.13の両経路を説明できること。

**反対の見方**　献呈者が当該実装に条件を課せない事実関係なら差は表面化しない。

1.7 草案　[§1.13](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L147-L148) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L180-L205) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L294-L298) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L327-L331) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L511-L517)

1.4 比較元　[§5.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L280-L322) ・ [§8.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L388-L395)

### ORDER17-0003　受益者の旧版の列に権限を使うYouを戻す

優先度 A　｜　[1.7-50](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L391-L391)　｜　Issue ・ PR ・ 差分

作品の引渡しを受けずに遠隔利用した人を旧§5.3が名指すことは、直前の1.7-49が述べている。1.7-50の末文だけでは受領者しかいなかったように読める。

**元の箇所**

> ACD-1.4 named four Sections and those who receive the Work.

**置換案**

> ACD-1.4 Section 5.3 covered covenants in four Sections and named both "You" and anyone receiving the Work from You, directly or indirectly (see item 1.7-49).

**確認**　未受領で許諾を使う人と、下流で作品を受領した人をそれぞれ旧§5.3で引けること。

**反対の見方**　1.7-49を必ず一緒に読む運用なら重複を許す費用がある。

1.7 草案　[§1.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L70-L72) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L207-L214) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L458-L461)

1.4 比較元　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L102-L107) ・ [§4.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L257-L263) ・ [§5.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L324-L329)

### ORDER17-0004　許諾を狭めない旧版の個別規定と草案の一般則を区別する

優先度 A　｜　[1.7-29](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L261-L265)　｜　Issue ・ PR ・ 差分

長年不行使だった献呈者が許諾の縮小を主張する。旧§2.2にも沈黙、遅滞、不行使を理由に狭まらないとの記載がある。1.7-46と一緒に確認したい。

**元の箇所**

> ACD-1.4 said that no permission ends; here none ends or narrows.

**置換案**

> ACD-1.4 Section 10.4 barred termination. Its Section 2.2 also ruled out narrowing by silence, delay or non-enforcement (see item 1.7-46). Section 4.1 here rules out both termination and narrowing under this Dedication for any reason.

**確認**　旧版で限定された理由と、草案で理由を問わない約束の文言を併記すること。

**反対の見方**　旧§10.4だけを要約する文なら既存の対比にも意味がある。

1.7 草案　[§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L294-L298) ・ [§7.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L428-L431)

1.4 比較元　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L143-L147) ・ [§6.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L357-L364) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L487-L490)

### ORDER17-0005　人格権に関する同意の死後の扱いに旧§12.4を添える

優先度 A　｜　[1.7-24](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L231-L237)　｜　Issue ・ PR ・ 差分

著作者の死後に権利を行使する人には旧§12.4も同意と約束を及ぼした。本人の同意の時間的範囲を直接書くことと、死後の行使者の拘束は異なる。

**元の箇所**

> continues after the Dedicator's death,

**置換案**

> expressly covers acts and omissions after the Dedicator's death (ACD-1.4 Section 12.4 already bound persons entitled to exercise or enforce Moral Rights after death, so far as the law permits),

**確認**　旧§12.4が保護した場面を消さず、§2.6の明文と§7.2(c)の別の役割を確認できること。

**反対の見方**　死後の本人同意の文言だけをまとめるなら旧§12.4への参照だけでも足りる。

1.7 草案　[§1.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L74-L78) ・ [§2.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L257-L265) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L433-L452)

1.4 比較元　[§12.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L538-L546) ・ [§12.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L548-L551) ・ [§12.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L553-L555)

### ORDER17-0006　機械生成物について第2節が及ぶ権利の範囲を限定する

優先度 A　｜　[1.7-27](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L251-L254)　｜　Issue ・ PR ・ 差分

人と機械が共同制作した部分に第三者の権利がある。生成割合で分類が割れても第2節の適用が変わらないことと、存在する全権利が渡ることは同義でない。

**元の箇所**

> whatever right subsists in it is given by Section 2.

**置換案**

> Section 2 still applies within its own limits to the rights it covers in that part.

**確認**　第三者の権利や§6.4の権利まで与える読みが生じないこと。

**反対の見方**　文脈上は第2節の範囲内という省略が通じる可能性がある。

1.7 草案　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L80-L88) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L165-L178) ・ [§3.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L285-L290) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L397-L403) ・ [§6.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L416-L421)

1.4 比較元　[§9.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L451-L456) ・ [§9.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L458-L461) ・ [§11.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L519-L530)

### ORDER17-0007　訓練コードの例に、抽出・学習という別の経路を残す

優先度 A　｜　[K9](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md?plain=1#L95-L95)　｜　Issue ・ PR ・ 差分

§2.3(b)の冒頭は教示・体現のほかに内容からの抽出・学習も認める。直後の具体例は訓練コードの教示・体現を必要条件と読ませ、データセットの例も特徴の由来を明示していない。

**元の箇所**

> Two cases the drafters recorded: where the Work is a dataset and the claim covers a method of training on it, the dataset neither teaches nor embodies the method, so the claim is not reached; where the Work is training code and the claim covers an inference technique that the trained model performs, it is reached only if the code teaches or embodies that technique

**置換案**

> Consider two examples from the drafting record. Using a dataset to train does not by itself connect a claimed training method to the dataset. For a model implementing a claimed inference technique, teaching or embodying the technique in the training code is one route. In both cases also ask whether the infringing feature was extracted or learned from the content of the Work, alone or with other material. Assume neither route applies before treating the feature as outside paragraph (b)

**確認**　技法がコードに明記されていなくても内容から学んだ場合を排除せず、評価に使っただけの事例を区別すること。

**反対の見方**　引用元の二例で抽出・学習もないと仮定していたなら、その仮定を本文に出すだけで足りる。

1.7 草案　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L90-L100) ・ [§1.8](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L102-L106) ・ [§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L180-L205) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L216-L255)

1.4 比較元　[§8.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L411-L425) ・ [§8.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L427-L433)

### ORDER17-0008　上流が同意しても、別の支払義務が残る例を拾う

優先度 A　｜　[K26](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md?plain=1#L179-L179)　｜　Issue ・ PR ・ 差分

上流の本人が改変に同意した後も、別の相手への一件ごとの支払が残る場合がある。同意した瞬間に常に§2.2が届くとは限らない。

**元の箇所**

> so it reaches a right once the upstream owner consents

**置換案**

> so later consent can bring a grant within scope if the Dedicator can then make it without breaching an obligation to, or incurring a payment to, another person

**確認**　同意後に義務違反と支払いがともに残らないこと、過去への効力が別問題であることを読み取れること。

**反対の見方**　同意以外の障害がない例に絞ったつもりなら前提を加えるだけでよい。

1.7 草案　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L80-L88) ・ [§2.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L165-L178) ・ [§2.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L207-L214) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L397-L403)

1.4 比較元　[§2.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L184-L188) ・ [§4.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L222-L224)

### ORDER17-0009　承諾不要の旧規定から新しい申込みの仕組みだけを切り出す

優先度 B　｜　[1.7-30](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L271-L273)　｜　Issue ・ PR ・ 差分

許諾の通知をせずに使う人は1.4でも通知を免れていた。「承諾が不要とだけ述べた」と書くと、通知や署名に関する旧§2.3の文が見えない。

**元の箇所**

> ACD-1.4 said only that no acceptance was needed.

**置換案**

> ACD-1.4 also dispensed with acceptance and notification but did not set out this offer for cases where the law requires acceptance.

**確認**　1.4で免除した通知と1.7で承諾が必要な場合に設けた申込みを取り違えないこと。

**反対の見方**　対象が法令上承諾を要する場合だけと明瞭なら既存文でも要点は伝わる。

1.7 草案　[§2.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L207-L214) ・ [§4.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L300-L312) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L433-L452)

1.4 比較元　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L149-L152) ・ [§4.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L257-L263) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L475-L478)

### ORDER17-0010　再配布者への明文と承継人を既に縛る約束を切り分ける

優先度 B　｜　[1.7-31](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L274-L277)　｜　Issue ・ PR ・ 差分

権利を取得した再配布者が追加条件を付す。旧§4.5の留保は献呈者に限って書かれたが、旧§5.3で§5.2が承継人にも及び得た。

**元の箇所**

> ACD-1.4 said this only of a Dedicator.

**置換案**

> the corresponding proviso in ACD-1.4 Section 4.5 spoke only of a Dedicator. Its Section 5.3 nevertheless extended the Section 5.2 covenants to those bound under its Section 2.8, as far as the law permits.

**確認**　旧版が承継人の追加条件を全面的に許したと断定しないこと。

**反対の見方**　旧§4.5の字面に限定した対照なら説明を短く保つ利点がある。

1.7 草案　[§4.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L314-L318) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L327-L331) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L433-L452)

1.4 比較元　[§2.8](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L190-L194) ・ [§4.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L248-L255) ・ [§5.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L280-L322) ・ [§5.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L324-L329)

### ORDER17-0011　狭く解釈する主張と、別の権利行使を一括で免責しない

優先度 B　｜　[1.7-33](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L283-L285)　｜　Issue ・ PR ・ 差分

移転先が狭い解釈を述べながら、同時に対象権利を請求した。削除された独立の約束に違反しないことから、ほかの約束も守っているとはいえない。

**元の箇所**

> A later owner who argues for a less generous reading breaks no promise.

**置換案**

> Merely arguing for a less generous reading cannot breach that deleted promise. A separate assertion of rights or imposition of terms still calls for its own analysis.

**確認**　主張単独を対象とし、§2.5の行使・援助や§5.1の制限付加の有無を別に検討できること。

**反対の見方**　主張だけの事実関係なら既存文は簡潔である。

1.7 草案　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L216-L255) ・ [§5.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L327-L331) ・ [§5.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L347-L349) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L511-L517)

1.4 比較元　[§5.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L280-L322) ・ [§5.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L324-L329) ・ [§15.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L604-L607)

### ORDER17-0012　受益者の一覧を指すthereの参照先を固定する

優先度 B　｜　[1.7-49](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L381-L386)　｜　Issue ・ PR ・ 差分

作品を受け取らず製造品だけを取得した人が、旧§5.3と草案§7.4のどちらの列挙に照らすべきかを一読で判断できない。

**元の箇所**

> anything else named there

**置換案**

> any other thing specified in Section 7.4 of this draft

**確認**　製造品を間接的に得た人が未受領者の例から除かれること。

**反対の見方**　前後の項を読めば指示対象を補える。

1.7 草案　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L180-L205) ・ [§7.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L458-L461)

1.4 比較元　[§1.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L102-L107) ・ [§5.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L324-L329)

### ORDER17-0013　免責条項で不利解釈の準則が自動復活するという読みを避ける

優先度 B　｜　[1.7-56](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L429-L431)　｜　Issue ・ PR ・ 差分

ある法域に作成者不利の解釈準則がない場合も、草案だけでその準則が生じるように読める。§9.1が自ら適用を退くことまでが条文で分かる。

**元の箇所**

> that the second rule returns there is a consequence they noticed later and leave as it is.

**置換案**

> the corresponding exclusion of construction against the drafter also falls away there. Whether such a rule applies then depends on the applicable law.

**確認**　該当準則が存在するか、適用されるかを外部法の確認事項に残すこと。

**反対の見方**　returnsを「排除が消える」の略と読む審査者なら差は小さい。

1.7 草案　[§8.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L480-L489) ・ [§8.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L491-L507) ・ [§9.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L511-L517)

1.4 比較元　[§15.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L604-L607) ・ [§15.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L628-L630)

### ORDER17-0014　旧版の識別子による十分な通知と適用そのものを分離する

優先度 B　｜　[1.7-59](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L453-L457)　｜　Issue ・ PR ・ 差分

既存の通知を保持して別素材を追加した場合、旧§16.2も適用済みの素材を前提に置く。識別子を見せれば常に適用したとの確定した読みを旧版に付さない。

**元の箇所**

> material "accompanied by" the identifier had sufficient notice, and none of this was said.

**置換案**

> Section 16.2 spoke of sufficient notice for material to which a Dedicator had applied the Dedication. It did not spell out these tests for making material available or passing on a notice.

**確認**　旧文の条件を明示し、転送と新しい素材への適用を分ける説明を維持すること。

**反対の見方**　旧版の十分な通知という語に適用済みの前提を読み取る人には補足となる。

1.7 草案　[§10.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L531-L547) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L549-L578)

1.4 比較元　[§16.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L648-L661)

### ORDER17-0015　開示義務がないことと、外部の記録で調べられないことを区別する

優先度 B　｜　[K23](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md?plain=1#L123-L123)　｜　Issue ・ PR ・ 差分

権利者が独占先を別の資料ですでに公表している場合もある。§2.5(d)に識別の約束がないことだけから発見手段の不存在は証明できない。

**元の箇所**

> a recipient has no way to learn that the licensee exists

**置換案**

> the recipient cannot count on this Dedication to identify the licensee

**確認**　手掛かりをこの献呈文から受け取れないことに限定し、先行授権の継続性の論点を残すこと。

**反対の見方**　利用者が通常参照する資料だけを想定すれば、実務上は発見しにくい。

1.7 草案　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L216-L255) ・ [§6.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L397-L403)

1.4 比較元　[§5.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L268-L278) ・ [§5.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L280-L322)

### ORDER17-0016　投稿前に表示されたことと、読んで了解したことを分ける

優先度 B　｜　[K§3-4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md?plain=1#L135-L135)　｜　Issue ・ PR ・ 差分

画面に表示したログだけでは、利用者が実際に告知を読んだ事実を示せない。§1.11のshownと開示文のseenが違う証拠を要求するように見える。

**元の箇所**

> The notice is seen before submission and names the patent licence

**置換案**

> Section 1.11 requires the notice, including the reference to the patent licence, to be shown to the submitter at the place of submission before submission. Showing it does not by itself establish informed assent

**確認**　誰に、どこで、いつ、特許を含む何を示したかを確認し、同意の成立は別途判断すること。

**反対の見方**　seenが単に表示の意味であっても、原文と同じ動詞なら誤読が減る。

1.7 草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L121-L135) ・ [§10.1](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L531-L547) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L584-L612)

1.4 比較元　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L121-L128) ・ [§2.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L168-L182)

### ORDER17-0017　社員の提出署名を会社の署名と即断しない

優先度 B　｜　[K§3-21](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md?plain=1#L169-L169)　｜　Issue ・ PR ・ 差分

社員の権限と会社の権限がともにある投稿で、献呈の主体は複数でも§10.4の署名文の主語はsubmitter。会社名義の署名まで完了したかは別に評価する必要がある。

**元の箇所**

> So laws requiring a written licence, consent or specification may not be met.

**置換案**

> Where several persons authorised the submission, distinguish the submitter named in that signature sentence from each person applying the Dedication. Check Section 10.2 separately for adoption of a notice. Requirements for a written licence, consent or specification may still be unmet.

**確認**　§10.4で提出者と権限を与えた人を分け、§10.2の通知採用も確認先として残すこと。

**反対の見方**　代理による署名が有効な場合は結果が同じ可能性がある。

1.7 草案　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L62-L68) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L549-L578) ・ [§10.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L584-L612)

1.4 比較元　[§1.9](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L121-L128) ・ [§2.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L168-L182)

### ORDER17-0018　Stewardの交代を論じる前に原著作者による許可の文を示す

優先度 B　｜　[K17](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7.known-limits.md?plain=1#L111-L111)　｜　Issue ・ PR ・ 差分

役割を譲渡した後も§10.7の末文は文書の著作者を許可者として挙げる。誰が次版を公表できるかとは別に、原文の許可の出所を審査者が確認できるようにする。

**元の箇所**

> They are different layers, and a permission already given stays with the authors who gave it (agenda 111).

**置換案**

> Section 10.7 attributes the permissions in Sections 10.3 and 10.5 to the authors of the text. Distinguish the source of those permissions from the Steward’s ability to publish a new version under Section 10.5(c) (agenda 111).

**確認**　§10.5(c)の公表権限と§10.7の許可の出所が混ざらないこと。未解決の扱いは維持すること。

**反対の見方**　残る争いは著作者の同定であり、対象条文を示しても解決まではしない。

1.7 草案　[§10.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L580-L582) ・ [§10.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L614-L630) ・ [§10.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L632-L634) ・ [§10.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L636-L639)

1.4 比較元　[§16.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L669-L689) ・ [§16.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L691-L694) ・ [§16.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L696-L698)

### ORDER17-0019　自らも適用した承継人を献呈者から一律に外さない

優先度 B　｜　[1.7-3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L55-L57)　｜　Issue ・ PR ・ 差分

吸収会社が後日同じ作品に独自の表示を付けた。§1.3が否定するのは承継という事実だけで資格を得ること。1.7-47の限定と揃えたい。

**元の箇所**

> That a successor is not a Dedicator is stated here and has its effect in Section 7.2(a).

**置換案**

> Succession alone does not make someone a Dedicator. Section 7.2(a) addresses what binds a successor in that capacity.

**確認**　承継のみの場合と独立に適用した場合の二つを区別できること。

**反対の見方**　1.7-47を併読すれば補えるが、1.7-3だけを参照する読者もいる。

1.7 草案　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L62-L68) ・ [§7.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L433-L452) ・ [§10.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L549-L578)

1.4 比較元　[§1.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L84-L89) ・ [§2.8](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L190-L194)

### ORDER17-0020　間接的な出力への約束とプライバシーの許可を混同させない

優先度 B　｜　[1.7-9](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L85-L88)　｜　Issue ・ PR ・ 差分

二次的なモデル出力に献呈者の姿が現れた。§2.5(d)に当たる請求の一部をしない約束があっても、§6.4の権利を一括許諾する根拠はない。

**元の箇所**

> including against an individual Dedicator's own rights of privacy, publicity, or personality (Section 2.5(d)).

**置換案**

> subject to the limits of the relevant covenant. Section 2.5(d) can cover some claims of privacy, publicity or personality. It grants no permission under those rights (Section 6.4).

**確認**　当該請求が§2.5(d)の要件・例外を満たすかと、別に必要な使用許可を区別すること。

**反対の見方**　既存文もcovenantsと呼んでおり、用語を理解する人には重複となる。

1.7 草案　[§1.8](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L102-L106) ・ [§2.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L216-L255) ・ [§5.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L351-L370) ・ [§5.5](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L372-L380) ・ [§6.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L416-L421)

1.4 比較元　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L109-L115) ・ [§5.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L280-L322) ・ [§8.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L411-L425) ・ [§11.4](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L519-L530)

### ORDER17-0021　最小修正による許可の縮小に特有の上限を比較末尾に残す

優先度 B　｜　[9.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/CHANGES-ACD-1.7.txt?plain=1#L542-L543)　｜　Issue ・ PR ・ 差分

ある地域で独立した文だけを修正するとき、旧§15.2にも最小修正はあった。草案には許可が狭まる限度をその地域が必要とする範囲に限る別文もある。

**元の箇所**

> where ACD-1.4 spoke of a provision (Section 9.2).

**置換案**

> where ACD-1.4 spoke of a provision (Section 9.2). Both texts call for minimal reformation. Section 9.2 now expressly limits any narrowing of permissions on reformation to what that jurisdiction requires.

**確認**　分離の単位と、修正が許可を狭められる上限の二つを追えること。変更の方向を独断で変えないこと。

**反対の見方**　旧版の最小限という語の具体化とも読めるため、効果の増減は断定しない。

1.7 草案　[§2.7](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L267-L272) ・ [§9.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.7-DRAFT.txt?plain=1#L519-L524)

1.4 比較元　[§12.6](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L562-L564) ・ [§15.2](https://github.com/yutapr0117-design/portfolio/blob/9f5fea9397b78369070cef8580314f3633112db8/LICENSES/ACD-1.4.txt?plain=1#L609-L614)

## ACD 1.7 を審査で説明する前に

**最優先の検討事項は、既存の承認済みライセンスでは具体的に何が足りないか。** 無表示での配布だけなら選択肢は既にある。公有化、直接許諾、特許不行使、投稿者への事前告知を一緒に必要とする実際の配布者がいるかを調べる。必要性を支持する観察と反対する観察を同じ記録に残す。この資料に第三者の採用、実測結果、法律家の意見を創作していない。

### 1　代替案を先に試す

基準はOSIの[審査手順](https://opensource.org/licenses/review-process)の新規基準7と新規提出の比較要求。以下はリンク先の明文に絞った比較で、黙示の権利や特定国の効力は判断しない。

| 比較する承認済み文書 | 先に試す理由 | ACD草案でさらに説明が必要な差 |
|---|---|---|
| [0BSD](https://opensource.org/license/0bsd) と [MIT-0](https://opensource.org/license/mit-0) | いずれも利用や再配布の明文に通知維持の条件を置かない。短い | 通知不要だけでは説明が足りない。§2.3の特許と§2.5(b)の不行使が個別の案件で必要か。両者を混ぜない |
| [Unlicense](https://opensource.org/license/unlicense) | 公有化の意思と広いソフトウェアの利用をすでに表現する | 公有化が効くときにどの権利が残るか。残る権利についての独立の許諾、支配を欠く請求項の扱い、負担増を示す |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | 寄稿時点の組合せや必要な侵害に関する特許許諾がある | ACDの初収録時点と未収録時の仮定、無表示配布の必要性を示す。保護の広さを一律に比較しない |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | データや指定したより大きな作品に関する特許も扱える | 組合せを事前に列挙できるなら有力な選択肢。列挙できない事例と、予測可能性を下げる費用の両方を示す |
| [Apache-2.0](https://opensource.org/license/apache-2.0) §§1, 3–5 | 特許、再配布、寄稿の既定処理がある | §4.1の訴訟による許諾終了の扱い、§1.11の投稿前告知、寄稿が未収録のままの場面を比べる。Apacheの表示・特許訴訟規定を好む導入者の事情も記す |

**反証用の小さな実験**　配布者が、作品の複製を含むSDKと、複製を含まない推論モデルを同時に頒布する。権利者が実施可能な特許請求項を一件ずつ特定する。どの権利をどの行為に必要とするかを書き、まず上の既存文書だけで処理してもらう。次に草案で同じ作業を行う。独自機能が役に立たない場合、由来を証明できない場合、他者への支払が残る場合も結果に含める。追加負担に対する便益を示せなければ、必要性の主張を保留する。

訓練上の特徴に関する試問　・　上流からの権利範囲　・　組合せの基準時

### 2　新規ライセンス基準ごとの反対質問

Nは[公式ページ](https://opensource.org/licenses/review-process)の新規基準の順。合否の採点ではない。

| 番号 | 審査で想定する問い | 提示する資料・残る弱点 |
|---|---|---|
| N1 | 適用者を変えると文言の効果まで変わらないか | 個人、法人、代理投稿者、承継人に同じ事実を当てる。§10.5(c)のSteward例外は規約文書に限定されるが、許諾能力の差は残る。0018 |
| N2 | 献呈者だけが構造的に有利になる場面はないか | 免責対象、独立のサービス規約、受領後の複製の利用を対比。再配布するだけの人の免責を自動で保証しない。1031 |
| N3 | 曖昧さで実際の利用許可が変わるか | 同じ事実に狭い読みと広い読みを当て、差の出る行為を列挙。OSD上の自由が保たれても重要な曖昧さは別途検討。0002 |
| N4 | 長い従属節や代名詞が対象を隠していないか | §4.1の例外と§7.2の修飾先を初見の人に言い換えてもらう。説明で補えても規約本文の読みやすさは独立に評価。0012 |
| N5 | 全ての適用形態でOSDを維持できるか | 一部指定、代理、作品と規約文書の同梱、別規約の上流部材を分ける。サンプルの通過から全称命題を導かない。0932 |
| N6 | 採用者は今すぐ約束を履行できるか | 管理団体の識別、投稿例外台帳、登記署名、譲渡条件を模擬運用。現実の担当者・費用・権限を別に確認。1696 |
| N7 | 既存の選択肢で満たせない必要は何か | 第1節の実験に第三者の具体的な結果を添える。現時点では仮説 |
| N8 | 文書が単独で完結するか | 説明資料、FAQ、テスト、外部規約を取り去っても同じ権利義務が読み取れるか。§1.1と§10.7を対照 |

### 3　Open Source Definitionとの対応

[OSD原文](https://opensource.org/osd)のうち、新規提出でも3・5・6・9を特に明示するよう求められている。下記は確認事項。提出者による適合宣言は含まない。

| OSD | 草案 | 実物で確認すること |
|---|---|---|
| 1 再配布 | §§2.2, 4.2–4.3, 5.4(c) | 有料の混載と無償の再配布を試す。提供代金と許可の対価、先行委託先の権利を分ける |
| 2 ソース | §§2.2, 4.2 | ソース配布を許すことと、実際に改変に適したソースを入手できることを別に確認 |
| **3 派生物** | §§2.2, 4.3 | 改変版を同条件で再配布する。集合物と派生物、adaptationの解釈が割れるE94も記載 |
| 4 原作者のソース | §§2.2, 6.2–6.3 | 改変ソースとそのビルドを配布。虚偽の推奨表示の例外を改変禁止にしていないか |
| **5 人・集団** | §§1.4, 4.2, 7.2 | 個人、企業、機械の運用者に対する制限を点検。権利を渡す側の立場と区別 |
| **6 分野** | §§1.9, 2.2, 3.1, 4.2 | 営利、教育、学習を同じ基準で扱う。学習の明記をほかの利用への制約にしない |
| 7 権利の承継 | §§2.4, 4.2, 7.4 | 二次取得者が追加契約を要するか。法律上の承諾、受益者資格、直接許諾を分ける |
| 8 製品からの独立 | §§1.2, 2.4, 10.2 | 一ファイルを別製品へ移す。自作の追加部分を意図せず献呈しないかも検討 |
| **9 他のソフトウェア** | §§4.2–4.3, 5.5–5.6 | 同梱した独立プログラムに条件が波及しないか。作品の複製が埋め込まれた場合は別記 |
| 10 技術中立 | §§1.11, 2.2, 4.2, 10.4 | Web以外の投稿経路でも告知を示せるか。利用の条件として特定画面を要求していないか |

### 4　提出準備で残る作業

- 実際に審査を求める版の本文、固有名、識別子の状態、採用プロジェクトの有無、管理者・自然人の提出者と連絡先をその版で確認する。1.6の適用実績を1.7の採用実績に数えない。
- 審査用本文を平文で確定し、修正が必要なら[OSIの審査手順](https://opensource.org/licenses/review-process)に従う。審査中の文面の無断差し替えは避ける。各国法による留保と法律家による起草・レビューの有無を正確に伝える。優先して法的に確認するのは、§2.5(d)の先行許諾、§7.2の対抗力、§10.4の権限と成立時点。
- [2026年9月9日の運営側告知](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/attachments/20260909/098b6d98/attachment.htm)では、AI生成の投稿や投稿者自身による十分な確認が問題になっている。このZIPは内部用。大量のAI原稿をリストに転送せず、現行の[行動規範](https://opensource.org/codeofconduct)と投稿条件を確認した上で、責任を持つ人が必要な根拠を選び、自分で説明し、質問に答える。告知だけからAI関与のある規約の一律不承認を推定しない。

根拠は上記のOSI公式資料と、[参照コミットの規約・説明資料](https://github.com/yutapr0117-design/portfolio/tree/9f5fea9397b78369070cef8580314f3633112db8/LICENSES)。記載は2026年12月25日時点の作成者の読み。OSIの公式見解、法的助言、提出文案のいずれでもない。
