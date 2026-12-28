# GRANT17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `d0139f7f0016fe6a…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 先に読む28組

0001〜0021 は比較表・解説への変更、0022〜0027 は別紙、0028 は検証コード。P0 は本資料内の確認順を示す。リポジトリの内部審査での重大度ではない。

### GRANT17-0001　選択式の3案でUPLまで終了条項ありと読める

§1.133の前の表はUPLに終了の定めがないと記す。選択式の行は3本に一律に終了が付くと述べており、比較結果が表の位置で変わる。

明示の特許許諾を選んだ場合の条件と終了理由を三者別に記す。

P0 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第405行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L405)

### GRANT17-0002　併用したときに残る条件を権利ごとに分ける

同じ人が0BSDとUPLを独立に提供した。両方を受け取るだけで、UPLに終了条項が生まれるように読める。

二つの許諾を個別に頼れるという仮定を先に置き、特許の根拠にした文書ごとに確認する。

P0 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第406行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L406)

### GRANT17-0003　モデル販売で指定ファイルだけを十分条件にしない

§1.135のP4販売セルは一覧への記載だけで肯定し、将来モデル一般を除外する。§1.136のR6が留保した寄与と版指定が抜ける。

対象物の種類、指定、寄与、請求項の射程を順に確認する。

P0 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第501行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L501)

### GRANT17-0004　同じモデルの製造にも指定と寄与の検査を適用する

販売のP4行では指定先に含まれる余地を残すが、製造行は全て外す。許諾の動詞が異なるか、対象が異なるかを固定する必要がある。

販売行と同一モデルを置き、製造行にもLarger Workの分岐を加える。

P0 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第499行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L499)

### GRANT17-0005　通知条項の存在と、販売物についての発動を分ける

Larger Workの資格を仮定しても、受け手にSoftwareの複製や重要部分が渡ったかは別の事実。モデル単独の販売とソース付き配布を分けないと、通知の実益を過大に見積もる。

UPLの条件が何を対象にしているかと、§1.133の別途のコピー配布を併記する。

P0 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第511行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L511)

### GRANT17-0006　審査者用のUPL比較で販売物の内訳を明示する

説明は対象指定を丁寧に扱う一方、最終文から通知が常にモデル販売に付くと誤読できる。1.4向けの表に1.7の主張を混ぜず直せる。

通知対象と、指定された上位作品との区別を英語で追記する。

P1 のPR案 ・ 個別差分 ・ [LICENSES/REVIEWERS.md 第86行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/REVIEWERS.md?plain=1#L86)

### GRANT17-0007　Apacheの終了対象を当該Workの特許許諾に絞る

設例は別件でDを訴えたとしか言わない。取消しの対象が著作権や別製品にまで及ぶようにも読める。

対象となる侵害主張、提起日、終了する許諾の種類を同じセルで示す。

P0 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第355行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L355)

### GRANT17-0008　出力にWorkの写しがある場合をApacheの比較から落とさない

学習結果と呼ぶだけで、その中にある提供済みコードまで一律に範囲外とすると、1.7 §1.8との比較で異なる単位を使うことになる。

独立の出力と、含まれるコードについての行為を分ける。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第36行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L36)

### GRANT17-0009　投稿時の既定条件とApacheのContributor成立時点を分ける

取り込まれなかったパッチを想定する。§5で提出条件が決まることと、§3で当該提出者が特許許諾をする主体となることは別の問い。

Apache §1の採用要件と別契約の留保を既存の対照表に補う。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第530行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L530)

### GRANT17-0010　別の不行使誓約への参照を実際の比較行に合わせる

§1.135が指す⑥の見出しは基準7の評価。0BSDに別の誓約を足す提案が実際に載るのは③の表。加えて不行使と積極的許諾の効果を同一視しやすい。

③へ誘導し、代替策に必要な事実を並べる。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第513行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L513)

### GRANT17-0011　買い手が受ける許諾を§8.4の実際の動詞で示す

§1.135はusingを逐語の形で掲げる。1.4 §8.4の列挙はuse。買い手の行為に届くための因果の限定も記録したい。

動詞を原文に合わせ、1.4で必要な特徴の由来を戻す。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第512行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L512)

### GRANT17-0012　Rが選んだ学習法と作品が教える学習法を区別する

P1をRが選んだというだけでは、Workがその更新則を教える可能性を除けない。P2との境界が重なる。

P1の除外を支える前提を該当セルに明記する。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第498行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L498)

### GRANT17-0013　モデル構造の由来とUPLの対象指定を別軸に置く

P3が元の内容と無関係でも、指定済みのLarger Workを覆う特許かは決まらない。

ACDの因果要件をUPLに持ち込まず、指定・寄与済みのモデルに別の請求項がある反例を残す。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第502行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L502)

### GRANT17-0014　P3の製造行にも上位作品を覆う特許の可能性を残す

同じP3でも、対象が上位作品として定まるときは、製造と販売の両行を同条件で評価する必要がある。

製造の対象とされた物を明記し、CERNでの必要性を独立に示す。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第500行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L500)

### GRANT17-0015　製品であることだけでCERNの出力許諾を肯定しない

出力がProductであっても、提供されたCovered Sourceの権利行使に必須でない請求項がある。

Product判定と§6.1の必然性を一つのセルに書く。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第503行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L503)

### GRANT17-0016　CERNの無効・執行不能確認を終了の例に加える

無効の確認だけを求める場面で、侵害の訴訟だけを探すと終了経路を一つ落とす。

対象となる特許と終了する権利の範囲を§6.2に合わせる。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.gap-measurements.md 第506行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.gap-measurements.md?plain=1#L506)

### GRANT17-0017　既存3本を選ぶ条件に対象請求項の確認を加える

通知を許容できるという事情だけで、3本のどれもが特定の請求項を許せることにはならない。

選択に必要な行為、組合せ、合意、終了の点検を英語で示す。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.0.comparison.md 第89行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.0.comparison.md?plain=1#L89)

### GRANT17-0018　合併前からDが支配した買い手の特許を除外しない

買い手が元から保有し、Dが合併前に自由に許諾できた特許を想定する。前文はDの支配を認めるが、次文のunless節は買い手自身の適用を必須に見せる。

合併だけでは広がらないという結論を保ちつつ、別の主体による既存の許諾を留保する。

P0 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.7.known-limits.md 第144行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md?plain=1#L144)

### GRANT17-0019　出力から作った物の取得者にどの約束が届くかを限定する

出力から製造した機器を受け取っても、機器に使う全特許の不行使が約束されたとはいえない。§7.4の受益者と§2.5(b)の対象請求項を分ける。

取得物、該当請求項、契約上の幇助例外を示し、§2.3の許諾と混同しない。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.7.known-limits.md 第87行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md?plain=1#L87)

### GRANT17-0020　「学んだ」の証明を教示・体現の例にも要求しない

同じ特徴がコードに実装済みの場合と、混合訓練だけから生じた場合とで、必要になる事実が異なる。

§2.3(b)の別経路と証明責任の留保を既知の限界に併記する。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.7.known-limits.md 第107行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md?plain=1#L107)

### GRANT17-0021　混合学習の明記と旧版に対する純増を区別する

1.4は一部でも内容から生じた場合を含む。新しい文が混合学習に言及するだけで、従前受け取れなかったものを特定したとは言えない。

§1.7-19の方向評価を残し、その評価に必要な反実仮想を説明する。

P1 のPR案 ・ 個別差分 ・ [LICENSES/ACD-1.7.known-limits.md 第115行](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7.known-limits.md?plain=1#L115)

### GRANT17-0022　別作品への通知で古い寄与の組合せ範囲が変わるか

§2.3末段のonlyを人単位で読むと、昨日の寄与Pに対する限定が、今日の無関係な作品Wの公開だけで消え得る。既知の限界§2項27に対応する。

組合せ限定の単位を寄与に移す英文を別紙で検討する。

設計 のPR案 ・ 個別差分 ・ [1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt)

### GRANT17-0023　上流が条件付き再許諾だけを認める場合の一案

§2.2とLH-135では、Dだけが上流から権利を得ていると、条件付きの権利が下流へ渡る読みと、何も渡らない読みが残る。新規基準3で実質差になり得る。

上流条件を下流へ取り込まない方を選ぶ試案を比較する。

設計 のPR案 ・ 個別差分 ・ [1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt)

### GRANT17-0024　§4.1の例外を受領者・献呈者・承継人で読み分ける

既知の限界§2項16のとおり、承継人がDedicatorでないときに§7.2が独立の例外かで読みが割れる。

§4.1第1文だけの代案を示し、例外と無終了を別に検証する。

設計 のPR案 ・ 個別差分 ・ [1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt)

### GRANT17-0025　先行契約で必要な幇助を自らの請求と切り分ける

§2.5(b)末尾の例外を要約すると、先行する契約があればD自身も自由に権利行使できるように読まれやすい。

既存の例外だけを短い二文で説明し、適用後の契約変更を除く。

設計 のPR案 ・ 個別差分 ・ [1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt)

### GRANT17-0026　既存の短い許諾で足りる条件を審査者に先に示す

無表示で配れることだけなら0BSDやMIT-0との違いが見えない。特許許諾の有無だけなら別の選択肢もある。

具体的なソフトを起点に、差が消える対照例と残る仮説を1ページで提示する。

審査 のPR案 ・ 個別差分 ・ [1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt)

### GRANT17-0027　採用の実例と仮想テストを同じ件数にしない

テスト数を第三者プロジェクトの需要と読み替えると、審査で必要性を再検証できない。

1件の実例が揃った時だけ埋める記録を作る。

審査 のPR案 ・ 個別差分 ・ [1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt)

### GRANT17-0028　通知の不備を全て特許許諾の即時終了に変換しない

同じ事実を渡しても比較表の行によって不備、失効、未取得を取り違えると、草案の利点を過大に示す。

5本の明示条件を分類する検証用スクリプトを追加し、請求項の評価は手で付与した仮説として分離する。

検証 のPR案 ・ 個別差分 ・ [1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt)

## 別作品への通知で古い寄与の組合せ範囲が変わるか

GRANT17-0022 · OpenAI Codex (ChatGPT) · 未採用の検討資料 · 2026-12-27 JST

### Section 2.3, last paragraph · replacement for discussion

> For each Contribution to which the Dedicator applies this Dedication only under Section 10.4, paragraph (a) counts only combinations with the material that Contribution was submitted for inclusion in, as that material stood at first inclusion or, if never included, at submission. Applying this Dedication separately to other material does not change this limit.

§1.3 と §1.12 の素材単位を踏まえる。設計上は P だけの判断を保ちたい。別作品 W の公開だけで P の範囲を拡大する読みを捨てるため、その読みに依拠する受け手の保護を縮め得る。

同一の P にも独立に適用した場合は only の外。半分だけに直接適用した場合は、その半分が独立の Contribution かをなお決める必要がある。未解決なら採らない。§2.3(b) には組合せ制限を広げない。Apache §3 の提出先と BSD+Patent の追加時点も同じとは仮定しない。

参照　[1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt) ・ [Apache-2.0](https://opensource.org/license/apache-2.0) ・ [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) ・ [OSI審査基準](https://opensource.org/licenses/review-process)

## 上流が条件付き再許諾だけを認める場合の一案

GRANT17-0023 · OpenAI Codex (ChatGPT) · 未採用の検討資料 · 2026-12-27 JST

### Section 2.2 · candidate addition after the last sentence

> This Section does not grant a sublicence to the extent that granting it would require imposing on You a term that this Dedication does not impose. This sentence leaves intact any permission You have from another source.

影響が大きい案。上流が D だけに表示義務付きの再許諾を認めたときは、この経路では受領者に許諾が届かない。上流から直接受けた許しの条件はそのまま働く。D 自身の持つ権利は残す。上流への支払を伴う場合は元の末文も必要。

比較する反例は、D が自分で明示できる表示と、下流が将来にわたり保持することを求められる表示。前者を一律に外さない。§§2.5(a), 4.1, 5.1, 6.1, 9.1 との整合を点検し、受け手の権利が失われる側を変更一覧へ出す。

参照　[1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt) ・ [MIT](https://opensource.org/license/mit) ・ [OSI審査基準](https://opensource.org/licenses/review-process)

## §4.1の例外を受領者・献呈者・承継人で読み分ける

GRANT17-0024 · OpenAI Codex (ChatGPT) · 未採用の検討資料 · 2026-12-27 JST

### Section 4.1 · first sentence only

> This Dedication imposes no condition, obligation, or restriction upon You in respect of Covered Material except (a) in Your capacity as a Dedicator, (b) to the extent Section 7.2 binds You, or (c) as Section 8 states.

Keep the existing second sentence. This option treats the three exceptions separately. A buyer of a right can be bound to the extent stated in Section 7.2 without becoming a Dedicator. A buyer of an ordinary copy does not enter that category merely by buying the copy.

§7.2 に該当するが Dedicator ではない買い手の不利益を明示する。§8 の免責を新しい使用条件と読ませないこと、§9.1 の役割の限定と両立することを確認する。

参照　[1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt) ・ [Apache-2.0](https://opensource.org/license/apache-2.0) ・ [OSI審査基準](https://opensource.org/licenses/review-process)

## 先行契約で必要な幇助を自らの請求と切り分ける

GRANT17-0025 · OpenAI Codex (ChatGPT) · 未採用の検討資料 · 2026-12-27 JST

### Section 2.5(b) · alternative explanation for reviewers

> Suppose D may enforce a claim owned by P. The final sentence allows assistance to P only as required by a contract D made before applying the Dedication, on the terms in place at application. That exception does not authorise D to assert the claim on its own account.

将来の契約変更で義務に加えた行為にはこの説明を使わない。D が請求項を所有する反例、単に証人協力を依頼された反例、D に執行権がない反例でも試す。§8.2(c) の法令による要求と契約上の要求は別に記録する。

参照　[1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt) ・ [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) ・ [OSI審査基準](https://opensource.org/licenses/review-process)

## 既存の短い許諾で足りる条件を審査者に先に示す

GRANT17-0026 · OpenAI Codex (ChatGPT) · 未採用の検討資料 · 2026-12-27 JST

### A testable reason to consider a new licence

A developer ships a parser with a worked example of a scheduling rule. A recipient trains a code generator on the source. A generated tool implements that rule without copying the parser. Assume a claim controlled by the developer covers that implementation and that the tool qualifies as a Result. The proposed benefit is an express route from the illustrated feature to a downstream use, without requiring a list of future tools. It is a hypothesis about this draft.

If the user needs only permission to share the parser without attribution, test 0BSD or MIT-0 first. If the claim is essential to the original contribution, look at Apache-2.0 and BSD+Patent. If the user merely processes the original software, Blue Oak may already cover more. Test UPL with an actual designation and contribution. Test CERN-OHL-P against necessary infringement and applicable notices. Compare a separate undertaking, including who may rely on it after a transfer.

**What would change the recommendation?** A real release that can use an existing licence on acceptable terms weakens the case. A dated decision declining each feasible alternative for a concrete downstream act would strengthen it. No such decision is asserted here. No claim is made about the validity of any patent or adoption by another project.

参照　[1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt) ・ [0BSD](https://opensource.org/license/0bsd) ・ [MIT-0](https://opensource.org/license/mit-0) ・ [UPL-1.0](https://opensource.org/license/upl-1.0) ・ [BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0) ・ [Apache-2.0](https://opensource.org/license/apache-2.0) ・ [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) ・ [CERN-OHL-P-2.0](https://opensource.org/license/cern-ohl-p-2.0) ・ [OSI審査基準](https://opensource.org/licenses/review-process)

## 採用の実例と仮想テストを同じ件数にしない

GRANT17-0027 · OpenAI Codex (ChatGPT) · 未採用の検討資料 · 2026-12-27 JST

### ソフトウェア一件の選定記録

非規範。未記入。実在するプロジェクトの同意があり、公開できる資料がある場合だけ追記する。非公開の権利情報は収録しない。

| 項目 | 現状 | 記録に必要なもの |
|---|---|---|
| ソフトと版 | 未確認 | 配布URL、リリース日、変更用のソース |
| 立場 | 未確認 | 自己適用・独立採用・検討のみの区別と確認日 |
| 対象の行為 | 未確認 | 第三者が再現できる処理と、配布した物の中身 |
| 必要な権限 | 未確認 | 誰が許せるか、機能がどこに由来するか、未確認点 |
| 既存の候補 | 未確認 | 最も近い既存本文、そのままで足りた条件、断念した条件と根拠 |
| 代替策 | 未確認 | 別の誓約、指定ファイル、表示を残す案、費用の比較 |
| 判断 | 未確認 | 選択者による公表済みの理由。ACDを選ばなかった結論も保存 |
| 法的確認 | 未確認 | 誰が何版のどこを確認したか。起草者とレビュー者を区別 |

承認申請の有無や審査機関の見解は独立した記録とする。採用のない場合はないと記載し、仮想例を流用しない。

参照　[1.7草案](https://github.com/yutapr0117-design/portfolio/blob/a4af37d460c2ace86cc202774a16c25f1bd48aa7/LICENSES/ACD-1.7-DRAFT.txt) ・ [OSI審査基準](https://opensource.org/licenses/review-process)
