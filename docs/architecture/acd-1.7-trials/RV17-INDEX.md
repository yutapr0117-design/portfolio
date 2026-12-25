# RV17　条番号から引く比較資料と英文案

OpenAI Codex が生成した内部比較資料（議題137・157）。採決前の試案を扱う。ライセンス本文、法的評価、OSIへの申請資料には用いない。

[1.6草案](https://github.com/yutapr0117-design/portfolio/blob/8dd07011f8c8aa81723dee632a8e8ca66f0e361e/LICENSES/ACD-1.6-DRAFT.txt) ・ [1.7試案](https://github.com/yutapr0117-design/portfolio/blob/8dd07011f8c8aa81723dee632a8e8ca66f0e361e/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md) ・ [OSIの審査基準](https://opensource.org/licenses/review-process) ・ [OSD](https://opensource.org/osd)

## 最初に読む箇所

- **新設の必要性**　119の三つの仮定から始め、115の受領、116の機器、117のサービス、118の投稿の例で既存の許諾が足りる条件を照らす。
- **共有者の範囲**　001で例外の入口と解除を別々に読み、102で持分と素材の一部分を切り分け、112の二文案を試す。
- **特許の結合対象**　002で初収録後の削除を、009で未収録を、010でその間の権利移転を扱い、111の時点指定を検討する。
- **投稿への適用**　005・008・055で通知の期限を比較し、110で別条件の対象と期限を二文に分ける。
- **直接の許諾**　014・015で受領と承諾を分け、075・078で移転と解散を読み、113の期間の表現と114の信頼の表現を個別に試す。

001〜107は二箇所の比較。105〜107は意図的な版の混入を含む棄却用の負例。108は再現用のスクリプト、109は語数の比較、110〜114は独立の英文差し替え案。115〜119は既存の許諾で足りる事例を切り分ける比較で、置換箇所の逆引きの対象外。各行は提案時の記録で、採否や現在のマージ状態はリンク先で確認する。

## 置換箇所から引く

| 条 | RV17 番号 |
| --- | --- |
| §1.2 | 031、032、054 |
| §1.3 | 049、050、051、052、053、093 |
| §1.4 | 017、018 |
| §1.5 | 046、047 |
| §1.6 | 062、064、065 |
| §1.7 | 010、011、071、103 |
| §1.10 | 056、057、058 |
| §1.11 | 003、004、006、096 |
| §1.12 | 057 |
| §2.1 | 001、101、102、112 |
| §2.2 | 019、020、021、022、032 |
| §2.3 | 002、008、009、010、111 |
| §2.4 | 014、015、016、017、103 |
| §2.5 | 013、042、043、072、080、081 |
| §2.6 | 040、041、045、047、048 |
| §3.1 | 056、058、059 |
| §3.2 | 061、062、063 |
| §4.2 | 015、016、018、019、023、024、025、073、075、076、077、078、113 |
| §4.3 | 022、023、027 |
| §4.4 | 025、026、060 |
| §5.1 | 026、027、028 |
| §5.2 | 033、034、035、036、104 |
| §5.4 | 037、038 |
| §5.5 | 028、029、033 |
| §5.6 | 029、030、031、102、104 |
| §6.1 | 044、069、070、071、072、088 |
| §6.2 | 038、039 |
| §6.3 | 024、036、037、039、040、041 |
| §6.4 | 042、043、044、045、099 |
| §7.1 | 073、074、075、079、084、114 |
| §7.2 | 012、013、046、048、049、050、076、077 |
| §7.3 | 078、079 |
| §7.4 | 074、080、082 |
| §7.5 | 011、012 |
| §7.6 | 082、083、085、098 |
| §8.1 | 061、064、065、066、067、084、085、087、100 |
| §9.1 | 086、087、088 |
| §9.2 | 067、068、069 |
| §9.3 | 089、090 |
| §10.1 | 099、100、105、106、107 |
| §10.2 | 005、007、008、053、054、055、059、060、095、096、097、098、105、107、110 |
| §10.3 | 051、063、094 |
| §10.4 | 003、004、005、006、007、009、052、083、097 |
| §10.5 | 090、091、092 |
| §10.6 | 092、093、094 |

## 個別の記録

119組でIssue・PR合わせて238番号に重複なし。組数と独立した変更の数は異なる。関連条は実際の置換箇所に限り、事例で参照する周辺条を含めない。

| RV17 | 置換箇所 | 論点 | Issue | PR |
| --- | --- | --- | --- | --- |
| 001 | §2.1 | 持分の移る相手と待機を解く人を別々に特定する | [#18523](https://github.com/yutapr0117-design/portfolio/issues/18523) | [#18525](https://github.com/yutapr0117-design/portfolio/pull/18525) |
| 002 | §2.3 | いったん取り込んで撤回した投稿の結合対象日 | [#18529](https://github.com/yutapr0117-design/portfolio/issues/18529) | [#18530](https://github.com/yutapr0117-design/portfolio/pull/18530) |
| 003 | §1.11 / §10.4 | 招待フォーラムでの代理投稿に誰の署名が残るか | [#18533](https://github.com/yutapr0117-design/portfolio/issues/18533) | [#18535](https://github.com/yutapr0117-design/portfolio/pull/18535) |
| 004 | §1.11 / §10.4 | 投稿時の出所申告と特許だけの留保を切り分ける | [#18539](https://github.com/yutapr0117-design/portfolio/issues/18539) | [#18540](https://github.com/yutapr0117-design/portfolio/pull/18540) |
| 005 | §10.2 / §10.4 | 提出から採用までに現れた別条件の効き方 | [#18544](https://github.com/yutapr0117-design/portfolio/issues/18544) | [#18546](https://github.com/yutapr0117-design/portfolio/pull/18546) |
| 006 | §10.4 / §1.11 | 出所申告のある投稿が議論用と指定された場合の識別 | [#18548](https://github.com/yutapr0117-design/portfolio/issues/18548) | [#18550](https://github.com/yutapr0117-design/portfolio/pull/18550) |
| 007 | §10.2 / §10.4 | 同じ代理人が公開通知と投稿の両方を行うときの帰属 | [#18555](https://github.com/yutapr0117-design/portfolio/issues/18555) | [#18559](https://github.com/yutapr0117-design/portfolio/pull/18559) |
| 008 | §2.3 / §10.2 | 公開投稿に付いた狭い通知と初収録の時点はそろうか | [#18564](https://github.com/yutapr0117-design/portfolio/issues/18564) | [#18567](https://github.com/yutapr0117-design/portfolio/pull/18567) |
| 009 | §2.3 / §10.4 | 取り込みを断った貢献の特許比較対象を消さない | [#18573](https://github.com/yutapr0117-design/portfolio/issues/18573) | [#18576](https://github.com/yutapr0117-design/portfolio/pull/18576) |
| 010 | §1.7 / §2.3 | 寄与の初収録までに特許の支配を失った場合 | [#18585](https://github.com/yutapr0117-design/portfolio/issues/18585) | [#18587](https://github.com/yutapr0117-design/portfolio/pull/18587) |
| 011 | §1.7 / §7.5 | 出願譲渡後に成立する請求項がどの移転約束に入るか | [#18593](https://github.com/yutapr0117-design/portfolio/issues/18593) | [#18596](https://github.com/yutapr0117-design/portfolio/pull/18596) |
| 012 | §7.2 / §7.5 | 回収だけを認めた独占許諾で承継条項を検証する | [#18602](https://github.com/yutapr0117-design/portfolio/issues/18602) | [#18605](https://github.com/yutapr0117-design/portfolio/pull/18605) |
| 013 | §2.5 / §7.2 | 旧契約による支援と請求権の承継が重なる場合 | [#18613](https://github.com/yutapr0117-design/portfolio/issues/18613) | [#18616](https://github.com/yutapr0117-design/portfolio/pull/18616) |
| 014 | §2.4 | 複製をまだ取得していない受益者の起算点 | [#18557](https://github.com/yutapr0117-design/portfolio/issues/18557) | [#18560](https://github.com/yutapr0117-design/portfolio/pull/18560) |
| 015 | §2.4 / §4.2 | 承諾を必要とする法域で申込みが残る期間 | [#18565](https://github.com/yutapr0117-design/portfolio/issues/18565) | [#18569](https://github.com/yutapr0117-design/portfolio/pull/18569) |
| 016 | §2.4 / §4.2 | 自動変換が先行する場合の受領と承諾 | [#18575](https://github.com/yutapr0117-design/portfolio/issues/18575) | [#18577](https://github.com/yutapr0117-design/portfolio/pull/18577) |
| 017 | §1.4 / §2.4 | 一台の変換装置を交替で使う二社への許可 | [#18586](https://github.com/yutapr0117-design/portfolio/issues/18586) | [#18589](https://github.com/yutapr0117-design/portfolio/pull/18589) |
| 018 | §1.4 / §4.2 | 委託者が国外の非営利団体でも同じ許可か | [#18598](https://github.com/yutapr0117-design/portfolio/issues/18598) | [#18600](https://github.com/yutapr0117-design/portfolio/pull/18600) |
| 019 | §2.2 / §4.2 | 無償の研究から有償の検査へ用途を変える | [#18608](https://github.com/yutapr0117-design/portfolio/issues/18608) | [#18610](https://github.com/yutapr0117-design/portfolio/pull/18610) |
| 020 | §2.2 | 将来の形式と将来の配布手段を別々に変える | [#18614](https://github.com/yutapr0117-design/portfolio/issues/18614) | [#18618](https://github.com/yutapr0117-design/portfolio/pull/18618) |
| 021 | §2.2 | 翻訳した改変版を第三者へ再許諾するときの目的語 | [#18627](https://github.com/yutapr0117-design/portfolio/issues/18627) | [#18632](https://github.com/yutapr0117-design/portfolio/pull/18632) |
| 022 | §2.2 / §4.3 | 改変版の再販売で購入者に残る上流の許可 | [#18635](https://github.com/yutapr0117-design/portfolio/issues/18635) | [#18638](https://github.com/yutapr0117-design/portfolio/pull/18638) |
| 023 | §4.2 / §4.3 | 独自ライセンスの同梱物に再許諾を求める余地 | [#18649](https://github.com/yutapr0117-design/portfolio/issues/18649) | [#18651](https://github.com/yutapr0117-design/portfolio/pull/18651) |
| 024 | §4.2 / §6.3 | 同梱した二つの通知の一方だけを消す場合 | [#18659](https://github.com/yutapr0117-design/portfolio/issues/18659) | [#18661](https://github.com/yutapr0117-design/portfolio/pull/18661) |
| 025 | §4.2 / §4.4 | 引用依頼が複数の再配布通知に分かれたとき | [#18670](https://github.com/yutapr0117-design/portfolio/issues/18670) | [#18673](https://github.com/yutapr0117-design/portfolio/pull/18673) |
| 026 | §4.4 / §5.1 | 引用希望がサービス契約にも書かれている場合 | [#18685](https://github.com/yutapr0117-design/portfolio/issues/18685) | [#18688](https://github.com/yutapr0117-design/portfolio/pull/18688) |
| 027 | §5.1 / §4.3 | 受領者が自分の追加分だけを献呈した場合の約束 | [#18705](https://github.com/yutapr0117-design/portfolio/issues/18705) | [#18709](https://github.com/yutapr0117-design/portfolio/pull/18709) |
| 028 | §5.1 / §5.5 | サービスの実行回数制限が配布済みコピーに及ぶか | [#18615](https://github.com/yutapr0117-design/portfolio/issues/18615) | [#18619](https://github.com/yutapr0117-design/portfolio/pull/18619) |
| 029 | §5.5 / §5.6 | 別製品に含めた一関数と元の全体の扱い | [#18630](https://github.com/yutapr0117-design/portfolio/issues/18630) | [#18631](https://github.com/yutapr0117-design/portfolio/pull/18631) |
| 030 | §5.6 | 組み込まれた表の一列だけを抽出して再利用する場合 | [#18637](https://github.com/yutapr0117-design/portfolio/issues/18637) | [#18640](https://github.com/yutapr0117-design/portfolio/pull/18640) |
| 031 | §1.2 / §5.6 | 切り出せる断片を複数の配布物に分割したとき | [#18650](https://github.com/yutapr0117-design/portfolio/issues/18650) | [#18652](https://github.com/yutapr0117-design/portfolio/pull/18652) |
| 032 | §1.2 / §2.2 | 紙で受け取ったソースを機械可読な形で売れるか | [#18660](https://github.com/yutapr0117-design/portfolio/issues/18660) | [#18663](https://github.com/yutapr0117-design/portfolio/pull/18663) |
| 033 | §5.2 / §5.5 | 閲覧だけのサービスと配布した写しの境界 | [#18669](https://github.com/yutapr0117-design/portfolio/issues/18669) | [#18671](https://github.com/yutapr0117-design/portfolio/pull/18671) |
| 034 | §5.2 | 技術的措置の主張と識別情報に関する権限の放棄 | [#18681](https://github.com/yutapr0117-design/portfolio/issues/18681) | [#18687](https://github.com/yutapr0117-design/portfolio/pull/18687) |
| 035 | §5.2 | 識別番号の変更と虚偽の推薦表示を分ける | [#18698](https://github.com/yutapr0117-design/portfolio/issues/18698) | [#18699](https://github.com/yutapr0117-design/portfolio/pull/18699) |
| 036 | §5.2 / §6.3 | 保持した旧表示と新しく作った承認表示を区別する | [#18712](https://github.com/yutapr0117-design/portfolio/issues/18712) | [#18715](https://github.com/yutapr0117-design/portfolio/pull/18715) |
| 037 | §5.4 / §6.3 | 虚偽表示をしない約束が帰属表示の強制に変わらないか | [#18720](https://github.com/yutapr0117-design/portfolio/issues/18720) | [#18726](https://github.com/yutapr0117-design/portfolio/pull/18726) |
| 038 | §6.2 / §5.4 | 互換性の説明と公認をうたう表示で例外を分ける | [#18737](https://github.com/yutapr0117-design/portfolio/issues/18737) | [#18739](https://github.com/yutapr0117-design/portfolio/pull/18739) |
| 039 | §6.2 / §6.3 | 作者の一人だけを挙げた説明と単独著作者だとの表明 | [#18745](https://github.com/yutapr0117-design/portfolio/issues/18745) | [#18746](https://github.com/yutapr0117-design/portfolio/pull/18746) |
| 040 | §2.6 / §6.3 | 作者名を全て外した訳文への虚偽の関与表示 | [#18756](https://github.com/yutapr0117-design/portfolio/issues/18756) | [#18761](https://github.com/yutapr0117-design/portfolio/pull/18761) |
| 041 | §2.6 / §6.3 | 別作品から取り込んだ一節に原作者の推薦を付したとき | [#18776](https://github.com/yutapr0117-design/portfolio/issues/18776) | [#18779](https://github.com/yutapr0117-design/portfolio/pull/18779) |
| 042 | §2.5 / §6.4 | 本人のプライバシーに基づく請求と個人データの許可 | [#18791](https://github.com/yutapr0117-design/portfolio/issues/18791) | [#18798](https://github.com/yutapr0117-design/portfolio/pull/18798) |
| 043 | §2.5 / §6.4 | 献呈者が出演者の代理権も持つときの二つの資格 | [#18806](https://github.com/yutapr0117-design/portfolio/issues/18806) | [#18808](https://github.com/yutapr0117-design/portfolio/pull/18808) |
| 044 | §6.1 / §6.4 | 第三者の音声を含む音源で許諾主体を取り違えない | [#18826](https://github.com/yutapr0117-design/portfolio/issues/18826) | [#18830](https://github.com/yutapr0117-design/portfolio/pull/18830) |
| 045 | §2.6 / §6.4 | 引用された実演に同意した人と声の本人が異なるとき | [#18838](https://github.com/yutapr0117-design/portfolio/issues/18838) | [#18843](https://github.com/yutapr0117-design/portfolio/pull/18843) |
| 046 | §1.5 / §7.2 | 死後に新たに認められる人格的保護の時点 | [#18853](https://github.com/yutapr0117-design/portfolio/issues/18853) | [#18855](https://github.com/yutapr0117-design/portfolio/pull/18855) |
| 047 | §1.5 / §2.6 | 譲渡できない一つの権利が残る場合の三つの手当て | [#18868](https://github.com/yutapr0117-design/portfolio/issues/18868) | [#18874](https://github.com/yutapr0117-design/portfolio/pull/18874) |
| 048 | §2.6 / §7.2 | 実演者の死後に匿名でモデル訓練に使う場合 | [#18882](https://github.com/yutapr0117-design/portfolio/issues/18882) | [#18887](https://github.com/yutapr0117-design/portfolio/pull/18887) |
| 049 | §1.3 / §7.2 | 相続を伴わない死後の行使権限に何条が及ぶか | [#18905](https://github.com/yutapr0117-design/portfolio/issues/18905) | [#18908](https://github.com/yutapr0117-design/portfolio/pull/18908) |
| 050 | §1.3 / §7.2 | 損害回収権を得た被許諾者の自作への波及 | [#18920](https://github.com/yutapr0117-design/portfolio/issues/18920) | [#18922](https://github.com/yutapr0117-design/portfolio/pull/18922) |
| 051 | §1.3 / §10.3 | 権利帰属が一人だけ未確定な共同リリース | [#18938](https://github.com/yutapr0117-design/portfolio/issues/18938) | [#18941](https://github.com/yutapr0117-design/portfolio/pull/18941) |
| 052 | §1.3 / §10.4 | 共同提出の一人が特許許諾だけを拒んだとき | [#18952](https://github.com/yutapr0117-design/portfolio/issues/18952) | [#18963](https://github.com/yutapr0117-design/portfolio/pull/18963) |
| 053 | §1.3 / §10.2 | 二人が同じファイルの異なる範囲を指定した場合 | [#18976](https://github.com/yutapr0117-design/portfolio/issues/18976) | [#18980](https://github.com/yutapr0117-design/portfolio/pull/18980) |
| 054 | §1.2 / §10.2 | 外部ファイル名が指す一部に定義上のWorkを絞れるか | [#19000](https://github.com/yutapr0117-design/portfolio/issues/19000) | [#19006](https://github.com/yutapr0117-design/portfolio/pull/19006) |
| 055 | §10.2 | 細かい例外指定を後から区間記号に移した場合 | [#19135](https://github.com/yutapr0117-design/portfolio/issues/19135) | [#19137](https://github.com/yutapr0117-design/portfolio/pull/19137) |
| 056 | §1.10 / §3.1 | ミラーが追加した予約信号で許諾者の意思を読み替えない | [#18676](https://github.com/yutapr0117-design/portfolio/issues/18676) | [#18677](https://github.com/yutapr0117-design/portfolio/pull/18677) |
| 057 | §1.10 / §1.12 | 予約制度を置き換えた新法への参照が残るか | [#18690](https://github.com/yutapr0117-design/portfolio/issues/18690) | [#18692](https://github.com/yutapr0117-design/portfolio/pull/18692) |
| 058 | §1.10 / §3.1 | 公開前の契約による留保を自力で取り消せない場合 | [#18707](https://github.com/yutapr0117-design/portfolio/issues/18707) | [#18713](https://github.com/yutapr0117-design/portfolio/pull/18713) |
| 059 | §3.1 / §10.2 | 学習拒否の印と引用希望が同居する例外通知 | [#18719](https://github.com/yutapr0117-design/portfolio/issues/18719) | [#18723](https://github.com/yutapr0117-design/portfolio/pull/18723) |
| 060 | §4.4 / §10.2 | お願いの文を狭い別条件の指定と誤認しないか | [#18734](https://github.com/yutapr0117-design/portfolio/issues/18734) | [#18735](https://github.com/yutapr0117-design/portfolio/pull/18735) |
| 061 | §3.2 / §8.1 | 人が編集した自動生成部分についての保証の有無 | [#18743](https://github.com/yutapr0117-design/portfolio/issues/18743) | [#18744](https://github.com/yutapr0117-design/portfolio/pull/18744) |
| 062 | §3.2 / §1.6 | 後から存在が認められた権利と後から取得した権利 | [#18748](https://github.com/yutapr0117-design/portfolio/issues/18748) | [#18752](https://github.com/yutapr0117-design/portfolio/pull/18752) |
| 063 | §3.2 / §10.3 | 自動生成物に自分の権利を持ち得る適用者 | [#18757](https://github.com/yutapr0117-design/portfolio/issues/18757) | [#18759](https://github.com/yutapr0117-design/portfolio/pull/18759) |
| 064 | §1.6 / §8.1 | 別地域で保有していなかった権利を後で得る場合 | [#18773](https://github.com/yutapr0117-design/portfolio/issues/18773) | [#18777](https://github.com/yutapr0117-design/portfolio/pull/18777) |
| 065 | §1.6 / §8.1 | 放送権と録音の権利が別人に属する場合の列挙 | [#18785](https://github.com/yutapr0117-design/portfolio/issues/18785) | [#18788](https://github.com/yutapr0117-design/portfolio/pull/18788) |
| 066 | §8.1 | 著作権は存在するが一部の条だけ効力がない場合 | [#18801](https://github.com/yutapr0117-design/portfolio/issues/18801) | [#18805](https://github.com/yutapr0117-design/portfolio/pull/18805) |
| 067 | §8.1 / §9.2 | 効力の保証がなくても最小限の修正で済むか | [#18817](https://github.com/yutapr0117-design/portfolio/issues/18817) | [#18824](https://github.com/yutapr0117-design/portfolio/pull/18824) |
| 068 | §9.2 | 一国での修正を全地域の既定条件へ広げない | [#18831](https://github.com/yutapr0117-design/portfolio/issues/18831) | [#18832](https://github.com/yutapr0117-design/portfolio/pull/18832) |
| 069 | §6.1 / §9.2 | 条文の修正が法定の例外まで縮める余地を調べる | [#18850](https://github.com/yutapr0117-design/portfolio/issues/18850) | [#18852](https://github.com/yutapr0117-design/portfolio/pull/18852) |
| 070 | §6.1 | 第三者の権利が残る製品と権利消尽を両立して読めるか | [#18866](https://github.com/yutapr0117-design/portfolio/issues/18866) | [#18870](https://github.com/yutapr0117-design/portfolio/pull/18870) |
| 071 | §6.1 / §1.7 | 他社保有だが適用者が自由に許諾できる請求項 | [#18885](https://github.com/yutapr0117-design/portfolio/issues/18885) | [#18890](https://github.com/yutapr0117-design/portfolio/pull/18890) |
| 072 | §6.1 / §2.5 | 献呈者を通じた請求と独自の請求を分ける | [#18907](https://github.com/yutapr0117-design/portfolio/issues/18907) | [#18914](https://github.com/yutapr0117-design/portfolio/pull/18914) |
| 073 | §7.1 / §4.2 | 献呈を撤回する通知が未承諾の申込みに及ぶか | [#18931](https://github.com/yutapr0117-design/portfolio/issues/18931) | [#18934](https://github.com/yutapr0117-design/portfolio/pull/18934) |
| 074 | §7.1 / §7.4 | 供給網の末端が直接の信頼を示せない場合 | [#18944](https://github.com/yutapr0117-design/portfolio/issues/18944) | [#18949](https://github.com/yutapr0117-design/portfolio/pull/18949) |
| 075 | §7.1 / §4.2 | 譲渡後に当初の提供者だけが追加条件を出した場合 | [#18965](https://github.com/yutapr0117-design/portfolio/issues/18965) | [#18967](https://github.com/yutapr0117-design/portfolio/pull/18967) |
| 076 | §4.2 / §7.2 | 独占的被許諾者の回収権取得後に受諾する場合 | [#18988](https://github.com/yutapr0117-design/portfolio/issues/18988) | [#18994](https://github.com/yutapr0117-design/portfolio/pull/18994) |
| 077 | §4.2 / §7.2 | 人格権行使者だけが残るときの申込みの範囲 | [#19141](https://github.com/yutapr0117-design/portfolio/issues/19141) | [#19144](https://github.com/yutapr0117-design/portfolio/pull/19144) |
| 078 | §4.2 / §7.3 | 法人解散後に管財人が利用を一時停止すると告知したとき | [#19155](https://github.com/yutapr0117-design/portfolio/issues/19155) | [#19156](https://github.com/yutapr0117-design/portfolio/pull/19156) |
| 079 | §7.1 / §7.3 | 倒産手続外の沈黙と手続中の担当者の行為を区別する | [#18750](https://github.com/yutapr0117-design/portfolio/issues/18750) | [#18751](https://github.com/yutapr0117-design/portfolio/pull/18751) |
| 080 | §2.5 / §7.4 | 製造後に装置だけを取得した者への不行使の射程 | [#18763](https://github.com/yutapr0117-design/portfolio/issues/18763) | [#18764](https://github.com/yutapr0117-design/portfolio/pull/18764) |
| 081 | §2.5 | 契約で支援を求められたのが直接の製造者でない場合 | [#18780](https://github.com/yutapr0117-design/portfolio/issues/18780) | [#18782](https://github.com/yutapr0117-design/portfolio/pull/18782) |
| 082 | §7.4 / §7.6 | 間接取得者が登録書類の署名を求める場合 | [#18802](https://github.com/yutapr0117-design/portfolio/issues/18802) | [#18807](https://github.com/yutapr0117-design/portfolio/pull/18807) |
| 083 | §7.6 / §10.4 | 匿名の寄与者を区別する情報と実名の公表を分ける | [#18823](https://github.com/yutapr0117-design/portfolio/issues/18823) | [#18827](https://github.com/yutapr0117-design/portfolio/pull/18827) |
| 084 | §7.1 / §8.1 | 公開を終了したサイトから取得済みの複製を配り直せるか | [#18834](https://github.com/yutapr0117-design/portfolio/issues/18834) | [#18840](https://github.com/yutapr0117-design/portfolio/pull/18840) |
| 085 | §8.1 / §7.6 | 保守終了後の登録署名はサポートに含まれるか | [#18857](https://github.com/yutapr0117-design/portfolio/issues/18857) | [#18862](https://github.com/yutapr0117-design/portfolio/pull/18862) |
| 086 | §9.1 | 別々の利用者に有利な読みが衝突する場合 | [#18878](https://github.com/yutapr0117-design/portfolio/issues/18878) | [#18880](https://github.com/yutapr0117-design/portfolio/pull/18880) |
| 087 | §9.1 / §8.1 | 利用者に広く読む原則が無保証条項にも及ぶか | [#18893](https://github.com/yutapr0117-design/portfolio/issues/18893) | [#18900](https://github.com/yutapr0117-design/portfolio/pull/18900) |
| 088 | §9.1 / §6.1 | 広い許諾解釈で独立した第三者の権利を補えるか | [#18912](https://github.com/yutapr0117-design/portfolio/issues/18912) | [#18913](https://github.com/yutapr0117-design/portfolio/pull/18913) |
| 089 | §9.3 | 訳文だけに法廷の指定が書き足された場合 | [#18928](https://github.com/yutapr0117-design/portfolio/issues/18928) | [#18932](https://github.com/yutapr0117-design/portfolio/pull/18932) |
| 090 | §9.3 / §10.5 | 英語優先の注記を外した翻訳を配布する場合 | [#18943](https://github.com/yutapr0117-design/portfolio/issues/18943) | [#18947](https://github.com/yutapr0117-design/portfolio/pull/18947) |
| 091 | §10.5 | 訳文の体裁だけ整えた場合と単語を置換した場合 | [#18956](https://github.com/yutapr0117-design/portfolio/issues/18956) | [#18958](https://github.com/yutapr0117-design/portfolio/pull/18958) |
| 092 | §10.5 / §10.6 | 管理者の交代前に使われた版番号の再使用 | [#18974](https://github.com/yutapr0117-design/portfolio/issues/18974) | [#18979](https://github.com/yutapr0117-design/portfolio/pull/18979) |
| 093 | §10.6 / §1.3 | 献呈者の相続人と規約文の管理者が別人の場合 | [#18991](https://github.com/yutapr0117-design/portfolio/issues/18991) | [#18997](https://github.com/yutapr0117-design/portfolio/pull/18997) |
| 094 | §10.3 / §10.6 | 管理者が変わっても新規適用に連絡は要るか | [#19147](https://github.com/yutapr0117-design/portfolio/issues/19147) | [#19149](https://github.com/yutapr0117-design/portfolio/pull/19149) |
| 095 | §10.2 | 大小文字が異なる短い識別子しかない公開物 | [#19159](https://github.com/yutapr0117-design/portfolio/issues/19159) | [#19161](https://github.com/yutapr0117-design/portfolio/pull/19161) |
| 096 | §10.2 / §1.11 | 招待制の場への未公開投稿で通常公開の要件を再利用するか | [#19167](https://github.com/yutapr0117-design/portfolio/issues/19167) | [#19170](https://github.com/yutapr0117-design/portfolio/pull/19170) |
| 097 | §10.2 / §10.4 | 投稿を拒否できることと公開投稿時の適用を分ける | [#19174](https://github.com/yutapr0117-design/portfolio/issues/19174) | [#19176](https://github.com/yutapr0117-design/portfolio/pull/19176) |
| 098 | §10.2 / §7.6 | 仮名の適用通知と実名が必要な登録を切り離す | [#19182](https://github.com/yutapr0117-design/portfolio/issues/19182) | [#19183](https://github.com/yutapr0117-design/portfolio/pull/19183) |
| 099 | §10.1 / §6.4 | 通知例だけで他人の個人情報の扱いを判断できるか | [#19188](https://github.com/yutapr0117-design/portfolio/issues/19188) | [#19190](https://github.com/yutapr0117-design/portfolio/pull/19190) |
| 100 | §10.1 / §8.1 | 現状提供の例文から保証の三対象を復元できるか | [#19194](https://github.com/yutapr0117-design/portfolio/issues/19194) | [#19196](https://github.com/yutapr0117-design/portfolio/pull/19196) |
| 101 | §2.1 | 公有化が成立せず放棄だけ可能な地域を落とさない | [#19204](https://github.com/yutapr0117-design/portfolio/issues/19204) | [#19206](https://github.com/yutapr0117-design/portfolio/pull/19206) |
| 102 | §2.1 / §5.6 | 持分の一部と作品の一部を同じ単位で扱っていないか | [#19211](https://github.com/yutapr0117-design/portfolio/issues/19211) | [#19214](https://github.com/yutapr0117-design/portfolio/pull/19214) |
| 103 | §1.7 / §2.4 | 譲渡した特許が回復したときの定義と許諾期間 | [#19219](https://github.com/yutapr0117-design/portfolio/issues/19219) | [#19221](https://github.com/yutapr0117-design/portfolio/pull/19221) |
| 104 | §5.2 / §5.6 | 別素材から元の部分を取り出す目的と許可の対応 | [#19228](https://github.com/yutapr0117-design/portfolio/issues/19228) | [#19237](https://github.com/yutapr0117-design/portfolio/pull/19237) |
| 105 | §10.1 / §10.2 | 古い識別子を照合規則の参照先に残した場合を検出する | [#19245](https://github.com/yutapr0117-design/portfolio/issues/19245) | [#19247](https://github.com/yutapr0117-design/portfolio/pull/19247) |
| 106 | §10.1 | 例文の公開宣言と投稿案内で別の版を示す誤りを検出する | [#19253](https://github.com/yutapr0117-design/portfolio/issues/19253) | [#19257](https://github.com/yutapr0117-design/portfolio/pull/19257) |
| 107 | §10.1 / §10.2 | 全文なしの配布で旧版の機械可読行だけが残る誤りを検出する | [#19262](https://github.com/yutapr0117-design/portfolio/issues/19262) | [#19265](https://github.com/yutapr0117-design/portfolio/pull/19265) |
| 108 | 検算 | 二箇所の差し戻しを本文全体で再現し、誤った語数表を検出する | [#19273](https://github.com/yutapr0117-design/portfolio/issues/19273) | [#19276](https://github.com/yutapr0117-design/portfolio/pull/19276) |
| 109 | 集計 | 語数が増えない差し戻し九組から意味の変化を拾う | [#19280](https://github.com/yutapr0117-design/portfolio/issues/19280) | [#19283](https://github.com/yutapr0117-design/portfolio/pull/19283) |
| 110 | §10.2 | 狭い通知を置ける期限を一文から二文に分ける | [#19289](https://github.com/yutapr0117-design/portfolio/issues/19289) | [#19290](https://github.com/yutapr0117-design/portfolio/pull/19290) |
| 111 | §2.3 | 比較する本体と版の時点を二文に分ける | [#19296](https://github.com/yutapr0117-design/portfolio/issues/19296) | [#19299](https://github.com/yutapr0117-design/portfolio/pull/19299) |
| 112 | §2.1 | 共有持分の例外を停止と解除の二段階で表す | [#19307](https://github.com/yutapr0117-design/portfolio/issues/19307) | [#19310](https://github.com/yutapr0117-design/portfolio/pull/19310) |
| 113 | §4.2 | 申込みの存続事由と受諾期間を二つの文に分ける | [#19317](https://github.com/yutapr0117-design/portfolio/issues/19317) | [#19318](https://github.com/yutapr0117-design/portfolio/pull/19318) |
| 114 | §7.1 | 信頼への意図を撤回不能の条件から切り離す | [#19328](https://github.com/yutapr0117-design/portfolio/issues/19328) | [#19330](https://github.com/yutapr0117-design/portfolio/pull/19330) |
| 115 | 既存文との比較 | 複製を得ない委託者を例に無条件三許諾との差を絞る | [#19337](https://github.com/yutapr0117-design/portfolio/issues/19337) | [#19340](https://github.com/yutapr0117-design/portfolio/pull/19340) |
| 116 | 既存文との比較 | UPLで列挙できる機器と将来の予測可能な機器を分ける | [#19348](https://github.com/yutapr0117-design/portfolio/issues/19348) | [#19349](https://github.com/yutapr0117-design/portfolio/pull/19349) |
| 117 | 既存文との比較 | Blue Oak の比較で推論の実行とソフトのコピー移転を分ける | [#19357](https://github.com/yutapr0117-design/portfolio/issues/19357) | [#19358](https://github.com/yutapr0117-design/portfolio/pull/19358) |
| 118 | 既存文との比較 | 未収録パッチで寄与者になる時点と結合特許の入口を分解する | [#19370](https://github.com/yutapr0117-design/portfolio/issues/19370) | [#19371](https://github.com/yutapr0117-design/portfolio/pull/19371) |
| 119 | 既存文との比較 | 新設理由の三要素を一つずつ外して反証可能にする | [#19378](https://github.com/yutapr0117-design/portfolio/issues/19378) | [#19380](https://github.com/yutapr0117-design/portfolio/pull/19380) |
