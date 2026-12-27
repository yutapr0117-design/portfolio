# PORT27 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-27）／元の zip の sha256: `97e8e3ec98c4f37a…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## 1.7への移行で先に確認する3点

OpenAI Codex（ChatGPT・AI生成）　／　審査準備用メモ

### 1　比較する条件を途中で替えない

0002 と 0003 は一緒に読む。提出資料のB.0第4項と参考資料の第1節が挙げる組合せは、モデルや出力に届く特許許諾、通常の受領者に条件を課さないこと、献呈者が文書の下でその許諾を終了できないこと。参考資料の第2節と審査者向けの要約はデータベース権を三条件の一つに数えている。既存の一本で足りるかを比べる際は、いずれの資料でも同じ三条件で検証する。データベース権を明示する価値は別に説明できる。

0013 のモデル販売を例に、現実の利用者が必要とする条件を確かめる。以下は証拠を集める欄で、実績は未確認。公開できる事例がなければ仮例と明記する。

| 証明したいこと | 残す記録 | 主張を取り下げる例 |
|---|---|---|
| 同じ成果物に許諾が届く | 成果物の識別子、含まれる複製、取引と行為者 | 学習を実行できれば十分で、成果物を販売しない |
| 特許の対象となる機能が該当する | 請求項ごとの許諾権限、該当行為、機能の由来を示す技術資料 | 単に評価に使っただけで、必要な関係を示せない |
| 条件の有無が選択を変える | 実際に配る物と、その場合に発生する条件、その条件を満たせない理由 | 通知義務が発生しない配布、又は通知で支障がない案件 |
| 終了規定の差が選択を変える | 誰のどの行為で、どの許可が終わり得るか | 比較対象にも該当する終了事由がない |
| 一つの文書である必要がある | 同じ行為を既存許諾と追加許諾で処理した記録 | 追加許諾で足り、管理費用にも差がない |

### 2　1.4の特許例を1.7に読み替える

0001 は参考資料の移行注を直す。草案の§2.3(b)を説明するときは、作品が機能を教える、体現する、内容から抽出する、内容から学習する、という四経路を検討する。単に処理したことでは足りない。機能の由来に加え、§1.7と§2.3の許諾権限、§1.8の複製の除外も調べる。許諾が届かない場合も、§2.5(b)の不行使が及ぶかは別に検討する。

同様に、旧版の無条件性を説明する短文を移す前に、1.7の§4.1が挙げる立場、§7.2の拘束範囲、第8節を区別する。OSD 3・5・6・9については、改変物の同条件配布、人と役割の区別、用途、独立した同梱物への影響を、同じ例に当てて調べる。立場ごとの約束が通常の利用者に及ぶと読めるなら、説明を足すだけで解消できるかを再検討する。

### 3　版を明示した旧引用を守る

0004 の対象は条番号変換ツール。FAQ-2.md L406には現行の説明と1.0の番号が並ぶ。試作表の下で従来の処理は括弧内まで移す。修正案では、その番号は残し、外側だけを移す。再現した14例 のうち第4列は変更前の変換先。新しい分類だけで法的な意味の一致は判断できない。

- 0005 は比較資料の有無を訂正する。1.0からの一覧は公開討議との差、1.4からの一覧はリポジトリ内の比較、1.6からの一覧は直前の確定本文との違いを示す。
- 0011 と 0012 は共有持分と寄稿の時限に絞る。旧版から効果に差が出る二つの変更について、要約から抜けやすい条件を補う。

### 審査基準と比較の原典

[Open Source Definition](https://opensource.org/osd) の番号は OSD で、[新規ライセンスの審査基準](https://opensource.org/licenses/review-process) の順は「審」で表す。審1は再利用、審2は許諾者の優遇、審3は重大な曖昧さ、審4は明瞭さ、審5は適用の各形態、審6は履行可能性、審7は既存の許諾で埋まらない必要性、審8は完全な本文。各案が付けた番号は検討の入口で、違反の認定ではない。リポジトリ独自の投票や期間をOSIの要件に含めない。

比較に使う本文は [0BSD](https://opensource.org/license/0bsd)、[Blue Oak](https://opensource.org/license/BlueOak-1.0.0)、[UPL](https://opensource.org/license/upl-1.0)、[BSD+Patent](https://opensource.org/license/bsd-2-clause-patent)、[CERN-OHL-P](https://opensource.org/license/CERN-OHL-P-2.0)。5件は反証に役立つ例で、現行の承認済み全件に対する網羅調査は行っていない。

## PORT27　先頭の28組

OpenAI Codex（ChatGPT・AI生成）　／　2026-12-27　／　内部検討用

### PORT27-0001　申請理由の特許例に「体現」と「抽出」を戻す

§1末尾の移行注は teaches と learned の二経路だけを挙げている。実装が機能を体現する場合やデータから抽出した場合が抜け、権限の確認もない。

移行注を草案§§1.7、1.8、2.3(b)に合わせる。1.4を扱う本文と許諾例を維持し、変更一覧の拡張側と限定側を併記する。

変更元　[L67–67](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L67)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　権限を欠く保有者、単なる評価、複数資料からの学習、原文を含む出力を区別できる。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L67)

### PORT27-0002　比較表と申請理由で同じ反証を受け入れる

参考資料の§1は終了条項を比較するが、§2ではデータベース権に入れ替わる。さらに§2の表題は1.0、比較表の対象は1.4である。

比較の三条件を§1と提出資料B.0の第4項に揃えた。データベース権の明示は設計理由に残す。

変更元　[L271–282](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L271-L282)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　同じ既存許諾が三条件を満たす仮定で、明示的な抽出の語がなくても新設の主張を撤回できる。見出しへのリンクは別途点検する。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L271)

### PORT27-0003　審査者向けの冒頭・反論表・新規基準7を揃える

審査者の読む順番によって、三条件のうち一つが終了の有無からデータベース権の明示に変わる。

三か所で同一案件の特許範囲、受領者の条件、献呈者による終了を比較する。CERNの反例、追加許諾で足りる可能性、件数の根拠は残す。

変更元　[L51–56](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/REVIEWERS.md#L51-L56)、[L285–285](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/REVIEWERS.md#L285)、[L303–303](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/REVIEWERS.md#L303)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　同一の既存許諾を三か所に当て、同じ結論に達する。1.7へ移すときは§4.1の例外を再点検する。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/REVIEWERS.md#L51)

### PORT27-0004　旧版を後ろや括弧内で示した参照を置換から守る

FAQ-2.md L406の「1.0: Section 1.3」と審査資料の「§1.2 in 1.0」は、1.4の番号と同じ形を持つ。試作表で13冊を分類すると14か所が自動変換の対象になった。

in / from と版番号、括弧内の版ラベルを認識し、個別ラベルのある版を優先する。from は開始版。

テスト用の map と既存関数を使い、上書きせず検証する。実例は review/protected.tsv に収録。版番号に似た数値の文脈には手確認が残る。

**確認**　既存回帰テストと5つの変換例を通す。古い参照だけを保護し、直後の無指定の通常参照は変換する。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/.github/scripts/renumber_refs.py#L230)

### PORT27-0005　段6bの資料にある「まだ無い」を解消する

§0eは1.0との差をこれから作ると案内する。現にある草案の71項を取り落とし、1.6の表から作り直すおそれがある。

1.0を基準にした草案の所在を示し、正式版選択後の再照合を明記する。

変更元　[L120–120](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/SUBMISSION-MATERIALS.md#L120)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　1.0からの71項、1.4からの63項、1.6からの短縮記録を取り違えない。送付可とは扱わない。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/SUBMISSION-MATERIALS.md#L120)

### PORT27-0006　規則の改定を検討する先を凍結済みの1.6から移す

提出準備の冒頭で1.6を適用版とした直後、改定を取り込む作業先にも指定している。

取り込み先を草案1.7へ更新し、外部規則を確認する契機はそのままにする。

変更元　[L27–27](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/SUBMISSION-MATERIALS.md#L27)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　1.4の提出指定、1.6の適用、1.7の作業先が三つとも残る。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/SUBMISSION-MATERIALS.md#L27)

### PORT27-0007　審査者向け資料の冒頭で適用版と草案を識別する

canonical-refは1.5が適用中と読める。本文にある1.6への切替と一致しない。

適用履歴を日付で区切り、1.7は草案と明示する。

変更元　[L6–6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/REVIEWERS.md#L6)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　1.4の提出指定を維持し、1.6の適用開始が本文と同日になる。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/REVIEWERS.md#L6)

### PORT27-0008　FAQ第2冊だけ適用履歴が1.5で止まる箇所を揃える

第1冊は1.6に更新済みだが、第2冊の典拠欄は1.5までで、回答の基準版を取り違えやすい。

第2冊の適用履歴だけを更新する。

変更元　[L6–6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/FAQ-2.md#L6)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　両冊の回答の条番号が引き続き1.4を指す。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/FAQ-2.md#L6)

### PORT27-0009　OSD 5の役割比較を1.7の寄稿経路まで延ばす

役割による差の検討が1.6で止まる。寄稿への合意事項と、組合せ特許における寄稿だけの人の扱いは別の問いである。

寄稿時の条件、特許の組合せ相手、文書の管理者の三点を分けて照合する注を足す。

変更元　[L177–177](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L177)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　同じ人が直接適用もした場合と寄稿だけの場合で比較し、処理結果の(b)まで組合せの限定を移さない。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L177)

### PORT27-0010　ソフトウェアの実例と1.7の採用実績を分ける

§3dの版切替後も残る説明は、草案の適用済み実例を示すようにも読める。

リポジトリがソフトウェアを含むこと、適用中の版、後継版の利用実績を分ける。

変更元　[L313–316](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L313-L316)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　草案§2.2と§1.8はソフトへの適用可能性に使い、1.7の採用件数に加えない。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L313)

### PORT27-0011　共有持分の例外が終わる相手も逐条表に書く

逐条表の左欄は移転先しか記さない。§2.1には他の共有者全員が適用または拘束されたときに例外が終わるという二つ目の判断がある。

移転先と終了判定の母集団の双方でco-ownerを確認する。

変更元　[L25–25](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L25)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　他の共有者は全員適用済み、非共有の利用許諾先だけが未参加という例を通す。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L25)

### PORT27-0012　守秘義務がない代理人への交付を初回提供と混同させない

時限を説明する括弧内は守秘だけを挙げる。§10.2は他者のための受領も区別している。

通知付きで代理でも守秘下でもない相手への提供という条件を補う。

変更元　[L54–54](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L54)。対象の行だけを変更し、草案、凍結本文、提出対象の指定は維持する。

**確認**　本人の代理で保管する一人への交付と、独立した一人への通知付き交付の時点を別にできる。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L54)

### PORT27-0013　新設理由を同一の販売案件で反証できるようにする

三つの異なる案件から利点を集めても、一つの代替許諾で足りない理由にはならない。

未採用の検討資料を追加する。

仮例　Dのコードを処理したRが、独自に学習した機能を持つモデルをBへ有償譲渡する。Dの請求項Pがその販売またはBの実施で侵害されると仮定する。Dの許諾権限、当該機能の由来、原文の複製の有無、売買の対象、Bへの直接許諾を別々に記録する。

反証　既存の一本で同じ機能、同じ販売、同じ買い手、必要な無条件性と存続を満たせば新設の根拠を取り下げる。追加許諾で足りるなら、一本化する運用上の理由を別に実証する。実在の案件は未確認。

**確認**　学習の許可だけで足りる案件や元の特徴を示せない案件を成功例に数えない。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)

### PORT27-0014　0BSDに短い特許許諾を足せば足りる場合

単体に明示的特許条項がない事実だけでは、追加許諾で代替できるという反論が残る。

未採用の検討資料を追加する。

追加文を仮定し、機能の由来、売る行為、買い手の実施、非終了、特許の移転時の扱いを同じ表で確認する。不行使の約束だけか、許諾そのものかを区別する。

[OSI掲載の 0BSD](https://opensource.org/license/0bsd)

**確認**　同等なら法的効果の独自性を主張しない。別文書の管理費は実測欄に移す。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)

### PORT27-0015　Blue Oakの学習時の広さと販売後の通知を分ける

コードを処理する段階と、その複製を含まないモデルを売る段階で、比較対象の適用根拠が変わる。

未採用の検討資料を追加する。

Patentでソフトを使う行為、Acceptanceで合意、Noticesでソフトの一部のコピーの受渡しを別に記録する。コピーがない仮定で通知を当然視しない。Excuseは書面の通知と是正措置を確認する。

[OSI掲載の BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0)

**確認**　学習方法だけの請求項ならBlue Oakの方が広くなり得る。モデル販売を同じ許可で処理できるかは別途保留する。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102)

### PORT27-0016　UPLの指定済み製品を不利な比較から外さない

将来の未特定のモデルだけで比べると、製品をあらかじめ特定できる導入先に不公平になる。

未採用の検討資料を追加する。

lrgrwrks.txt にソフトウェアとして対象を指定でき、当該許諾者が寄与した場合を先に試す。未特定の出力については別行に置く。通知の検討はSoftwareの写し又は実質的部分の有無から始める。

[OSI掲載の UPL-1.0](https://opensource.org/license/upl-1.0)

**確認**　指定した製品で必要十分ならACDの優位例から外す。単なるリスト記載だけで全請求項に及ぶとはしない。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)

### PORT27-0017　BSD+Patentの寄稿時点と初収録時点を分ける

どちらにも結合に関する限定があるが、時点が似るだけでは同じ範囲とはいえない。

未採用の検討資料を追加する。

寄稿単体と寄稿が加えられた時点での結合について必要な侵害を試す。草案は§10.4のみの適用者について(a)の初収録時と不採用の送信時を分ける。再配布条件はソースとバイナリごとに記録する。

[OSI掲載の BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent)

**確認**　組合せの範囲とResultに関する(b)を混ぜず、同じ処理系の必要な行為ごとに不足を記録する。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)

### PORT27-0018　CERNのProductにモデルが入る読みを先に試す

モデルを名指ししないことだけから、競合する許諾が届かないとは言えない。

未採用の検討資料を追加する。

§§1.2–1.5のSourceやProductに入る仮定を強い反例に採る。§6.1で必要な侵害、§4で通知へのアクセス、§6.2で対象となる提訴を確認し、草案§2.3と§4.1に当てる。

[OSI掲載の CERN-OHL-P-2.0](https://opensource.org/license/CERN-OHL-P-2.0)

**確認**　届く読みと届かない読みを併記する。提訴の種類を確認せず全訴訟で終了すると書かない。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294)

### PORT27-0019　結果に含まれる写しを別に判定する

出力に一行のソースが残った場合、写しと出力全体を同じ分類にしてしまう可能性がある。

未採用の検討資料を追加する。

置換元　a copy contained in a Result

英語案　a copy within an otherwise qualifying Result

語数差　1 語（空白区切り）。この断片は内部の比較案。採決済み本文には適用しない。

**確認**　全量複製にも残部があると誤認させるなら見送る。コピーだけの出力と要約に引用がある例を照合する。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102)

### PORT27-0020　処理の出発点になっただけの事実を限定する

処理に使ったことと機能の由来を認定することが混ざりやすい。

未採用の検討資料を追加する。

置換元　A feature is not learned or extracted from the Work merely because

英語案　A feature is not learned or extracted from the Work on the sole ground that

語数差　3 語（空白区切り）。この断片は内部の比較案。採決済み本文には適用しない。

**確認**　列挙した二つの事情だけがそろったときも由来を証明できないかを確かめる。片方だけの場合に限定して読めるなら見送る。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)

### PORT27-0021　許諾期間の起点を素材別に読めるようにする

途中で部品を追加したときに一番古い版の日付が一律に読まれうる。

未採用の検討資料を追加する。

置換元　from when the Dedicator applies this Dedication

英語案　from the time of application to the material in question

語数差　3 語（空白区切り）。この断片は内部の比較案。採決済み本文には適用しない。

**確認**　§1.12の起点、取得前の許可、後に取得した権利、守秘の寄稿すべてで起点を再確認する。拡張があれば見送る。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207)

### PORT27-0022　再配布する人が与えるものを特定する

追加の許諾が元の許諾に置き換わると読まれうる。

未採用の検討資料を追加する。

置換元　Those terms govern what You give and do not narrow what the Dedicator gives.

英語案　Those terms govern Your grant. They do not narrow any permission the Dedicator gives.

語数差　0 語（空白区切り）。この断片は内部の比較案。採決済み本文には適用しない。

**確認**　保証や役務も含むwhat You giveを狭めるなら見送る。§5が拘束する本人には最後の文を残す。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314)

### PORT27-0023　取得の回数制限を取得後の利用制限から分ける

代名詞がサービスと写しのどちらを指すかで、配布後の説明が変わる。

未採用の検討資料を追加する。

置換元　except a term limiting only the rate of obtaining it

英語案　except a term limiting only how often that copy may be obtained

語数差　2 語（空白区切り）。この断片は内部の比較案。採決済み本文には適用しない。

**確認**　帯域の上限も含める意図ならhow oftenは狭すぎるため見送る。取得したコピーの再利用禁止は例外外に保つ。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L372)

### PORT27-0024　元の表示を残す場合と無表示を並列にする

元の権利表示を保持したまま改変版を配る場面で、推奨の詐称をどこまで除外するかが問題になる。

未採用の検討資料を追加する。

置換元　Omitting attribution alone, or retaining a notice that accompanied or was contained in the Work, is no false statement or representation here.

英語案　Neither a missing credit by itself nor retention of a notice supplied with or in the Work is a false statement or representation here.

語数差　2 語（空白区切り）。この断片は内部の比較案。採決済み本文には適用しない。

**確認**　creditのほうが狭いならattributionに戻す。改変版の虚偽の広告を別に除外できること。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L410)

### PORT27-0025　登録費用を誰が負うかを限定して試す

登記を求める側に転嫁する費用の範囲が、署名だけか準備費も含むかで変わる。

未採用の検討資料を追加する。

置換元　at the requester's expense

英語案　at the requester's expense for the required signature

語数差　4 語（空白区切り）。この断片は内部の比較案。採決済み本文には適用しない。

**確認**　実質変更の候補。公証、翻訳、代理人費用が残ると署名依頼の実行可能性を下げるため、負担者を決めない限り採らない。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L472)

### PORT27-0026　守秘の寄稿に限った擬制時点を強調する

実際に送信した時点と、§10.2のため提出したと扱う時点とを混同しやすい。

未採用の検討資料を追加する。

置換元　is, for Section 10.2, submitted when

英語案　is treated for purposes of Section 10.2 as submitted when

語数差　4 語（空白区切り）。この断片は内部の比較案。採決済み本文には適用しない。

**確認**　送信後、公開前に権利移転が起きた例で§7.2と§7.5に遡る句を消さない。実送信時の留保まで動くなら見送る。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

### PORT27-0027　旧80条と草案の参照先を試験用に分ける

単一番号を当てると危険な分岐と独立の規定が消えた箇所がある。

旧§5.2(c)は消失、§6.5と§8.3と§9.4には直結先なし。旧§8.4は根拠と定義を分離。既存の1.5表と区別し、提案の試験にだけ使う。

議題146の付け替えに向けた参考。公式な対応表や判定手続きには登録しない。

**確認**　元の文書を上書きせず、比較用の資料だけで再現できる。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/SUBMISSION-MATERIALS.md#L41)

### PORT27-0028　引用行と条文の両方が変わったときに検知する

行番号だけで同じ引用とみなすと、文書の再編後にも古い説明が通る。

テストデータと同梱の検査用。--repo では引用行の位置と内容、根拠条文の範囲も確認する。--negative で根拠語句の破損を検査する。

議題146の付け替えに向けた参考。公式な対応表や判定手続きには登録しない。

**確認**　元の文書を上書きせず、比較用の資料だけで再現できる。　PR · 差分 · [参照箇所](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/SUBMISSION-MATERIALS.md#L41)
