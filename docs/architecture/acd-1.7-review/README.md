# ACD 1.7 の起草候補と異論別の再読表

**最初に H と I を読み比べる。** H は改変ソースからのビルドを明記し、原案の最長文を 15 語縮める。I は H に 20 語を加え、商用利用、同じ条件での再配布、別ソフトとの同梱を明示する。どちらも 100 事例の引用を保つ。短さを優先する場合の比較対象は G。

[前回の試案 100 件と組合せ A〜F](https://github.com/yutapr0117-design/portfolio/blob/4291bd956948dfd5cafb7c0235f810b937f65cfd/docs/architecture/acd-1.7-trials/README.md) に、[異論表の O1〜O97](https://github.com/yutapr0117-design/portfolio/blob/b78957d50cf2dd0dcbcfcf872e02c7b4c2b404c5/LICENSES/ACD-1.0.objection-map.md) と複合事例 J1〜J3 を当てた。今回の番号は異論の ID。前回の試案番号とは別に扱う。事例は過去の発言や論点を基にした内部の反証課題であり、OSI が ACD に出した 97 件の指摘を意味しない。

比較の基準は [ACD 1.6 草案](https://github.com/yutapr0117-design/portfolio/blob/b78957d50cf2dd0dcbcfcf872e02c7b4c2b404c5/LICENSES/ACD-1.6-DRAFT.txt)。1.7 の識別子を付ける前の試作で、承認、提出、採用を表明するものではない。適用通知と凍結版は変えない。

## どの案を読むか

| 組 | 本文語数 | 最長文 | 再読する事例 | 一致しなくなる引用の延べ数 |
|---|---:|---:|---:|---:|
| 1.6 草案 | 5,395 | 110 | 0 | 0 |
| A | 5,354 | 110 | 11 | 11 |
| B | 5,394 | 95 | 15 | 15 |
| C | 5,364 | 95 | 18 | 18 |
| D | 5,317 | 110 | 19 | 23 |
| E | 5,093 | 95 | 38 | 50 |
| F | 5,403 | 95 | 54 | 75 |
| G | 5,362 | 110 | 0 | 0 |
| H | 5,382 | 95 | 0 | 0 |
| I | 5,402 | 95 | 0 | 0 |

単独で調べると、前回 100 案のうち 46 案で一つ以上の引用が変わる。語順だけの変更も含む。引用が残っても否定の追加や文脈の変化は見逃し得る。例えば試案 024 は「どの形式でも」という趣旨を維持し得るのに 5 件で引用が変わる。5 件の権利が消えるという意味ではない。

- **G** は A のうち、単独で引用が外れなかった 010・012・013・052・059・062・065・070・093・097 を同時に適用した。
- **H** は同じ選び方を B に適用し、G に 023 と第 7 冊 T441 第 1 組を加えた。092 への置換は O24、O54、J2 の三つに影響する。本人の権限、単なる転送、投稿時の留保を別々に再検証する。
- **I** は H に次の三つの変更を加える。旧試案の一括採用を避け、明示したい自由を保ったまま、追加の文が他の条項の射程を動かすか調べる。

G・H・I では 55 条の順序、条番号の参照先集合、小項目記号の順序、§8.2 の文が一致した。既存台帳の引用、既存の変異テストの置換元、468u・d・r でも差分は検出されなかった。45 語を超える文は三案とも 25 文残る。大幅な短縮は達成していない。

## I で新たに試す英文

下記は置換後の抜粋。対象文字列を含む実行可能な差分は末尾の 901〜903 に置く。

| 項目 | 置換後の文 | 採用を見送るべき読み |
|---|---|---|
| 901・§4.2 | This Dedication limits no permission by field of endeavour, jurisdiction, purpose, scale, technology or the identity of any person or group. Commercial use is expressly permitted. | 「商用」が他の目的の列挙を限定するという誤読が生じる。人や集団を限定する読みが出る。 |
| 902・§4.3 | You may distribute the Work, and any adaptation or collection containing it, on any terms You choose, including this Dedication's terms or terms incompatible with them. | 元の許諾を消せると読まれる。§5 で提供者自身に禁じた制限が復活する。 |
| 903・§4.3 | Mere distribution alongside the Work subjects no other software to this Dedication. | 同梱を超えた派生物の処理、又は別途自ら適用したソフトの扱いにまで及ぶと読まれる。 |

[OSD](https://opensource.org/osd) 3、5、6、9 について、改変後の実行ファイルを販売し、同じ条件を維持し、別条件のツールと同梱する一つの事例で読む。販売者が元の提供者を兼ねるときも §5 を確認する。ソースの実際の取得可能性は O97 に分ける。

## 直接引用していなかった 4 条

100 事例は出典の改訂 106 通りと引用の除去 303 通りを個別に試す。直接引用した条番号は 51。残る 4 条には、下表の組を追加した。各組で出典 1 回と引用 2 回を変える。追加の 12 通りは上の再読件数に含めていない。

| 関連事例 | 条文 | 反例と再読の条件 |
|---|---|---|
| O83 | §§1.4、1.13 | 委託された自動処理の操作主体と依頼者の両方に許可が及ぶか。依頼者を除外した場合は読み直す。 |
| O21 | §§1.10、3.1 | 他の権利者の留保まで撤回できると誤読していないか。発信者、権限、時点を分ける。 |
| O67 | §§5.2、6.3 | 表示の削除と虚偽の推薦を生む改変を区別できるか。情報を付した者が無関係の第三者である場合も試す。 |
| O65 | §§9.2、2.7 | 一地域で約束が無効な場合、その無効が他地域の許諾も消すと読む経路がないかを確認する。 |

## 許諾や不行使の向きが逆になる反例

§2.2 冒頭の `The Dedicator grants You a licence` の `grants` を `does not grant` にした反例は、100 事例だけの照合では検出できなかった。根拠として別の語句が残るためである。そこで末尾の `check_direction` で §2.2 と §2.3 の授権文、§2.5 の不行使、§4.1 の不終了、§4.2 の受諾不要など 16 か所の主語・述語を別に確認する。各文を一つずつ逆向きにした 16 通りを、1.6 と G・H・I それぞれで検出した。

前回 A〜F の表は当初の 100 事例だけで同条件にそろえた。補助の検査は 1.6 と G・H・I に限る。この検査には、別の文で条件を追加したり、例外を拡張したりしても通過し得る限界がある。初見の読み手には、許諾者、受領者、対象、時点、例外、救済を事例ごとに答えてもらう。

## まだ必要な証拠

[OSI の審査手順](https://opensource.org/licenses/review-process) に沿い、条文で改善できることと実績を必要とすることを分ける。

1. O39・O50・O66 で、既存案に別紙を加えても残る具体的な不都合と、実際に困っている保守者を特定する。仮説は実績に数えない。
2. O53・O91 で、適用中の版と検討中の版を分離し、独立した採用はリリースと適用通知から確認する。
3. O1・O47・O62 で、放棄と同意、出願中の補償、受諾のない免責の法域別の未確認事項を記録する。ここで法律意見は得ていない。
4. O59・O71・O73 で起草経緯と本人による応答を確認する。この資料は内部検討用。公開討議に転送しない。
5. J1〜J3 は単独の回答同士が両立するかを調べる。相互に矛盾した場合は双方の根拠を再読し、事例ごとに判断を残す。

## 100 事例の索引

[共通 Issue 9543](https://github.com/yutapr0117-design/portfolio/issues/9543) ・ [検査プログラム PR 9544](https://github.com/yutapr0117-design/portfolio/pull/9544)。再読欄は前回の組合せで引用が変わる場合を示す。横線はその組合せで引用が変わらないという意味に限る。観点は各事例の主な確認先。

| ID | 課題 | 観点 | 再読 | Issue | PR |
|---|---|---|---|---:|---:|
| O1 | 放棄の可否を精査した専門家の記録を切り分ける | 起草・法的レビュー | — | [9545](https://github.com/yutapr0117-design/portfolio/issues/9545) | [9546](https://github.com/yutapr0117-design/portfolio/pull/9546) |
| O2 | 0BSD採用者が乗り換える必要を反証できる実験 | 既存案との差 | — | [9547](https://github.com/yutapr0117-design/portfolio/issues/9547) | [9548](https://github.com/yutapr0117-design/portfolio/pull/9548) |
| O3 | 無表示の商流で特許の由来を追う負担を測る | 既存案との差 | — | [9550](https://github.com/yutapr0117-design/portfolio/issues/9550) | [9552](https://github.com/yutapr0117-design/portfolio/pull/9552) |
| O4 | 限定的な校閲を全文の法的審査と誤認しない | 起草・法的レビュー | D E F | [9566](https://github.com/yutapr0117-design/portfolio/issues/9566) | [9571](https://github.com/yutapr0117-design/portfolio/pull/9571) |
| O5 | 概要にだけ現れる収益化制限を検出する読解試験 | OSD 6 | A B C D E F | [9598](https://github.com/yutapr0117-design/portfolio/issues/9598) | [9601](https://github.com/yutapr0117-design/portfolio/pull/9601) |
| O6 | 製品名を差し替えるだけの再利用性テストを超える | 再利用 | — | [9629](https://github.com/yutapr0117-design/portfolio/issues/9629) | [9633](https://github.com/yutapr0117-design/portfolio/pull/9633) |
| O7 | ミラー取得を独立採用に数えない証拠基準 | 利用実績 | — | [9656](https://github.com/yutapr0117-design/portfolio/issues/9656) | [9668](https://github.com/yutapr0117-design/portfolio/pull/9668) |
| O8 | 目的文を除去した読解で許諾の根拠を確かめる | 適用上の曖昧さ | E F | [9687](https://github.com/yutapr0117-design/portfolio/issues/9687) | [9688](https://github.com/yutapr0117-design/portfolio/pull/9688) |
| O9 | 語数で見えない照会時間と誤答を測る | 文法・構文 | — | [9697](https://github.com/yutapr0117-design/portfolio/issues/9697) | [9698](https://github.com/yutapr0117-design/portfolio/pull/9698) |
| O10 | 公有化と許諾の働きを四象限で点検する | 適用形態 | — | [9708](https://github.com/yutapr0117-design/portfolio/issues/9708) | [9711](https://github.com/yutapr0117-design/portfolio/pull/9711) |
| O11 | 氏名表示を省く配布で人格権条項を残す理由を試す | 独自の必要性 | F | [9549](https://github.com/yutapr0117-design/portfolio/issues/9549) | [9551](https://github.com/yutapr0117-design/portfolio/pull/9551) |
| O12 | 人格権放棄が無効な場合の同意と不行使を分ける | 適用上の曖昧さ | — | [9565](https://github.com/yutapr0117-design/portfolio/issues/9565) | [9568](https://github.com/yutapr0117-design/portfolio/pull/9568) |
| O13 | 特許保有者が採用を断る境界を具体化する | 利用実績 | F | [9591](https://github.com/yutapr0117-design/portfolio/issues/9591) | [9595](https://github.com/yutapr0117-design/portfolio/pull/9595) |
| O14 | ソフトウェア・処理結果・ライセンス文面を分類する | 適用上の曖昧さ | B C D E F | [9615](https://github.com/yutapr0117-design/portfolio/issues/9615) | [9626](https://github.com/yutapr0117-design/portfolio/pull/9626) |
| O15 | 権利ごとに文書を分けた場合の許諾漏れを検証する | 独自の必要性 | — | [9657](https://github.com/yutapr0117-design/portfolio/issues/9657) | [9660](https://github.com/yutapr0117-design/portfolio/pull/9660) |
| O16 | FAQを外して対価欠缺の抗弁を読み取れるか試す | 本文の完結性 | A B C D E F | [9681](https://github.com/yutapr0117-design/portfolio/issues/9681) | [9684](https://github.com/yutapr0117-design/portfolio/pull/9684) |
| O17 | 出力の例示から非自動の改変を除外する誤読を試す | OSD 3 | — | [9691](https://github.com/yutapr0117-design/portfolio/issues/9691) | [9695](https://github.com/yutapr0117-design/portfolio/pull/9695) |
| O18 | 同一ファイル内の部分指定と別条件の優先を追う | 適用上の曖昧さ | E F | [9704](https://github.com/yutapr0117-design/portfolio/issues/9704) | [9705](https://github.com/yutapr0117-design/portfolio/pull/9705) |
| O19 | 公有化が成立しても残る約束の執行根拠を問う | 適用上の曖昧さ | — | [9713](https://github.com/yutapr0117-design/portfolio/issues/9713) | [9714](https://github.com/yutapr0117-design/portfolio/pull/9714) |
| O20 | 将来の掲載変更と固定版の永続コストを切り分ける | 手続 | E F | [9730](https://github.com/yutapr0117-design/portfolio/issues/9730) | [9731](https://github.com/yutapr0117-design/portfolio/pull/9731) |
| O21 | 利用者が知らない第三者の利用拒否を切り分ける | 遵守の可否 | D E F | [9586](https://github.com/yutapr0117-design/portfolio/issues/9586) | [9594](https://github.com/yutapr0117-design/portfolio/pull/9594) |
| O22 | 管理者と第三者による同じ改訂の扱いを比較する | OSD 5 | E F | [9618](https://github.com/yutapr0117-design/portfolio/issues/9618) | [9631](https://github.com/yutapr0117-design/portfolio/pull/9631) |
| O23 | 提供者だけの免責が構造的な優位を生む範囲を示す | 許諾者の優位 | F | [9654](https://github.com/yutapr0117-design/portfolio/issues/9654) | [9664](https://github.com/yutapr0117-design/portfolio/pull/9664) |
| O24 | プロジェクト規約だけに投稿条件を移す反例を調べる | 再利用 | C E F | [9680](https://github.com/yutapr0117-design/portfolio/issues/9680) | [9683](https://github.com/yutapr0117-design/portfolio/pull/9683) |
| O25 | 本文を同梱しない識別子通知で検証できる事実を絞る | 本文の完結性 | D E F | [9690](https://github.com/yutapr0117-design/portfolio/issues/9690) | [9694](https://github.com/yutapr0117-design/portfolio/pull/9694) |
| O26 | 冒頭の定義から著作権許諾までの参照切れを探す | 文法・構文 | — | [9702](https://github.com/yutapr0117-design/portfolio/issues/9702) | [9709](https://github.com/yutapr0117-design/portfolio/pull/9709) |
| O27 | コードとデータを同梱してもソフトウェア単体で読めるか試す | 適用形態 | A B C D E F | [9716](https://github.com/yutapr0117-design/portfolio/issues/9716) | [9720](https://github.com/yutapr0117-design/portfolio/pull/9720) |
| O28 | 保護の有無が逆転しても残る許可を特定する | 独自の必要性 | A B C D E F | [9728](https://github.com/yutapr0117-design/portfolio/issues/9728) | [9733](https://github.com/yutapr0117-design/portfolio/pull/9733) |
| O29 | 機械起草・採否決定・法律意見を別々に開示する | 起草・法的レビュー | — | [9764](https://github.com/yutapr0117-design/portfolio/issues/9764) | [9765](https://github.com/yutapr0117-design/portfolio/pull/9765) |
| O30 | 非専門家起草への批判を条文参照の反証課題に変える | 文法・構文 | A B C D E F | [9772](https://github.com/yutapr0117-design/portfolio/issues/9772) | [9773](https://github.com/yutapr0117-design/portfolio/pull/9773) |
| O31 | 統合で初めて侵害し得る特許請求項を対照する | OSD 3 | E F | [9610](https://github.com/yutapr0117-design/portfolio/issues/9610) | [9620](https://github.com/yutapr0117-design/portfolio/pull/9620) |
| O32 | 特許の除外文を消す案と積極的な許諾を比較する | 独自の必要性 | — | [9635](https://github.com/yutapr0117-design/portfolio/issues/9635) | [9641](https://github.com/yutapr0117-design/portfolio/pull/9641) |
| O33 | 法令上の限度を一か所に集めたときの射程を試す | 文法・構文 | — | [9662](https://github.com/yutapr0117-design/portfolio/issues/9662) | [9670](https://github.com/yutapr0117-design/portfolio/pull/9670) |
| O34 | 管理者交代後に旧版へ新版が流入しないか試す | 許諾者の優位 | — | [9682](https://github.com/yutapr0117-design/portfolio/issues/9682) | [9685](https://github.com/yutapr0117-design/portfolio/pull/9685) |
| O35 | 不承認・審査継続・未提出を区別して記録する | 手続 | — | [9699](https://github.com/yutapr0117-design/portfolio/issues/9699) | [9701](https://github.com/yutapr0117-design/portfolio/pull/9701) |
| O36 | 公有化が通用しない配布先で直接許諾を引けるか調べる | OSD 7 | E F | [9715](https://github.com/yutapr0117-design/portfolio/issues/9715) | [9717](https://github.com/yutapr0117-design/portfolio/pull/9717) |
| O37 | 別文書への法律意見をACDへ流用しない比較を作る | 起草・法的レビュー | — | [9732](https://github.com/yutapr0117-design/portfolio/issues/9732) | [9762](https://github.com/yutapr0117-design/portfolio/pull/9762) |
| O38 | 映像を外してもソフトウェア向けの必要が残るか確かめる | 独自の必要性 | D E F | [9774](https://github.com/yutapr0117-design/portfolio/issues/9774) | [9775](https://github.com/yutapr0117-design/portfolio/pull/9775) |
| O39 | 異なる開発コミュニティで同じ不足を再現する条件を決める | 既存案との差 | F | [9776](https://github.com/yutapr0117-design/portfolio/issues/9776) | [9777](https://github.com/yutapr0117-design/portfolio/pull/9777) |
| O40 | 新規採用者が負う匿名性と登録実務の負担を測る | 遵守の可否 | — | [9779](https://github.com/yutapr0117-design/portfolio/issues/9779) | [9780](https://github.com/yutapr0117-design/portfolio/pull/9780) |
| O41 | OSD各項の確認と新規承認の判断を分離する | 手続 | — | [9665](https://github.com/yutapr0117-design/portfolio/issues/9665) | [9674](https://github.com/yutapr0117-design/portfolio/pull/9674) |
| O42 | 公有化後に複製を受けない製造者の許諾経路を追う | OSD 7 | E F | [9686](https://github.com/yutapr0117-design/portfolio/issues/9686) | [9689](https://github.com/yutapr0117-design/portfolio/pull/9689) |
| O43 | 有料サービスと提供済み複製の規則が衝突しないか試す | 適用上の曖昧さ | F | [9700](https://github.com/yutapr0117-design/portfolio/issues/9700) | [9703](https://github.com/yutapr0117-design/portfolio/pull/9703) |
| O44 | 関連会社名義の特許について支配の有無を二通り試す | 適用上の曖昧さ | — | [9707](https://github.com/yutapr0117-design/portfolio/issues/9707) | [9712](https://github.com/yutapr0117-design/portfolio/pull/9712) |
| O45 | 長い例外文の係り先を二人の読みで照合する | 文法・構文 | D E F | [9725](https://github.com/yutapr0117-design/portfolio/issues/9725) | [9726](https://github.com/yutapr0117-design/portfolio/pull/9726) |
| O46 | 無条件許諾で請求し得る主体と相手を入れ替えて検証する | 遵守の可否 | E F | [9766](https://github.com/yutapr0117-design/portfolio/issues/9766) | [9767](https://github.com/yutapr0117-design/portfolio/pull/9767) |
| O47 | 出願中と登録後の期間を分けて特許専門家への問を作る | 起草・法的レビュー | E F | [9781](https://github.com/yutapr0117-design/portfolio/issues/9781) | [9782](https://github.com/yutapr0117-design/portfolio/pull/9782) |
| O48 | 草案の比較作業と審査に出す版の境界を設ける | 手続 | — | [9783](https://github.com/yutapr0117-design/portfolio/issues/9783) | [9784](https://github.com/yutapr0117-design/portfolio/pull/9784) |
| O49 | 同じ利用に三つの効果を重ねる意味を反証する | 適用上の曖昧さ | F | [9785](https://github.com/yutapr0117-design/portfolio/issues/9785) | [9786](https://github.com/yutapr0117-design/portfolio/pull/9786) |
| O50 | 過去の採用障壁から現在の損失を推定しない対照を置く | 既存案との差 | — | [9787](https://github.com/yutapr0117-design/portfolio/issues/9787) | [9788](https://github.com/yutapr0117-design/portfolio/pull/9788) |
| O51 | 無表示のバイナリから許諾を発見する経路を試す | OSD 7 | E F | [9693](https://github.com/yutapr0117-design/portfolio/issues/9693) | [9696](https://github.com/yutapr0117-design/portfolio/pull/9696) |
| O52 | 集中管理下の使用料に三つの条文を同時に当てる | 適用上の曖昧さ | — | [9706](https://github.com/yutapr0117-design/portfolio/issues/9706) | [9710](https://github.com/yutapr0117-design/portfolio/pull/9710) |
| O53 | 自己採用した版と申請候補の実績を照合する | 利用実績 | — | [9721](https://github.com/yutapr0117-design/portfolio/issues/9721) | [9723](https://github.com/yutapr0117-design/portfolio/pull/9723) |
| O54 | スマートフォンからの投稿前に特許の説明が見えるか試す | 遵守の可否 | C E F | [9727](https://github.com/yutapr0117-design/portfolio/issues/9727) | [9729](https://github.com/yutapr0117-design/portfolio/pull/9729) |
| O55 | 独自性の説明から無権利の部分を引いて再評価する | 独自の必要性 | F | [9768](https://github.com/yutapr0117-design/portfolio/issues/9768) | [9769](https://github.com/yutapr0117-design/portfolio/pull/9769) |
| O56 | 普及と法律意見の欠落を相互に代用しない | 利用実績 | — | [9789](https://github.com/yutapr0117-design/portfolio/issues/9789) | [9790](https://github.com/yutapr0117-design/portfolio/pull/9790) |
| O57 | 機械学習の例を一般的な索引作成に置き換える | OSD 6 | — | [9791](https://github.com/yutapr0117-design/portfolio/issues/9791) | [9792](https://github.com/yutapr0117-design/portfolio/pull/9792) |
| O58 | 管理者の知名度を伏せて同じ評価軸を適用する | 手続 | F | [9794](https://github.com/yutapr0117-design/portfolio/issues/9794) | [9795](https://github.com/yutapr0117-design/portfolio/pull/9795) |
| O59 | 所有者の説明力を未見の反例で確かめる | 手続 | D E F | [9796](https://github.com/yutapr0117-design/portfolio/issues/9796) | [9797](https://github.com/yutapr0117-design/portfolio/pull/9797) |
| O60 | 生成された要約が訴訟時の失権を捏造しないか試す | 適用上の曖昧さ | F | [9798](https://github.com/yutapr0117-design/portfolio/issues/9798) | [9799](https://github.com/yutapr0117-design/portfolio/pull/9799) |
| O61 | 凍結直前の一語変更で再点検すべき範囲を決める | 手続 | — | [9800](https://github.com/yutapr0117-design/portfolio/issues/9800) | [9801](https://github.com/yutapr0117-design/portfolio/pull/9801) |
| O62 | 受諾がない利用で保証排除を主張できるか切り分ける | 適用上の曖昧さ | — | [9802](https://github.com/yutapr0117-design/portfolio/issues/9802) | [9803](https://github.com/yutapr0117-design/portfolio/pull/9803) |
| O63 | 配布先のパッケージ審査と識別子の判定を分ける | 利用実績 | E F | [9804](https://github.com/yutapr0117-design/portfolio/issues/9804) | [9805](https://github.com/yutapr0117-design/portfolio/pull/9805) |
| O64 | 実需の規模に左右されない重大欠陥の分類を設ける | 適用上の曖昧さ | E F | [9806](https://github.com/yutapr0117-design/portfolio/issues/9806) | [9807](https://github.com/yutapr0117-design/portfolio/pull/9807) |
| O65 | 契約が成立しない前提で撤回の主張を検討する | 適用上の曖昧さ | — | [9809](https://github.com/yutapr0117-design/portfolio/issues/9809) | [9810](https://github.com/yutapr0117-design/portfolio/pull/9810) |
| O66 | 0BSDに別紙許諾を添える代案で不足を再計測する | 独自の必要性 | — | [9811](https://github.com/yutapr0117-design/portfolio/issues/9811) | [9812](https://github.com/yutapr0117-design/portfolio/pull/9812) |
| O67 | 通知を除去した後の相反する販売条件の効力を追う | OSD 7 | B C F | [9813](https://github.com/yutapr0117-design/portfolio/issues/9813) | [9814](https://github.com/yutapr0117-design/portfolio/pull/9814) |
| O68 | 約束を知らない間接受領者の請求根拠を試す | OSD 7 | — | [9815](https://github.com/yutapr0117-design/portfolio/issues/9815) | [9816](https://github.com/yutapr0117-design/portfolio/pull/9816) |
| O69 | 異なる審査団体の通知維持に関する評価を別記する | 手続 | A B C D E F | [9817](https://github.com/yutapr0117-design/portfolio/issues/9817) | [9818](https://github.com/yutapr0117-design/portfolio/pull/9818) |
| O70 | 権利の存続期間と契約期間の読みを区別する | 適用上の曖昧さ | A B C D E F | [9819](https://github.com/yutapr0117-design/portfolio/issues/9819) | [9820](https://github.com/yutapr0117-design/portfolio/pull/9820) |
| O71 | 起草経緯の短縮で人と機械の役割が逆転しないか点検する | 起草・法的レビュー | — | [9718](https://github.com/yutapr0117-design/portfolio/issues/9718) | [9722](https://github.com/yutapr0117-design/portfolio/pull/9722) |
| O72 | 訓練の明示が別許諾の必要性を示唆しないか調べる | OSD 6 | A B C D E F | [9734](https://github.com/yutapr0117-design/portfolio/issues/9734) | [9763](https://github.com/yutapr0117-design/portfolio/pull/9763) |
| O73 | 内部の機械生成メモと本人による審査通信を区分する | 手続 | F | [9821](https://github.com/yutapr0117-design/portfolio/issues/9821) | [9822](https://github.com/yutapr0117-design/portfolio/pull/9822) |
| O74 | 別紙とオンライン解説を外した配布物で完結性を確かめる | 本文の完結性 | — | [9823](https://github.com/yutapr0117-design/portfolio/issues/9823) | [9824](https://github.com/yutapr0117-design/portfolio/pull/9824) |
| O75 | 売上規模と有料コピーの対価を切り離して検証する | OSD 1 | B C F | [9825](https://github.com/yutapr0117-design/portfolio/issues/9825) | [9826](https://github.com/yutapr0117-design/portfolio/pull/9826) |
| O76 | 説明的な名前の使用と公式認定を装う表示を比較する | 適用上の曖昧さ | — | [9827](https://github.com/yutapr0117-design/portfolio/issues/9827) | [9828](https://github.com/yutapr0117-design/portfolio/pull/9828) |
| O77 | 無関係な特許訴訟が許諾に影響しないか点検する | OSD 5 | F | [9831](https://github.com/yutapr0117-design/portfolio/issues/9831) | [9832](https://github.com/yutapr0117-design/portfolio/pull/9832) |
| O78 | 法令違反を新たな解除条件に読み替える経路を探す | OSD 6 | — | [9835](https://github.com/yutapr0117-design/portfolio/issues/9835) | [9837](https://github.com/yutapr0117-design/portfolio/pull/9837) |
| O79 | 倒産手続で一時停止と自動終了を分ける | 適用上の曖昧さ | A B C D E F | [9841](https://github.com/yutapr0117-design/portfolio/issues/9841) | [9842](https://github.com/yutapr0117-design/portfolio/pull/9842) |
| O80 | 短い定型句の一致を見落とす比較の限界を示す | 起草・法的レビュー | — | [9849](https://github.com/yutapr0117-design/portfolio/issues/9849) | [9851](https://github.com/yutapr0117-design/portfolio/pull/9851) |
| O81 | モデルの重みが提供されても改変用の形態を確認する | OSD 2 | A B C D E F | [9857](https://github.com/yutapr0117-design/portfolio/issues/9857) | [9859](https://github.com/yutapr0117-design/portfolio/pull/9859) |
| O82 | 訓練データへのアクセスと利用許可を切り分ける | OSD 2 | F | [9864](https://github.com/yutapr0117-design/portfolio/issues/9864) | [9866](https://github.com/yutapr0117-design/portfolio/pull/9866) |
| O83 | 結果の表示依頼が義務に変わる境界を試す | OSD 10 | — | [9871](https://github.com/yutapr0117-design/portfolio/issues/9871) | [9873](https://github.com/yutapr0117-design/portfolio/pull/9873) |
| O84 | 非独占の利用権者を所有者と同視する反例を置く | 適用上の曖昧さ | — | [9878](https://github.com/yutapr0117-design/portfolio/issues/9878) | [9880](https://github.com/yutapr0117-design/portfolio/pull/9880) |
| O85 | 既存条件を執行しない約束と追加の授権を対照する | 独自の必要性 | D E F | [9886](https://github.com/yutapr0117-design/portfolio/issues/9886) | [9889](https://github.com/yutapr0117-design/portfolio/pull/9889) |
| O86 | CC0の経緯と特許上の設計判断を別の証拠で扱う | 手続 | — | [9719](https://github.com/yutapr0117-design/portfolio/issues/9719) | [9724](https://github.com/yutapr0117-design/portfolio/pull/9724) |
| O87 | 用途別の名称を消しても差が残るか比較する | 独自の必要性 | — | [9770](https://github.com/yutapr0117-design/portfolio/issues/9770) | [9771](https://github.com/yutapr0117-design/portfolio/pull/9771) |
| O88 | 履歴のない配布物で初回統合の時点を特定できるか試す | 適用上の曖昧さ | E F | [9895](https://github.com/yutapr0117-design/portfolio/issues/9895) | [9897](https://github.com/yutapr0117-design/portfolio/pull/9897) |
| O89 | 専門家の推奨と正式な申請要件の出典を分ける | 起草・法的レビュー | — | [9899](https://github.com/yutapr0117-design/portfolio/issues/9899) | [9903](https://github.com/yutapr0117-design/portfolio/pull/9903) |
| O90 | 委員の見解と最終判断の違いを時系列で追う | 手続 | B C F | [9904](https://github.com/yutapr0117-design/portfolio/issues/9904) | [9907](https://github.com/yutapr0117-design/portfolio/pull/9907) |
| O91 | 他の権利者による採用を無断の再掲と区別する | 利用実績 | — | [9910](https://github.com/yutapr0117-design/portfolio/issues/9910) | [9911](https://github.com/yutapr0117-design/portfolio/pull/9911) |
| O92 | 埋め込みと原文複製を同じ検索結果で識別する | 文法・構文 | — | [9916](https://github.com/yutapr0117-design/portfolio/issues/9916) | [9917](https://github.com/yutapr0117-design/portfolio/pull/9917) |
| O93 | 公開中の狭い仮説が確定解釈として引用されるリスクを試す | 適用上の曖昧さ | E F | [9923](https://github.com/yutapr0117-design/portfolio/issues/9923) | [9926](https://github.com/yutapr0117-design/portfolio/pull/9926) |
| O94 | 上流への支払いを伴う再許諾で権利の欠落を特定する | OSD 7 | — | [9931](https://github.com/yutapr0117-design/portfolio/issues/9931) | [9933](https://github.com/yutapr0117-design/portfolio/pull/9933) |
| O95 | 明文の無条件規定を外したときの分類の変化を問う | 適用上の曖昧さ | E F | [9937](https://github.com/yutapr0117-design/portfolio/issues/9937) | [9941](https://github.com/yutapr0117-design/portfolio/pull/9941) |
| O96 | 管理者が後任を指定せず不在になった場合を調べる | 再利用 | — | [9945](https://github.com/yutapr0117-design/portfolio/issues/9945) | [9948](https://github.com/yutapr0117-design/portfolio/pull/9948) |
| O97 | バイナリ許諾と改変用ソースの提供状況を別に判定する | OSD 2 | A B C D E F | [9953](https://github.com/yutapr0117-design/portfolio/issues/9953) | [9956](https://github.com/yutapr0117-design/portfolio/pull/9956) |
| J1 | 法的裏付けが薄い長文を読み切る価値があるか比較する | 独自の必要性 | F | [9964](https://github.com/yutapr0117-design/portfolio/issues/9964) | [9965](https://github.com/yutapr0117-design/portfolio/pull/9965) |
| J2 | 別フォークへの移植で投稿同意と初回統合の記録をつなぐ | 適用上の曖昧さ | C E F | [9968](https://github.com/yutapr0117-design/portfolio/issues/9968) | [9971](https://github.com/yutapr0117-design/portfolio/pull/9971) |
| J3 | 通知が消え公開解説だけが残ったときの誤誘導を再現する | 本文の完結性 | E F | [9977](https://github.com/yutapr0117-design/portfolio/issues/9977) | [9978](https://github.com/yutapr0117-design/portfolio/pull/9978) |

## 再現手順

[比較時の main](https://github.com/yutapr0117-design/portfolio/tree/b78957d50cf2dd0dcbcfcf872e02c7b4c2b404c5) と同じ審査資料・計測用スクリプトを用いる。このディレクトリに [verify.py](https://github.com/yutapr0117-design/portfolio/blob/780016674cc182bdd73ab658944208d01f5b85ab/docs/architecture/acd-1.7-review/verify.py) と上の 100 ファイルをそろえ、前回の [試案集](https://github.com/yutapr0117-design/portfolio/blob/4291bd956948dfd5cafb7c0235f810b937f65cfd/docs/architecture/acd-1.7-trials/README.md) を元の場所に置く。個別に検査するときは一つの事例と verify.py でよい。以下は全件用で、ルートから Python 3 の通常モードで実行する。入力ファイルは変更しない。

~~~sh
python3 docs/architecture/acd-1.7-review/verify.py --self-test
python3 docs/architecture/acd-1.7-review/verify.py --complete --mutate
python3 - <<'PY'
from pathlib import Path
import sys, json
sys.path.insert(0, ".github/scripts")
import measure_trial_book as book
sys.path.insert(0, "docs/architecture/acd-1.7-review")
import verify as v
cases = [json.loads(v.FENCE.findall(v.read(path))[0], object_pairs_hook=v.unique_keys)
         for path in sorted(v.HERE.glob("[OJ][0-9]*.md"))]
sources = v.rows(v.read(v.MAP), "O")
assert len(cases) == 100 and {r["id"] for r in cases} == set(sources) | v.JOINT
draft = v.read(v.DEFAULT)
trials = v.read(Path("docs/architecture/acd-1.7-trials/README.md"))
prior = v.read(v.LIC / "ACD-1.6-SEVENTH-CLARITY-TRIAL.md")
n, title, pairs = book.sections(prior, 275, 275)[0]
assert "T441" in title and pairs[0]["clause"] == "10.4"
groups = {
    "A": "10,12,13,24,28,49,52,54,59,62,65,70,93,97",
    "B": "7,10,11,12,13,23,24,28,47,48,49,52,54,59,62,65,70,93,97",
    "C": "7,10,11,12,13,23,24,28,47,48,49,52,54,59,62,65,70,92,93,97",
    "D": "10,12,13,18,20,24,28,29,40,42,49,52,54,59,62,64,65,70,71,85,93,97",
    "E": "8,10,12,13,17,18,20,21,24,25,27,28,29,31,32,40,42,45,49,52,54,55,56,59,60,61,62,64,65,66,69,70,71,72,73,74,79,80,81,82,83,85,87,88,90,92,93,95,96,97,98,100",
    "F": "1-100",
}
fixed = v.rows(v.read(v.REGISTER), "B")
for key, path in [("applied", Path("LICENSE")), ("freeze", v.LIC / "FROZEN.md"), ("gate", v.LIC / "ACD-1.6-GATE.md")]:
    fixed[key] = v.norm(v.read(path))

def affected(rows):
    after = book.simultaneous(draft, rows) if rows else draft
    evidence = {**fixed, **v.clauses(after)}
    assert set(v.clauses(after)) == set(v.clauses(draft))
    hits = {r["id"]: v.problems(r, sources, evidence) for r in cases}
    return {k: p for k, p in hits.items() if p}

assert not affected([])
predicates = [
    ["2.2","The Dedicator grants You a licence to exercise all Covered Rights","grants","does not grant"],
    ["2.3","The Dedicator grants You a licence under the Patent Claims","grants","does not grant"],
    ["2.5","The Dedicator covenants not to assert or exercise against You","not to","to"],
    ["2.6","The Dedicator waives all the Dedicator's Moral Rights in the Work","waives","does not waive"],
    ["3.1","The Dedicator makes no Reservation in respect of the Work","no Reservation","a Reservation"],
    ["4.1","No permission given here terminates or narrows","No permission","Every permission"],
    ["4.2","You need not know of or accept this Dedication","need not","must"],
    ["4.3","You may distribute the Work","may","may not"],
    ["5.1","The Dedicator covenants that it will not, by contract","will not","will"],
    ["5.2","The Dedicator covenants not to assert rights in respect of any technological measure","not to","to"],
    ["5.3","The Dedicator covenants not to assert that","not to","to"],
    ["6.5","Section 6 imposes no condition upon You","no condition","a condition"],
    ["7.1","This Dedication is made irrevocably","irrevocably","revocably"],
    ["8.2","Section 8.2 does not limit an order to perform a covenant","does not limit","limits"],
    ["9.1","the one giving You more prevails","more","less"],
    ["10.7","They are not terms of the Work","are not","are"],
]
def check_direction(e):
    lost = [k for k, phrase, _, _ in predicates if e[k].count(phrase) != 1]
    if lost:
        raise ValueError("re-read direction " + str(lost))

def test_direction(e):
    check_direction(e)
    for k, phrase, old, new in predicates:
        changed = dict(e)
        changed[k] = e[k].replace(phrase, phrase.replace(old, new, 1))
        try:
            check_direction(changed)
        except ValueError as exc:
            assert str(exc) == "re-read direction " + str([k])
        else:
            raise AssertionError(k)
    print("Direction changes caught", len(predicates))

controls = [
    ("O83", "1.4", "its operator and anyone on whose behalf it acts", "1.13", "or any Result"),
    ("O21", "1.10", "a rightsholder purports to withhold", "3.1", "power to withdraw"),
    ("O67", "5.2", "by or on behalf of the Dedicator", "6.3", "false representation"),
    ("O65", "9.2", "severed there only", "2.7", "whether or not another is effective"),
]
def audit(text):
    e = {**fixed, **v.clauses(text)}
    test_direction(e)
    keys = {k for r in cases for k, _ in r["anchors"]}
    missing = set(v.clauses(text)) - keys - {"header"}
    assert missing == {r[1] for r in controls}, missing
    changes = 0
    for case, key, phrase, other, phrase2 in controls:
        r = {"id": case, "rows": {case: v.digest(sources[case])},
             "anchors": [[key, phrase], [other, phrase2]]}
        changes += v.verify(r, sources, e, True)
    assert changes == 12
    print("Supplement", len(missing), "clauses,", changes, "single faults")

audit(draft)
singletons = {r[0]: affected([r]) for r in book.selected(trials, "1-100")}
print("Re-read after individual edits", [k for k, v0 in singletons.items() if v0])
for name, spec in groups.items():
    rows = book.selected(trials, spec)
    if name == "B":
        rows.append((n, title, pairs[:1]))
    hits = affected(rows)
    print(name, len(hits), sum(map(len, hits.values())), sorted(hits, key=lambda k: (k[0], int(k[1:]))))
from _lib_draft_markers import EFFECT_MARKERS_468U, gap_losses, state_hits
from _lib_legal_holes import ledger_text
from moved_clauses import clauses
ledger = ledger_text(v.LIC, "1.6")
G = [r for r in book.selected(trials, groups["A"]) if not affected([r])]
H = [r for r in book.selected(trials, groups["B"]) if not affected([r])] + [(n, title, pairs[:1])]
I = H + [
    (901, "commercial", [dict(clause="4.2",
        old="purpose, scale, or the identity of any person, group, or technology.",
        new="purpose, scale, technology or the identity of any person or group. Commercial use is expressly permitted.")]),
    (902, "distribution", [dict(clause="4.3",
        old="on any terms You choose, including terms incompatible with this Dedication.",
        new="on any terms You choose, including this Dedication's terms or terms incompatible with them.")]),
    (903, "aggregation", [dict(clause="4.3",
        old="do not narrow what the Dedicator gives.",
        new="do not narrow what the Dedicator gives. Mere distribution alongside the Work subjects no other software to this Dedication.")]),
]
for label, selection in [("G", G), ("H", H), ("I", I)]:
    combined = book.simultaneous(draft, selection)
    audit(combined)
    c = clauses(combined)
    print(label, [r[0] for r in selection], affected(selection))
    print("468u, d, r", sum(p not in c.get(k, "") for k, p in EFFECT_MARKERS_468U),
          len(gap_losses(combined)), sum(map(len, state_hits(c))))
    book.joint(draft, combined, ledger)
PY
~~~

AI-generated by OpenAI Codex. この表は語句の確認と読解順の提案に用いる。法的評価や OSI の採否の予測には用いない。
