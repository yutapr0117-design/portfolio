# ACD 1.7 SC17-152｜151組の参照先と、適用前に戻って読むべき箇所をまとめる

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

条文ごとの比較、既知の課題、検証結果が別のPRに分かれている。短縮案の弱点を指摘する後続資料にどうたどり着くか。

全151組のIssueとPRを対応付け、期限と共有持分の要注意案、OSD、既存許諾との比較、計測の順で案内する。

## 最初に読む箇所

- **更新後の試案から読む**　[SC17-150](https://github.com/yutapr0117-design/portfolio/pull/19796) を先に見る。発議9で署名者が明記されたため、旧版の [SC17-101](https://github.com/yutapr0117-design/portfolio/pull/19444) は外す。[SC17-151](https://github.com/yutapr0117-design/portfolio/pull/19833) は新しい文で署名者を明記したまま比較する。
- **投稿の期限を戻さない**　[SC17-104](https://github.com/yutapr0117-design/portfolio/pull/19460) の二つの短縮で、1.6の課題が再び現れ得る。[SC17-140](https://github.com/yutapr0117-design/portfolio/pull/19802) のT0〜T2で確認する。共有持分の待機条件は [SC17-141](https://github.com/yutapr0117-design/portfolio/pull/19819) を併読する。
- **OSDの再確認**　[SC17-130](https://github.com/yutapr0117-design/portfolio/pull/19627) で全10項を読む。既存の許諾で足りる可能性を [SC17-131](https://github.com/yutapr0117-design/portfolio/pull/19632) から [SC17-136](https://github.com/yutapr0117-design/portfolio/pull/19728) までの6例で先に試す。
- **機械的な照合**　[SC17-125](https://github.com/yutapr0117-design/portfolio/pull/19476) は引用と逆置換、[SC17-139](https://github.com/yutapr0117-design/portfolio/pull/19787) は段落を保った文長の確認。それぞれのPRのブランチで自己試験ができる。統合前に件数を指定する場合は、同じ作業ツリーに集めた比較資料だけを数える。

## 更新後の5,198語の試案

[発議9を反映した試案](https://github.com/yutapr0117-design/portfolio/blob/bd26ebe1ec85d2e3a63aaf524df518f58ede6129/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L520-L522) では、101の置換元だけが消えた。残る123件を機械的に当てると4,693語、長文18文、最長85語。旧版に固定した125は変更を検出して止まる。139で124件を読み込むときは、101を外す指定を明示する。

## 更新前の5,197語の試案に重ねた測定

| 仮の置換 | 語数 | 45語超 | 最長 | 一意に照合できなくなる併読の句 |
| --- | ---: | ---: | ---: | ---: |
| 元の試案 | 5,197 | 24文 | 94語 | 0 |
| 124件の短縮案 | 4,688 | 18文 | 85語 | 52 |
| うち12件だけ引用を戻す別案 | 4,716 | 18文 | 85語 | 39 |
| 94件を別案に置き換える | 4,917 | 22文 | 88語 | 39 |

どの組合せも採用を勧める文案ではない。語数は表題から END OF TERMS まで、文長は既存の測定方法で条項部分を対象にした。引用の差は [SC17-127](https://github.com/yutapr0117-design/portfolio/pull/19491)、1.6草案を出発点とする場合の照合は [SC17-128](https://github.com/yutapr0117-design/portfolio/pull/19498) を参照。

## 英文と反例（前半）

| SC17 | 論点 | Issue | PR |
| --- | --- | --- | --- |
| 001 | §4.3　配布者に許された条件と課せない条件を一文で区切る | [19013](https://github.com/yutapr0117-design/portfolio/issues/19013) | [19014](https://github.com/yutapr0117-design/portfolio/pull/19014) |
| 002 | §2.4　休眠中の二つの許諾を非行使で失わせない | [19017](https://github.com/yutapr0117-design/portfolio/issues/19017) | [19018](https://github.com/yutapr0117-design/portfolio/pull/19018) |
| 003 | §4.2　条件を変えた返答の後も承諾の道を残す | [19020](https://github.com/yutapr0117-design/portfolio/issues/19020) | [19021](https://github.com/yutapr0117-design/portfolio/pull/19021) |
| 004 | §6.4　不行使の約束から個人情報利用の許可を導かせない | [19022](https://github.com/yutapr0117-design/portfolio/issues/19022) | [19023](https://github.com/yutapr0117-design/portfolio/pull/19023) |
| 005 | §6.2　改変の由来を名指しできる余地と標章の許諾を分ける | [19024](https://github.com/yutapr0117-design/portfolio/issues/19024) | [19025](https://github.com/yutapr0117-design/portfolio/pull/19025) |
| 006 | §1.2　分離したモジュールにも及ぶ定義から本文だけを外す | [19026](https://github.com/yutapr0117-design/portfolio/issues/19026) | [19027](https://github.com/yutapr0117-design/portfolio/pull/19027) |
| 007 | §1.3　同じ媒体に異なる人が適用した範囲を各人に結ぶ | [19028](https://github.com/yutapr0117-design/portfolio/issues/19028) | [19029](https://github.com/yutapr0117-design/portfolio/pull/19029) |
| 008 | §1.3　承継による拘束と本人による適用を切り分ける | [19030](https://github.com/yutapr0117-design/portfolio/issues/19030) | [19031](https://github.com/yutapr0117-design/portfolio/pull/19031) |
| 009 | §1.4　自動処理を委託した本人への許可の経路を残す | [19032](https://github.com/yutapr0117-design/portfolio/issues/19032) | [19033](https://github.com/yutapr0117-design/portfolio/pull/19033) |
| 010 | §1.5　人格権の例示で実演家の初回公表を落とさない | [19034](https://github.com/yutapr0117-design/portfolio/issues/19034) | [19035](https://github.com/yutapr0117-design/portfolio/pull/19035) |
| 011 | §1.6　後から対象になった権利を譲渡時に定義から落とさない | [19036](https://github.com/yutapr0117-design/portfolio/issues/19036) | [19037](https://github.com/yutapr0117-design/portfolio/pull/19037) |
| 012 | §1.7　特許の支配判定で第三者への支払負担を独立に残す | [19039](https://github.com/yutapr0117-design/portfolio/issues/19039) | [19040](https://github.com/yutapr0117-design/portfolio/pull/19040) |
| 013 | §1.7　出願時に保有した特許と後日成立した請求項を結ぶ | [19041](https://github.com/yutapr0117-design/portfolio/issues/19041) | [19043](https://github.com/yutapr0117-design/portfolio/pull/19043) |
| 014 | §1.8　出力に混在する複製と周囲の結果を別々に判定する | [19044](https://github.com/yutapr0117-design/portfolio/issues/19044) | [19045](https://github.com/yutapr0117-design/portfolio/pull/19045) |
| 015 | §1.9　自動処理後の手渡しでも結果の配布を含める | [19050](https://github.com/yutapr0117-design/portfolio/issues/19050) | [19054](https://github.com/yutapr0117-design/portfolio/pull/19054) |
| 016 | §1.10　機械学習モデルの開発だけを拒む通知を拾う | [19055](https://github.com/yutapr0117-design/portfolio/issues/19055) | [19058](https://github.com/yutapr0117-design/portfolio/pull/19058) |
| 017 | §1.11　投稿前の表示を場所と時点の双方で確かめる | [19063](https://github.com/yutapr0117-design/portfolio/issues/19063) | [19068](https://github.com/yutapr0117-design/portfolio/pull/19068) |
| 018 | §1.11　討議専用の表示と一人だけの適用除外を混ぜない | [19073](https://github.com/yutapr0117-design/portfolio/issues/19073) | [19076](https://github.com/yutapr0117-design/portfolio/pull/19076) |
| 019 | §1.12　登録意匠の保護対象を請求項として読み替える | [19079](https://github.com/yutapr0117-design/portfolio/issues/19079) | [19082](https://github.com/yutapr0117-design/portfolio/pull/19082) |
| 020 | §1.12　異なる時期に追加した素材ごとに起算点を割り当てる | [19086](https://github.com/yutapr0117-design/portfolio/issues/19086) | [19091](https://github.com/yutapr0117-design/portfolio/pull/19091) |
| 021 | §2.1　持分放棄を待つ相手から本人を外す | [19094](https://github.com/yutapr0117-design/portfolio/issues/19094) | [19097](https://github.com/yutapr0117-design/portfolio/pull/19097) |
| 022 | §2.1　放棄できる権利に対する代替手段を残す | [19099](https://github.com/yutapr0117-design/portfolio/issues/19099) | [19102](https://github.com/yutapr0117-design/portfolio/pull/19102) |
| 023 | §2.1　対価請求権を適用日の前後で分断しない | [19104](https://github.com/yutapr0117-design/portfolio/issues/19104) | [19106](https://github.com/yutapr0117-design/portfolio/pull/19106) |
| 024 | §2.2　ソースとオブジェクトを許諾の形式として列挙する | [19110](https://github.com/yutapr0117-design/portfolio/issues/19110) | [19112](https://github.com/yutapr0117-design/portfolio/pull/19112) |
| 025 | §2.2　翻訳物と再編集版にも同じ行為の列挙を届かせる | [19115](https://github.com/yutapr0117-design/portfolio/issues/19115) | [19118](https://github.com/yutapr0117-design/portfolio/pull/19118) |
| 026 | §2.2　借りた素材の許諾可能範囲を後日の拡張にも追随させる | [19124](https://github.com/yutapr0117-design/portfolio/issues/19124) | [19126](https://github.com/yutapr0117-design/portfolio/pull/19126) |
| 027 | §2.3　特許許諾で後から得た支配と侵害要件を両立させる | [19129](https://github.com/yutapr0117-design/portfolio/issues/19129) | [19134](https://github.com/yutapr0117-design/portfolio/pull/19134) |
| 028 | §2.3　文書化された組合せを設計済みの組合せに限定しない | [19136](https://github.com/yutapr0117-design/portfolio/issues/19136) | [19138](https://github.com/yutapr0117-design/portfolio/pull/19138) |
| 029 | §2.3　少量の入力から得た特徴に閾値を設けない | [19142](https://github.com/yutapr0117-design/portfolio/issues/19142) | [19146](https://github.com/yutapr0117-design/portfolio/pull/19146) |
| 030 | §2.3　出発点と特徴の由来を取り違えない | [19148](https://github.com/yutapr0117-design/portfolio/issues/19148) | [19153](https://github.com/yutapr0117-design/portfolio/pull/19153) |
| 031 | §2.3　採用されなかった投稿の組合せを送信時に固定する | [19049](https://github.com/yutapr0117-design/portfolio/issues/19049) | [19053](https://github.com/yutapr0117-design/portfolio/pull/19053) |
| 032 | §2.4　許諾ごとに存続期間の延長と復活を追う | [19056](https://github.com/yutapr0117-design/portfolio/issues/19056) | [19060](https://github.com/yutapr0117-design/portfolio/pull/19060) |
| 033 | §2.5　管理団体への委託を継続できる変更だけを抜き出す | [19066](https://github.com/yutapr0117-design/portfolio/issues/19066) | [19067](https://github.com/yutapr0117-design/portfolio/pull/19067) |
| 034 | §2.5　管理団体の表示で素材と権利を対応付ける | [19069](https://github.com/yutapr0117-design/portfolio/issues/19069) | [19072](https://github.com/yutapr0117-design/portfolio/pull/19072) |
| 035 | §2.5　特許所有者を助ける例外を適用時の旧契約に限定する | [19077](https://github.com/yutapr0117-design/portfolio/issues/19077) | [19078](https://github.com/yutapr0117-design/portfolio/pull/19078) |
| 036 | §2.5　不行使の対象に間接取得した製品の取得者を残す | [19081](https://github.com/yutapr0117-design/portfolio/issues/19081) | [19085](https://github.com/yutapr0117-design/portfolio/pull/19085) |
| 037 | §2.5　第三者が献呈者を通じて保有する請求を残す | [19087](https://github.com/yutapr0117-design/portfolio/issues/19087) | [19090](https://github.com/yutapr0117-design/portfolio/pull/19090) |
| 038 | §2.6　死後の同意から作為だけでなく不作為も読めるようにする | [19092](https://github.com/yutapr0117-design/portfolio/issues/19092) | [19096](https://github.com/yutapr0117-design/portfolio/pull/19096) |
| 039 | §2.6　同じ作者の別作品から取り込んだ部分だけを残す | [19101](https://github.com/yutapr0117-design/portfolio/issues/19101) | [19103](https://github.com/yutapr0117-design/portfolio/pull/19103) |
| 040 | §2.7　一つの手段の無効を他の手段の前提にしない | [19105](https://github.com/yutapr0117-design/portfolio/issues/19105) | [19107](https://github.com/yutapr0117-design/portfolio/pull/19107) |
| 041 | §3.1　留保の解釈でヘッダーを書いた主体を問わない | [19111](https://github.com/yutapr0117-design/portfolio/issues/19111) | [19113](https://github.com/yutapr0117-design/portfolio/pull/19113) |
| 042 | §3.1　取り下げられない留保にも依拠しない約束を残す | [19117](https://github.com/yutapr0117-design/portfolio/issues/19117) | [19120](https://github.com/yutapr0117-design/portfolio/pull/19120) |
| 043 | §3.2　人の編集を経た自動生成部分への表明を限定する | [19122](https://github.com/yutapr0117-design/portfolio/issues/19122) | [19125](https://github.com/yutapr0117-design/portfolio/pull/19125) |
| 044 | §3.2　生成方法が不明な混合作品に調査を要求しない | [19130](https://github.com/yutapr0117-design/portfolio/issues/19130) | [19132](https://github.com/yutapr0117-design/portfolio/pull/19132) |
| 045 | §3.2　後日の判断で存在が認められた権利を拾う | [19140](https://github.com/yutapr0117-design/portfolio/issues/19140) | [19143](https://github.com/yutapr0117-design/portfolio/pull/19143) |
| 046 | §4.1　受領者と献呈者を兼ねる人の例外を役割に絞る | [19150](https://github.com/yutapr0117-design/portfolio/issues/19150) | [19154](https://github.com/yutapr0117-design/portfolio/pull/19154) |
| 047 | §4.1　訴訟で許可の一部だけが縮む読みも防ぐ | [19157](https://github.com/yutapr0117-design/portfolio/issues/19157) | [19158](https://github.com/yutapr0117-design/portfolio/pull/19158) |
| 048 | §4.2　承諾が必要な場合に申込みとなる対象を四つとも残す | [19162](https://github.com/yutapr0117-design/portfolio/issues/19162) | [19164](https://github.com/yutapr0117-design/portfolio/pull/19164) |
| 049 | §4.2　承諾通知の免除と行為による承諾の可能性を区分する | [19171](https://github.com/yutapr0117-design/portfolio/issues/19171) | [19173](https://github.com/yutapr0117-design/portfolio/pull/19173) |
| 050 | §4.2　権利移転後の申込みに拘束と代理の両方を残す | [19177](https://github.com/yutapr0117-design/portfolio/issues/19177) | [19179](https://github.com/yutapr0117-design/portfolio/pull/19179) |
| 051 | §4.3　同梱物に選んだ条件を上流の許可へ波及させない | [19184](https://github.com/yutapr0117-design/portfolio/issues/19184) | [19189](https://github.com/yutapr0117-design/portfolio/pull/19189) |
| 052 | §4.4　販売時の引用依頼が強い命令口調でも義務に転じないことを示す | [19193](https://github.com/yutapr0117-design/portfolio/issues/19193) | [19197](https://github.com/yutapr0117-design/portfolio/pull/19197) |
| 053 | §5.1　別契約を通じた用途制限の禁止を列挙外にも及ぼす | [19202](https://github.com/yutapr0117-design/portfolio/issues/19202) | [19205](https://github.com/yutapr0117-design/portfolio/pull/19205) |
| 054 | §5.1　結果に課す制限の理由を派生物に誤って掛けない | [19212](https://github.com/yutapr0117-design/portfolio/issues/19212) | [19213](https://github.com/yutapr0117-design/portfolio/pull/19213) |
| 055 | §5.2　技術的措置の対象でアクセスと利用の両方を残す | [19220](https://github.com/yutapr0117-design/portfolio/issues/19220) | [19223](https://github.com/yutapr0117-design/portfolio/pull/19223) |
| 056 | §5.2　権利管理情報が示す人と利用条件を列挙し直す | [19160](https://github.com/yutapr0117-design/portfolio/issues/19160) | [19163](https://github.com/yutapr0117-design/portfolio/pull/19163) |
| 057 | §5.2　権限を受けた者の後付けの表示も時点で外さない | [19168](https://github.com/yutapr0117-design/portfolio/issues/19168) | [19172](https://github.com/yutapr0117-design/portfolio/pull/19172) |
| 058 | §5.3　形式不足を理由にした二つの抗弁を一緒に扱う | [19178](https://github.com/yutapr0117-design/portfolio/issues/19178) | [19181](https://github.com/yutapr0117-design/portfolio/pull/19181) |
| 059 | §5.4　標章による請求から通知を残しただけの例を外す | [19185](https://github.com/yutapr0117-design/portfolio/issues/19185) | [19191](https://github.com/yutapr0117-design/portfolio/pull/19191) |
| 060 | §5.4　虚偽表示への請求と表示をしない約束の双方を区別する | [19198](https://github.com/yutapr0117-design/portfolio/issues/19198) | [19203](https://github.com/yutapr0117-design/portfolio/pull/19203) |
| 061 | §5.4　媒体代とサービス料の両方から使用許諾料を除く | [19209](https://github.com/yutapr0117-design/portfolio/issues/19209) | [19210](https://github.com/yutapr0117-design/portfolio/pull/19210) |
| 062 | §5.4　投稿時の条件を既存作品の利用制限に転用させない | [19217](https://github.com/yutapr0117-design/portfolio/issues/19217) | [19222](https://github.com/yutapr0117-design/portfolio/pull/19222) |

## 英文と反例（後半）

| SC17 | 論点 | Issue | PR |
| --- | --- | --- | --- |
| 063 | §5.5　他人が作った素材を提供する献呈者の権利も読み落とさない | [19229](https://github.com/yutapr0117-design/portfolio/issues/19229) | [19235](https://github.com/yutapr0117-design/portfolio/pull/19235) |
| 064 | §5.5　サービスから受け取る複製の取得頻度だけを区切る | [19243](https://github.com/yutapr0117-design/portfolio/issues/19243) | [19246](https://github.com/yutapr0117-design/portfolio/pull/19246) |
| 065 | §5.6　他の素材内にある部分複製の身分を維持する | [19252](https://github.com/yutapr0117-design/portfolio/issues/19252) | [19254](https://github.com/yutapr0117-design/portfolio/pull/19254) |
| 066 | §5.6　抽出に対する不行使を別素材の全権利放棄にしない | [19261](https://github.com/yutapr0117-design/portfolio/issues/19261) | [19269](https://github.com/yutapr0117-design/portfolio/pull/19269) |
| 067 | §5.6　権限の放棄に付いた目的と限度を保つ | [19271](https://github.com/yutapr0117-design/portfolio/issues/19271) | [19277](https://github.com/yutapr0117-design/portfolio/pull/19277) |
| 068 | §6.1　特許の黙示許諾を規約由来と供給行為由来に分ける | [19284](https://github.com/yutapr0117-design/portfolio/issues/19284) | [19286](https://github.com/yutapr0117-design/portfolio/pull/19286) |
| 069 | §6.1　他人の権利に関する留保で三つの参照を崩さない | [19298](https://github.com/yutapr0117-design/portfolio/issues/19298) | [19303](https://github.com/yutapr0117-design/portfolio/pull/19303) |
| 070 | §6.3　表示を省いた場合と虚偽の関係を述べた場合を区別する | [19309](https://github.com/yutapr0117-design/portfolio/issues/19309) | [19312](https://github.com/yutapr0117-design/portfolio/pull/19312) |
| 071 | §6.4　第三者の容貌と実演について献呈だけでは足りないことを示す | [19321](https://github.com/yutapr0117-design/portfolio/issues/19321) | [19326](https://github.com/yutapr0117-design/portfolio/pull/19326) |
| 072 | §6.5　明文で与えた権限を制限条項から読み戻す | [19333](https://github.com/yutapr0117-design/portfolio/issues/19333) | [19341](https://github.com/yutapr0117-design/portfolio/pull/19341) |
| 073 | §7.1　撤回不能という決意と第三者の信頼を同時に示す | [19350](https://github.com/yutapr0117-design/portfolio/issues/19350) | [19356](https://github.com/yutapr0117-design/portfolio/pull/19356) |
| 074 | §7.1　後から出した制限と不行使の期間を同じ規則で扱う | [19364](https://github.com/yutapr0117-design/portfolio/issues/19364) | [19369](https://github.com/yutapr0117-design/portfolio/pull/19369) |
| 075 | §7.2　承継人がもともと持つ権利と後から得た権利を分ける | [19379](https://github.com/yutapr0117-design/portfolio/issues/19379) | [19383](https://github.com/yutapr0117-design/portfolio/pull/19383) |
| 076 | §7.2　独占的被許諾者の回収権を行使権と並べて残す | [19388](https://github.com/yutapr0117-design/portfolio/issues/19388) | [19393](https://github.com/yutapr0117-design/portfolio/pull/19393) |
| 077 | §7.2　死後の保護を行える人を相続人だけに狭めない | [19397](https://github.com/yutapr0117-design/portfolio/issues/19397) | [19399](https://github.com/yutapr0117-design/portfolio/pull/19399) |
| 078 | §7.2　人の管財人と財産の管財人をどちらも残す | [19404](https://github.com/yutapr0117-design/portfolio/issues/19404) | [19410](https://github.com/yutapr0117-design/portfolio/pull/19410) |
| 079 | §7.3　倒産手続中の一時停止も終了と独立に排除する | [19412](https://github.com/yutapr0117-design/portfolio/issues/19412) | [19417](https://github.com/yutapr0117-design/portfolio/pull/19417) |
| 080 | §7.4　成果物を間接取得した人の受益を残す | [19422](https://github.com/yutapr0117-design/portfolio/issues/19422) | [19427](https://github.com/yutapr0117-design/portfolio/pull/19427) |
| 081 | §7.5　未登録の出願を移す時点で候補の請求項を見失わない | [19234](https://github.com/yutapr0117-design/portfolio/issues/19234) | [19238](https://github.com/yutapr0117-design/portfolio/pull/19238) |
| 082 | §7.6　登録のための署名で請求者の費用負担を明示する | [19242](https://github.com/yutapr0117-design/portfolio/issues/19242) | [19244](https://github.com/yutapr0117-design/portfolio/pull/19244) |
| 083 | §7.6　身元の非公表を署名そのものの免除に広げない | [19250](https://github.com/yutapr0117-design/portfolio/issues/19250) | [19251](https://github.com/yutapr0117-design/portfolio/pull/19251) |
| 084 | §8.1　権利の存在と献呈者への帰属の保証を分離する | [19260](https://github.com/yutapr0117-design/portfolio/issues/19260) | [19266](https://github.com/yutapr0117-design/portfolio/pull/19266) |
| 085 | §8.1　信頼を招く文と効力の保証を分けて残す | [19270](https://github.com/yutapr0117-design/portfolio/issues/19270) | [19275](https://github.com/yutapr0117-design/portfolio/pull/19275) |
| 086 | §8.1　入手経路の維持とソースの配布許可を混同させない | [19281](https://github.com/yutapr0117-design/portfolio/issues/19281) | [19292](https://github.com/yutapr0117-design/portfolio/pull/19292) |
| 087 | §8.2　損害を予告された場合も同じ対象を指すようにする | [19300](https://github.com/yutapr0117-design/portfolio/issues/19300) | [19301](https://github.com/yutapr0117-design/portfolio/pull/19301) |
| 088 | §8.2　人身損害だけに掛かる過失要件を維持する | [19306](https://github.com/yutapr0117-design/portfolio/issues/19306) | [19311](https://github.com/yutapr0117-design/portfolio/pull/19311) |
| 089 | §8.2　法が要求する援助の例外を本人の行使へ広げない | [19319](https://github.com/yutapr0117-design/portfolio/issues/19319) | [19325](https://github.com/yutapr0117-design/portfolio/pull/19325) |
| 090 | §8.2　履行命令に対する免責の限界を明示する | [19331](https://github.com/yutapr0117-design/portfolio/issues/19331) | [19339](https://github.com/yutapr0117-design/portfolio/pull/19339) |
| 091 | §9.1　文言が許す限度を許可と負担の双方に掛ける | [19345](https://github.com/yutapr0117-design/portfolio/issues/19345) | [19347](https://github.com/yutapr0117-design/portfolio/pull/19347) |
| 092 | §9.1　起草者と権利を受ける人に対する二つの解釈則を外す | [19354](https://github.com/yutapr0117-design/portfolio/issues/19354) | [19361](https://github.com/yutapr0117-design/portfolio/pull/19361) |
| 093 | §9.2　無効部分の修正をその地域の必要最小限にとどめる | [19362](https://github.com/yutapr0117-design/portfolio/issues/19362) | [19367](https://github.com/yutapr0117-design/portfolio/pull/19367) |
| 094 | §9.2　修正不能な部分を切り離す地域を限定する | [19374](https://github.com/yutapr0117-design/portfolio/issues/19374) | [19376](https://github.com/yutapr0117-design/portfolio/pull/19376) |
| 095 | §9.3　準拠法と裁判地を選ばず英語優先だけを残す | [19386](https://github.com/yutapr0117-design/portfolio/issues/19386) | [19390](https://github.com/yutapr0117-design/portfolio/pull/19390) |
| 096 | §10.1　名称と版の組合せを識別子一つと並ぶ経路にする | [19396](https://github.com/yutapr0117-design/portfolio/issues/19396) | [19402](https://github.com/yutapr0117-design/portfolio/pull/19402) |
| 097 | §10.1　通知例の特許許諾で対象の限界を見えるようにする | [19406](https://github.com/yutapr0117-design/portfolio/issues/19406) | [19411](https://github.com/yutapr0117-design/portfolio/pull/19411) |
| 098 | §10.1　通知例から投稿時に満たすべき定義を参照できるようにする | [19419](https://github.com/yutapr0117-design/portfolio/issues/19419) | [19420](https://github.com/yutapr0117-design/portfolio/pull/19420) |
| 099 | §10.2　公衆に出す経路と守秘義務のない個人へ渡す経路を分ける | [19425](https://github.com/yutapr0117-design/portfolio/issues/19425) | [19428](https://github.com/yutapr0117-design/portfolio/pull/19428) |
| 100 | §10.2　規約全文を同梱しない場合に通知で及ぶ範囲を示す | [19431](https://github.com/yutapr0117-design/portfolio/issues/19431) | [19433](https://github.com/yutapr0117-design/portfolio/pull/19433) |
| 101 | §10.2　通知を署名とみなす主体を限定する | [19440](https://github.com/yutapr0117-design/portfolio/issues/19440) | [19444](https://github.com/yutapr0117-design/portfolio/pull/19444) |
| 102 | §10.2　新しいコードを隣に置いた事実だけでは適用させない | [19449](https://github.com/yutapr0117-design/portfolio/issues/19449) | [19451](https://github.com/yutapr0117-design/portfolio/pull/19451) |
| 103 | §10.2　ファイル内の部分指定と別ファイルへの参照を残す | [19455](https://github.com/yutapr0117-design/portfolio/issues/19455) | [19457](https://github.com/yutapr0117-design/portfolio/pull/19457) |
| 104 | §10.2　狭い通知の締切で投稿時を落とさない | [19459](https://github.com/yutapr0117-design/portfolio/issues/19459) | [19460](https://github.com/yutapr0117-design/portfolio/pull/19460) |
| 105 | §10.2　別契約を指定しない権利留保表示の扱いを保つ | [19465](https://github.com/yutapr0117-design/portfolio/issues/19465) | [19467](https://github.com/yutapr0117-design/portfolio/pull/19467) |
| 106 | §10.2　識別子の大小文字だけを無視する規則を保つ | [19439](https://github.com/yutapr0117-design/portfolio/issues/19439) | [19443](https://github.com/yutapr0117-design/portfolio/pull/19443) |
| 107 | §10.3　権利がまだ未確定の人も規約作者への連絡なしで使えるようにする | [19447](https://github.com/yutapr0117-design/portfolio/issues/19447) | [19452](https://github.com/yutapr0117-design/portfolio/pull/19452) |
| 108 | §10.4　代理で投稿した人自身の権限も判定に含める | [19456](https://github.com/yutapr0117-design/portfolio/issues/19456) | [19458](https://github.com/yutapr0117-design/portfolio/pull/19458) |
| 109 | §10.4　再送した素材の除外を投稿者ごとに読む | [19462](https://github.com/yutapr0117-design/portfolio/issues/19462) | [19464](https://github.com/yutapr0117-design/portfolio/pull/19464) |
| 110 | §10.4　一部の許可の留保が同じ人の適用全体に及ぶ範囲を保つ | [19466](https://github.com/yutapr0117-design/portfolio/issues/19466) | [19470](https://github.com/yutapr0117-design/portfolio/pull/19470) |
| 111 | §10.4　投稿者の署名に含む二つの記録を示す | [19471](https://github.com/yutapr0117-design/portfolio/issues/19471) | [19474](https://github.com/yutapr0117-design/portfolio/pull/19474) |
| 112 | §10.4　秘密投稿が含まれた状態での初回提供を基準にする | [19479](https://github.com/yutapr0117-design/portfolio/issues/19479) | [19481](https://github.com/yutapr0117-design/portfolio/pull/19481) |
| 113 | §10.4　秘密投稿で適用が遅れても二つの承継条項の起点を保つ | [19486](https://github.com/yutapr0117-design/portfolio/issues/19486) | [19489](https://github.com/yutapr0117-design/portfolio/pull/19489) |
| 114 | §10.4　除外された人が未特定でもその事実を表示できるようにする | [19494](https://github.com/yutapr0117-design/portfolio/issues/19494) | [19497](https://github.com/yutapr0117-design/portfolio/pull/19497) |
| 115 | §10.4　投稿時に用いた仮名や識別子による除外表示を認める | [19502](https://github.com/yutapr0117-design/portfolio/issues/19502) | [19504](https://github.com/yutapr0117-design/portfolio/pull/19504) |
| 116 | §10.4　投稿も受入れも強制しない文を短くする | [19510](https://github.com/yutapr0117-design/portfolio/issues/19510) | [19628](https://github.com/yutapr0117-design/portfolio/pull/19628) |
| 117 | §10.5　規約の逐語複製と改変の自由を一つにまとめる | [19629](https://github.com/yutapr0117-design/portfolio/issues/19629) | [19631](https://github.com/yutapr0117-design/portfolio/pull/19631) |
| 118 | §10.5　改変扱いにならない書式変更を三種類に限定する | [19633](https://github.com/yutapr0117-design/portfolio/issues/19633) | [19640](https://github.com/yutapr0117-design/portfolio/pull/19640) |
| 119 | §10.5　翻訳との表示と英語優先の表示の両方を残す | [19650](https://github.com/yutapr0117-design/portfolio/issues/19650) | [19659](https://github.com/yutapr0117-design/portfolio/pull/19659) |
| 120 | §10.5　前の管理者が使った版と草案だけに使った版を区別する | [19676](https://github.com/yutapr0117-design/portfolio/issues/19676) | [19684](https://github.com/yutapr0117-design/portfolio/pull/19684) |
| 121 | §10.6　管理者の地位が現職から移った場合だけを追う | [19692](https://github.com/yutapr0117-design/portfolio/issues/19692) | [19695](https://github.com/yutapr0117-design/portfolio/pull/19695) |
| 122 | §10.7　規約テキストの改名規則を同梱プログラムに及ぼさない | [19711](https://github.com/yutapr0117-design/portfolio/issues/19711) | [19717](https://github.com/yutapr0117-design/portfolio/pull/19717) |
| 123 | §1.1　本文の終端を短く定義して資料の混入を防ぐ | [19730](https://github.com/yutapr0117-design/portfolio/issues/19730) | [19735](https://github.com/yutapr0117-design/portfolio/pull/19735) |
| 124 | §1.13　対象素材の三経路を一つずつ単独で成立させる | [19750](https://github.com/yutapr0117-design/portfolio/issues/19750) | [19756](https://github.com/yutapr0117-design/portfolio/pull/19756) |

## 引用、版の比較、OSD

| SC17 | 論点 | Issue | PR |
| --- | --- | --- | --- |
| 125 | 短縮と逆置換、併読先の変化を同じ入力から再計算する | [19475](https://github.com/yutapr0117-design/portfolio/issues/19475) | [19476](https://github.com/yutapr0117-design/portfolio/pull/19476) |
| 126 | 互いの根拠を変更する7組を両方向から読み直す | [19483](https://github.com/yutapr0117-design/portfolio/issues/19483) | [19484](https://github.com/yutapr0117-design/portfolio/pull/19484) |
| 127 | 失われた引用13件を戻せる12か所を特定する | [19488](https://github.com/yutapr0117-design/portfolio/issues/19488) | [19491](https://github.com/yutapr0117-design/portfolio/pull/19491) |
| 128 | 1.6から始める場合に読み替えが必要な75件を区別する | [19496](https://github.com/yutapr0117-design/portfolio/issues/19496) | [19498](https://github.com/yutapr0117-design/portfolio/pull/19498) |
| 129 | 引用が動かない55案でも残る意味の違いを先に読む | [19500](https://github.com/yutapr0117-design/portfolio/issues/19500) | [19503](https://github.com/yutapr0117-design/portfolio/pull/19503) |
| 130 | OSD全10項の再読と配布実物で確かめる点を分離する | [19507](https://github.com/yutapr0117-design/portfolio/issues/19507) | [19627](https://github.com/yutapr0117-design/portfolio/pull/19627) |

## 既存ライセンス比較

| SC17 | 論点 | Issue | PR |
| --- | --- | --- | --- |
| 131 | Unlicenseで足りる単独作者の例から共同持分の例に移す | [19630](https://github.com/yutapr0117-design/portfolio/issues/19630) | [19632](https://github.com/yutapr0117-design/portfolio/pull/19632) |
| 132 | 0BSDの広い利用目的と機械可読の留保への対応を分ける | [19635](https://github.com/yutapr0117-design/portfolio/issues/19635) | [19641](https://github.com/yutapr0117-design/portfolio/pull/19641) |
| 133 | MIT-0との比較から再許諾そのものを外し、受領前の経路を検証する | [19652](https://github.com/yutapr0117-design/portfolio/issues/19652) | [19660](https://github.com/yutapr0117-design/portfolio/pull/19660) |
| 134 | UPLの対象一覧とACDの採用時点を同じ周辺機器で比べる | [19681](https://github.com/yutapr0117-design/portfolio/issues/19681) | [19690](https://github.com/yutapr0117-design/portfolio/pull/19690) |
| 135 | Apache 2.0での未採用投稿と特許の付与主体を照合する | [19702](https://github.com/yutapr0117-design/portfolio/issues/19702) | [19707](https://github.com/yutapr0117-design/portfolio/pull/19707) |
| 136 | Blue Oakの後発特許と通知条件を別々に比較する | [19724](https://github.com/yutapr0117-design/portfolio/issues/19724) | [19728](https://github.com/yutapr0117-design/portfolio/pull/19728) |

## 文長の検証

| SC17 | 論点 | Issue | PR |
| --- | --- | --- | --- |
| 137 | 45語をまたぐ6か所で、失ってはいけない限定を照合する | [19744](https://github.com/yutapr0117-design/portfolio/issues/19744) | [19751](https://github.com/yutapr0117-design/portfolio/pull/19751) |
| 138 | 最長94語の文を直しても89語で止まる理由を特定する | [19766](https://github.com/yutapr0117-design/portfolio/issues/19766) | [19768](https://github.com/yutapr0117-design/portfolio/pull/19768) |
| 139 | 段落をまたがず試案の文長を3通りで再現する | [19774](https://github.com/yutapr0117-design/portfolio/issues/19774) | [19787](https://github.com/yutapr0117-design/portfolio/pull/19787) |

## 既知の課題

| SC17 | 論点 | Issue | PR |
| --- | --- | --- | --- |
| 140 | LH-139｜期限を名詞に戻す二つの短縮を見送る | [19798](https://github.com/yutapr0117-design/portfolio/issues/19798) | [19802](https://github.com/yutapr0117-design/portfolio/pull/19802) |
| 141 | LH-140｜共有者の待機が循環しない表現を残す | [19814](https://github.com/yutapr0117-design/portfolio/issues/19814) | [19819](https://github.com/yutapr0117-design/portfolio/pull/19819) |
| 142 | LH-141｜適用前の独占許諾を継続する人の請求を点検する | [19838](https://github.com/yutapr0117-design/portfolio/issues/19838) | [19841](https://github.com/yutapr0117-design/portfolio/pull/19841) |
| 143 | LH-135｜上流の表示条件を後日解除した時点を切り分ける | [19851](https://github.com/yutapr0117-design/portfolio/issues/19851) | [19854](https://github.com/yutapr0117-design/portfolio/pull/19854) |
| 144 | LH-98｜§4.1の三つの例外を掛かり先ごとに照合する | [19861](https://github.com/yutapr0117-design/portfolio/issues/19861) | [19867](https://github.com/yutapr0117-design/portfolio/pull/19867) |
| 145 | LH-24｜特徴の由来とそれを証明できることを分ける | [19875](https://github.com/yutapr0117-design/portfolio/issues/19875) | [19878](https://github.com/yutapr0117-design/portfolio/pull/19878) |
| 146 | LH-4｜公開が終了した複製と無断で流出した複製を区別する | [19885](https://github.com/yutapr0117-design/portfolio/issues/19885) | [19889](https://github.com/yutapr0117-design/portfolio/pull/19889) |
| 147 | LH-91｜同じ追加文言を既存ファイルと投稿記録で読み分ける | [19895](https://github.com/yutapr0117-design/portfolio/issues/19895) | [19900](https://github.com/yutapr0117-design/portfolio/pull/19900) |
| 148 | LH-95｜方法だけを実装したプログラムで由来と複製を混同しない | [19908](https://github.com/yutapr0117-design/portfolio/issues/19908) | [19913](https://github.com/yutapr0117-design/portfolio/pull/19913) |
| 149 | LH-109｜規約作者が与えた権限と後任管理者の権能を分ける | [19919](https://github.com/yutapr0117-design/portfolio/issues/19919) | [19921](https://github.com/yutapr0117-design/portfolio/pull/19921) |

## 署名者の明記と更新後の検証

| SC17 | 論点 | Issue | PR |
| --- | --- | --- | --- |
| 150 | 署名の更新後に123案を再照合し、旧案101を明示的に外す | [19792](https://github.com/yutapr0117-design/portfolio/issues/19792) | [19796](https://github.com/yutapr0117-design/portfolio/pull/19796) |
| 151 | §10.2の署名者を名詞で残したまま2語減らす | [19828](https://github.com/yutapr0117-design/portfolio/issues/19828) | [19833](https://github.com/yutapr0117-design/portfolio/pull/19833) |

## 検証範囲

GitHubで取得した各PRのheadと変更2ファイルの差分を照合し、Issue・PR計302個の番号が重複しないことを確認した。作成後に統合または終了された項目も参照できるよう番号を固定した。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）を更新前の基準とし、150と151は発議9を反映した試案を使った。引用の変化は再読の手掛かりであり、効力の差を証明しない。
