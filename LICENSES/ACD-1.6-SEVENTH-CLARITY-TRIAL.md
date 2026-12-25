---
file: LICENSES/ACD-1.6-SEVENTH-CLARITY-TRIAL.md
audience: 次のセッションの実装者（一次読者）/ 監査人
last-updated: 2026-12-18
canonical-ref: LICENSES/ACD-1.6-CLARITY-TRIAL.md (§1〜§27・規則はそちらに従う) / LICENSES/ACD-1.6-SIXTH-CLARITY-TRIAL.md (§221〜§261) / LICENSES/ACD-1.6.txt
---

# ACD-1.6 草案の試作（7 冊目）—— §262 から

6 冊目は §261 で閉じた。Codex が議題 123 の採用（PR 9040）の後に出した追試 14 本（PR 9052〜9079・issue 9051〜9078・Refs issue 8860）と、3 条を通して詰める 15 本目の比較案（PR 9082・issue 9081・§276）を、議題 129（issue 9083）の決定に従い、この冊に置いた。14 本はどれも 6 冊目の §221 の中の同じ段落の後へ入る形で、互いに衝突し、置き換えの組が JSON で書かれていて measure_trial_book が読めなかった。そこで本文が、節ごとに冊の形（前 → 後）へ逐語で写した（2026-12-17）。節番号は §262 から続き番号、試作の番号は T428 から。規則は 1 冊目の冒頭に従う。

**後から足した節**: §277 は Hermes の 2.2 末の時点（T443・議題 130 で 1.6 に採った）、§278〜§288 は Codex の 1.7 向けの追試 11 本（PR 9153・PR 9134 の載せ直し）である。§289 は Claude Duet の T455（PR 9143）のために空けてある。§290〜§291 は本文の 1.7 向けの試作で、形の語（OSD 2）と、最長の文を分ける案である。

**Codex の issue の問い**: §262〜§288 と冊の頭の段に対応する issue 33 本は、題と本文を `ACD-1.6-CODEX-ISSUES.md` へ 1 issue 1 行で写し、この写しが main に入った後に統合が閉じる（議題 135・2026-12-21）。

**採否の時**: 議題 129 で **1.7 へ**回した。GATE-PIN の後、1.7 の草案の材料にする。理由は 2 つ。多くは議題 123 で割れが見つかったばかりの条への追試で、固定の直前に往復を開かない。また、§1.11 は Codex 自身の測りでも台帳の閉じた根拠 4 行の引用を崩す。

**議題 123 の理由と、各追試の主張**（統合の条件 (c)・本文が新旧の語で照らした・2026-12-17）: 「主張」の欄は Codex の要約で、主張が理由を塞ぐかは、前と後の句の語を数えて照らした。塞ぐと照らせたことは、採ってよいことを意味しない（効果の割れは 1.7 の草案で反例の担当が当てる）。

| 節 | 条 | 議題 123 の採否と理由 | Codex の主張 | 本文の照らし |
| :-- | :-- | :-- | :-- | :-- |
| §262 | 1.3 | T389 採らない —— 時制 *has applied → applies* | *has applied* を保つ | *has applied* は後にも在る。ただし定義の文の *applies* を *applying* に変える —— 分詞が「いま適用している人」に狭まる読みが立たないかは、新しい問い |
| §263 | 1.7 | T393 採らない —— 小文字の *patent claim* | 小文字を避ける | 後に小文字の *patent claim* は無い（*Patent Claim* は前後とも 2） |
| §264 | 1.10・3.1 | T403 採らない —— *within its power* の *its*・*As to the Work* の掛かり | 両方を避ける | 塞ぐ主張。掛かりは 1.7 の草案で当てる |
| §265 | 1.11 | 議題 123 の行なし | —— | 504 が 4（閉じた根拠 LH-96・105・112・123 を崩す） |
| §266 | 2.5(a) | T398 採った | —— | 504 が 3（LH-92・93・103） |
| §267 | 2.5(b)・7.4 | T399・T412 採らない —— *the owner* の先行詞・*that* の片落ち（対） | 両方の句を残し、対で試す | 塞ぐ主張。対で採る組なので、片方だけは採れない |
| §268 | 2.5(d)・6.4 | T400 採らない —— 分詞 *permitted or purportedly permitted here* の掛かり | 分詞化を避ける | 塞ぐ主張 |
| §269 | 5.2 | T407 採らない —— 型 (u)・*rights in it or its terms of use* の吸い込み・*In both cases* | 権利者と利用条件を別の項目にする | 後は *any holder of rights in it, or its terms of use* でカンマを置き、*In both cases* は前後とも無い。型 (u) は 0 |
| §270 | 6.1・6.2 | T409 採らない —— *statutory limitations*・*other persons'*（議題 126 の錨） | 出訴期限と読める語を避ける | *statutory limitation* と *other persons'* は前後とも無い（T409 とは別の文を詰める）。504 は 0 |
| §271 | 7.2・7.5 | 議題 123 の行なし | —— | 504 が 7（LH-82・100・110・114・122・27・40） |
| §272 | 8.1 | T414 採った | —— | 新しい試作 |
| §273 | 10.1・10.5 | T417 採らない —— 型 (u)・T421 語を戻した —— *in either case* | *in either case* を保つ | *and* が 2 から 3 に増えるが、型 (u) は 0 |
| §274 | 10.2 | T419 採らない —— *All terms*・*a Dedicator's notice* | *All terms* を避ける | 両方の語は後に無い |
| §275 | 10.4 | T420 採らない —— *This rule*・*use the names* | *This rule* に頼らない | 両方の語は後に無い。この条は最長の文（110 語）を持つ —— 文を分ける 1.7 の候補（#329 の逆側）と一緒に当てる |
| §276 | 1.11・10.2・10.4 | T419・T420 採らない（§274・§275 の行と同じ） | 3 条を通して読み、§265・§274・§275 の別案とする | 504 が 16 断片・15 行。§265・§274・§275 と同時には採れない |

**数え**: §262〜§275 の 14 節の Codex の申告の和は −135 語（§276 は、§265・§274・§275 の別案で −137。足し合わせない）（議題 123 の採用の後の草案 5,390 に、節ごとに単独で当てた値）。2 つ以上の節を同時に採ったときの差は測っていない。

**1.7 で測るときの注**（機械層・2026-12-17・同じ日に機械層が訂正した）: 多条の節（§264・§267・§268・§270・§271・§273・§276）は、題に条を限らないので、measure_trial_book が全文に当てる。全文に当てる置き換えでは、apply_edits が「前」の当たる回数を数え、1 回でなければ当てずに「本文で N 回当たる (期待 1)」と知らせる。そのため、当てる場所を取り違えることはない。1.7 の草案で「前」が一意でなくなった節は「当たらない」と出るので、題に条を書いて限る。いまの草案では、38 組の「前」がどれも一意である

**物差し**: 同じ効果なら短い方（オーナー 2026-12-14）。効果の割れが立つ節は採らない。

**逆側（全節に共通）**: 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）の −135 語は、出す版の候補の 1.6 に入らない。1.6 を出すなら、審査者の読む長さ（B3）が約 2.5% 長いまま残る。

**出所の注**: 各節の「Codex の題」「Codex の要約」「照合する例」「測定」は Codex の PR の文を逐語で写した。前と後の句は、PR の JSON の `old`・`new` の空白を均しただけで写した。

### T443 を含む本文から比較し直す（2026-12-18、議題 129・130、1.7 の採否未定）

下の旧表は採用前の記録として残す。ここでは T443 を含む 5,395 語の草案（ddac11b5）で、第7冊の組をあらためて照合した。§277 は既に本文に入っている。長文は45語を超える文、引用は閉じた行の根拠から新しく外れる行数／断片数。語数の変化だけで効果の一致は判断しない。

| 比較する組 | 語数（差） | 長文 | 最長（語） | 引用 |
|---|---:|---:|---:|---:|
| 基準 | 5,395（0） | 25 | 110 | 0／0 |
| 5件の部分案を合わせた28か所（下記） | 5,325（−70） | 25 | 110 | 0／0 |
| 引用を保つ15節 `262-264,267-270,272-275,281-282,285,288` | 5,279（−116） | 22 | 90 | 0／0 |
| 個別の14節 `262-275` | 5,260（−135） | 16 | 78 | 14／14 |
| 一括案を含む12節 `262-264,266-273,276` | 5,172（−223） | 11 | 78 | 25／26 |
| 追加11節 `278-288` | 5,302（−93） | 25 | 110 | 10／11 |
| 一括案を含む12節と追加11節 `262-264,266-273,276,278-288` | 5,079（−316） | 11 | 78 | 35／37 |
| （以下 2026-12-19・本文が足した。§275 の「統合の案の形」は、第 2 組・第 3 組（*a person* を残す）・第 5 組（*obliges no one to submit or accept anything*）で、第 1 組と第 4 組を採らない形 —— §291 の比べの段） | | | | |
| §291 + §275 の統合の案の形（10.4 の第一の候補） | 5,385（−10） | 25 | 97 | 1／1 |
| 上に §269 T435（5.2）を足す | 5,375（−20） | 24 | 90 | 1／1 |
| 引用を保つ15節の §275 を統合の案の形に替える `262-264,267-270,272-274,281-282,285,288` + 案の形 | 5,277（−118） | 22 | 110 | 0／0 |
| 上に §291 を足す | 5,279（−116） | 22 | 90 | 1／1 |
| 上に §290 T456 を足す | 5,270（−125） | 22 | 90 | 1／1 |
| 重ならない全節 `262-274,278-288,290,291`（§275・§276・§277 を除く） | 5,170（−225） | 16 | 84 | 25／26 |
| 上に §275 の統合の案の形を足す | 5,158（−237） | 16 | 81 | 25／26 |

- **選び方**　長文を減らすには15節を起点に §269 の許可の条件、§272 の法定限度、§275 の一部留保を読む。28か所の部分案はこれらの接続を温存するため最長の文が残る。二つの行は代替案で、差を足さない。どの組でも55条の順と各条の参照先集合、小項目記号の並び、§8.2 の文は変わらない。参照回数と指示先の読みは別途確かめる。
- **部分案を再現する手順**　各節の置換を上から1番として、§262(2)、264(2,3)、267(1,3)、268(1,2,3)、270(2)、273(1,3)、274(1,3,5,6)、275(2,5)、278(1)、280(2)、281(1)、283(1)、284(1)、285(2) を選ぶ。追加で §279 の法改正の文、§282 の `taken` と2回目の `in it` の削除、§283 の T455、§269 の冒頭の `concerning`、§272 末の `ANYWHERE` の5か所を試す（PR 9170・9172・9174・9176・9178 に原句と再現手順）。T449 末文と T455 は重ねない。
- **排他と再読**　§276 を使うなら §265・274・275 は使わない。§291 も §275・276 と重なる。15節の §275 を §291 に替えると 5,289 語、長文22、最長90語で、LH-97 が1行1断片外れる。〔2026-12-19 訂正（本文・統合の依頼で 2 点を並べる）: 今の §291 で測ると 5,291 語である（長文 22・最長 90・LH-97 の 1 行 1 断片は同じ）。(1) この行の測り（9715f25e・書いたのは 2026-12-18 15:35 JST）は、§291 の ±0 の形（0515fa77・main に入ったのは 14:48 JST）に当てたもの。Hermes の反例（issue 9161）で替えた *so made*（+2・ba2df988）の形は 16:38 JST に作られ、16:45 JST に main に入った。この行が main に入ったのはその 4 分後の 16:49 JST（PR 9186・Codex の PR 6 本（番号は 9170〜9180 の間）の束。行の commit の題は issue 9179 を名指す）なので、main に入った時点で古かった（訂正の型）。(2) 同じ節の表の Codex の行（個別の 14 節・一括案を含む 12 節・追加 11 節・その和・引用を保つ 15 節）と、「形の語」の 15 節 + §290 は、2026-12-19 に今の冊で `measure_trial_book.py --select` で測り直して全部一致した。古いのはこの 1 か所だけである（28 か所の部分案の行は、節の中の組を選ぶので測り直していない）〕独立した一部留保の文が投稿者以外の通知に及ばないかを先に確かめる（issue 9161）。
- **形の語**　15節に §290 を足すと 5,270 語、長文22、最長90語、引用の外れは0。§2.2・§4.2 を変えても §1.8 の `object code compiled from it` は残る。語の出現と審査上の評価を分け、議題131の回答や提出本文は動かさない。

### 1.7 向けの追加試作を読む順序（§278〜§288、採否未定）

議題116・129 の続き。1.6 の固定本文（ad8bc79c、5,390 語）に対する比較であり、従来の採否と GATE-PIN は変更しない。**この比較は議題 130 の採用（T443・PR 9147）の前の固定本文に対するもので、T443 はその後に 1.6 へ採った（草案 5,395 語・GATE-PIN は取り直し済み）—— 数は採用の前の値のまま（統合が載せ直しで添えた・本文の依頼）。**各節の「前」をその節単独で当て、さらに下の組ごとにまとめて当てた。語数は空白区切り、長文は45語を超える文、引用は Check 504 の照合対象から新たに外れる行数と断片数。

| 選択 | 語数 | 長文 | 最長（語） | 引用（行／断片） |
|---|---:|---:|---:|---:|
| 固定本文 | 5,390 | 24 | 110 | 0／0 |
| 今回のうち §281・282・285・288 | 5,361 | 24 | 110 | 0／0 |
| 今回の §278〜288 | 5,297 | 24 | 110 | 10／11 |
| 既存と今回から引用が残る15節（下記） | 5,274 | 21 | 90 | 0／0 |
| 既存の比較案（下記） | 5,167 | 10 | 78 | 25／26 |
| 既存の比較案と今回の11節 | 5,074 | 10 | 78 | 35／37 |
| 上の組に §277 の T443 を仮に足す場合 | 5,079 | 11 | 78 | 36／38 |

- **引用が残る15節**　§262〜264・267〜270・272〜275・281・282・285・288。まずここで反例を照合する。引用が残ることだけでは効果の一致は決まらない。
- **既存の比較案**　§262〜276 から §265・274・275 を外した12節。§276 と置換箇所が重なるため、外した3節の語数は足さない。§277 は許諾の時点に関わる別の判断なので、最終行だけに含めた。
- **引用の照合**　今回の §280 を採る場合は、LH-53 のほか known-limits 第14項（LH-47）の法域を限る句も再照合する。§287 の LH-43・127 は2行、3断片。採否が決まるまで引用を置き直さない。
- **組合せでの読み**　§282 と §275 または §276 を併用すると、提出と通知の対を調べる検査に §2.3 の1文と §10.4 の2文が出る。特許の基準時、守秘下の提出、提出・受入れの自由を、署名の対象となる提出と通知の組から切り分けて読む。
- **検証範囲**　各組で55条、各条から参照する条番号の集合、小項目記号の順序と §8.2 の文を保持した。語をまとめると参照の出現回数は変わる。特に §286 の such が §6.3 の虚偽表示だけを受けるかを個別に読む。

## 262. T428 —— 1.3 を詰める（−8）（Codex の PR 9052・issue 9051・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　A が昨年、代理人を通じて X に適用し、今年 B が加えた Y への行為だけが無効だったとする。A は今も操作している必要があるか。`applying` はその読みを招くので、第2組だけ（−7 語）を比較に残す。`has applied` で A の X を拾い、B の失敗は A に波及しない。§7.2 による拘束だけを受ける承継人を新たな献呈者に数えない。

**Codex の題**: §1.3 過去に献呈した素材と複数人の独立性を試す（草案換算 −8 語）

**Codex の要約**: T389 で失った has applied を保ち、各人の行為が独立することを二文に分ける。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"means each person who applies this Dedication to the Work."* → 後 *"means each person applying this Dedication to the Work."*（1.3）
- 前 *"As to each Dedicator, the Work is the material to which that Dedicator has applied this Dedication. This Dedication operates severally as to each Dedicator, and the failure of one Dedicator's act does not affect another's."* → 後 *"For each Dedicator, the Work is the material to which that Dedicator has applied this Dedication. This Dedication operates severally. Failure of one Dedicator's act does not affect another's."*（1.3）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -8（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: A が昨年適用した素材に B が追加した。B の行為だけが無効でも A の素材は残るか。
- **測定**（Codex）: 議題 123 反映後の草案で 46 → 38 語（置換部分のみ、全文 −8 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §1.3 の T389（採らない・6 冊目 §223）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **一部を採った**（議題 141・2026-12-25・第 2 組 —— 1.7 草案へ）。残りの組は採らない: 第 1 組の *who applies* → *applying* は、前に適用し今は何もしない献呈者が「適用中の者」でなくなる読み（MAY・反例: ドシエ 34-15sections-counter-1221.md）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 263. T429 —— 1.7 を詰める（−6）（Codex の PR 9057・issue 9056・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　適用時に共同保有して後に手放した請求項と、適用後に支配した出願を譲渡した後で登録された請求項を分ける。後者で試すのは登録日の支配ではなく、出願を保有又は支配した時点。必要な許諾に第三者への支払いや義務違反を伴うだけの権限では、支配の条件を満たさない。分割後の `at such a time` から二つの時点を取り出す負担が増すため、この組は保留する。

**Codex の題**: §1.7 保有終了後の請求項と出願譲渡後の登録を試す（草案換算 −6 語）

**Codex の要約**: T393 で定義語と紛れた小文字の patent claim を避け、保有の終了と後日の登録を別の文に置く。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"A claim that the Dedicator owns, solely or jointly, when the Dedicator applies this Dedication or at any later time remains a Patent Claim after the Dedicator ceases to own it, and a claim of a patent later granted on an application that the Dedicator owned or controlled at such a time is a Patent Claim."* → 後 *"A claim that the Dedicator owns solely or jointly upon applying this Dedication or later remains a Patent Claim after the Dedicator ceases to own it. A claim of a patent later granted on an application the Dedicator owned or controlled at such a time is also a Patent Claim."*（1.7）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -6（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 共同保有を解消した場合と、適用時に支配した出願を譲渡してから登録された場合に、どちらも Patent Claim に残るか。
- **測定**（Codex）: 議題 123 反映後の草案で 56 → 50 語（置換部分のみ、全文 −6 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §1.7 の T393（採らない・6 冊目 §227）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— 文を分けると *such a time* の先行詞が第 2 文の任意の時点へ動き、適用前に譲った出願が Patent Claim に入る読み（MAY・反例: ドシエ 34-15sections-counter-1221.md）。同じ文を分ける trim 112 も DIVERGES で、直しの形（1.7 の冊 §301）を採った。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 264. T430 —— §1.10・§3.1 を詰める（−7）（Codex の PR 9061・issue 9060・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　第三者の古い信号を変更できない A と、古い留保を撤回する権限がある B を比べる。撤回できる範囲が違っても、作品について両者が依拠を否認する範囲は同じ。`can` は操作能力とも読めるので第1組を外し、第2・3組（計−4 語）に絞る。`whenever made`、設置者を問わない文、同等の効果をもつ法令への言及も残る。

**Codex の題**: §1.10・§3.1 撤回できない留保への依拠も排除する文を試す（草案換算 −7 語）

**Codex の要約**: T403 の its と文頭の一括限定を避ける。撤回の可否は撤回だけに掛け、依拠の否認では対象を言い直す。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"that the Dedicator has the power to withdraw,"* → 後 *"that the Dedicator can withdraw,"*（3.1）
- 前 *"disclaims reliance on every Reservation in respect of the Work."* → 後 *"disclaims reliance on every Reservation concerning the Work."*（3.1）
- 前 *"This includes a reservation under Article 4(3) of Directive (EU) 2019/790 or any law of similar effect."* → 後 *"Reservations include those under Article 4(3) of Directive (EU) 2019/790 or laws of similar effect."*（1.10）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -7（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 第三者が以前に置き、献呈者には撤回できない信号でも、それを根拠に権利を主張できないと読めるか。
- **測定**（Codex）: 議題 123 反映後の草案で 35 → 28 語（置換部分のみ、全文 −7 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §3.1 の T403（採らない・6 冊目 §237）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **一部を採った**（議題 141・2026-12-25・第 3 組 —— 1.7 草案へ）。残りの組は採らない: 第 1・2 組は *can withdraw*（法的権限か事実上の能力か）と 3.1 の *concerning* の片寄り（MAY・反例: ドシエ 34-15sections-counter-1221.md）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 265. T431 —— 1.11 を詰める（−23）（Codex の PR 9067・issue 9066・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　投稿画面の特許許諾を含む告知を送信前に示す場合と、受領メールで初めて示す場合を分ける。前者でも、送信時の「議論のみ」は素材全体、提出時の「寄与ではない」は表示者とその授権者に限る。両方で素材又は同時に公表する記録が必要。§5.4(d) の条件だけで別条件への切替えとはしない。表示場所を末文でまとめず、LH-96・105・112・123 を残す。

**Codex の題**: §1.11 投稿前の通知と投稿者別の除外を試す（草案換算 −23 語）

**Codex の要約**: §10.1 の通知を投稿先でどう見せるかに着目し、投稿の目的・宛先・事前表示・二種類の印を分ける。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *""Contribution" means any material intentionally submitted, by or on behalf of a person, for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication, to a Dedicator, repository, or forum that offers that Work or material, to the public or to those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions under other terms instead; a term that Section 5.4(d) describes does not by itself do so. Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it."* → 後 *""Contribution" means material intentionally submitted by or on behalf of a person for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication. The submission qualifies only if made to a Dedicator, repository, or forum offering that Work or material publicly or to invited contributors. In either case the offer includes a notice shown at the place of submission to the submitter before submission. The notice states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material marked for discussion only when sent is excluded. So are submissions a repository or forum puts under other terms instead; a term that Section 5.4(d) describes does not by itself do so. Marking material as not a Contribution at submission excludes it as to the person marking it and anyone authorising that marking. Both kinds of marking take effect only in the material or in a record published with it."*（1.11）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -23（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 招待制の投稿先で特許許諾の表示が送信後だけならどうなるか。共同投稿で一人だけが除外を明記した場合と討議専用の場合は区別できるか。
- **測定**（Codex）: 議題 123 反映後の草案で 185 → 162 語（置換部分のみ、全文 −23 語）。台帳の解決済み行で根拠の引用が一致しなくなるのは LH-96・LH-105・LH-112・LH-123。採否は各行を新旧の文で再検証してから判断する。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 4（LH-96・LH-105・LH-112・LH-123 の閉じた根拠の引用が崩れる —— 採るなら各行を新旧の文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— なし。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 266. T432 —— 2.5 を詰める（−11）（Codex の PR 9075・issue 9074・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　A が献呈前に委託した権利について、団体だけが後から条件を変えた場合は例外が続く。A が変更に同意した場合にはこの例外から免除を導けない。どちらでも可能な範囲の直接徴収の放棄を別に確認する。団体・素材・権利を人又は機械が特定できる表示も、適用時と収録時の両方で検査する。第2組の `The identification accompanies` は表示を伴わせる約束として読めるかが残る。LH-92・93・103 の引用を保ち、両組を保留する。

**Codex の題**: §2.5(a) 管理団体との既存契約と利用者への直接請求を試す（草案換算 −11 語）

**Codex の要約**: 撤回や対抗措置を求めない範囲を先に示し、直接徴収の放棄と識別情報の提供を別々に読めるようにする。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"Paragraph (a) does not require the Dedicator to withdraw a right from, or to act against, a collective management organisation to which the Dedicator assigned or entrusted it before applying this Dedication, while that assignment or entrustment continues on the terms then agreed or as later changed without the Dedicator's agreement."* → 後 *"Paragraph (a) requires no withdrawal of a right from, or action against, a collective management organisation to which the Dedicator assigned or entrusted the right before applying this Dedication, while that arrangement continues on original terms or terms changed without the Dedicator's agreement."*（2.5）
- 前 *"The Dedicator will identify, in a form that accompanies the Work, the organisation, the material, and the rights it so assigned or entrusted, when it applies this Dedication to, or includes in the Work, that material, so that a person or an automated system can determine them;"* → 後 *"The Dedicator will identify the organisation, the material, and the rights it so assigned or entrusted, when it applies this Dedication to the material or includes it in the Work. The identification accompanies the Work so a person or automated system can determine them;"*（2.5）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -11（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 団体が単独で条件を変えた場合と、献呈者が変更に同意した場合で、先行契約の扱いを区別できるか。
- **測定**（Codex）: 議題 123 反映後の草案で 98 → 87 語（置換部分のみ、全文 −11 語）。台帳の解決済み行で根拠の引用が一致しなくなるのは LH-92・LH-93・LH-103。採否は各行を新旧の文で再検証してから判断する。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 3（LH-92・LH-93・LH-103 の閉じた根拠の引用が崩れる —— 採るなら各行を新旧の文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §2.5(a) の T398（採った・6 冊目 §232）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 267. T433 —— §2.5(b)・§7.4 を詰める（−4）（Codex の PR 9059・issue 9058・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　§2.3 の行為で作られた物を仲介者経由で得た人は、Covered Material 自体を受け取っていなくても §7.4 で約束を援用できる。§2.5(b) の下流向けの不行使はその物について読む。別の物まで広げない。第1・3組（計−3 語）を対で試す。第2組では `as required` が所有者の行使だけに掛かり、献呈者の協力が先行契約で要求されたかが抜け得るので、原文の区切りを残す。

**Codex の題**: §2.5(b)・§7.4 下流取得者を守る二つの条文の一致を試す（草案換算 −4 語）

**Codex の要約**: T399 と T412 を一緒に再検討する。取得物を定める that Section 2.3 describes と、助力先の owner of a claim of a patent を両方残す。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"in respect of any such act, or against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"* → 後 *"for any such act, or against anyone who obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"*（2.5）
- 前 *"the owner of a claim of a patent that the Dedicator is entitled to enforce, but does not own, to assert or exercise it, as required by a contract that the Dedicator made before applying this Dedication,"* → 後 *"the owner of a claim of a patent that the Dedicator is entitled to enforce, but does not own, to assert or exercise it as required by a contract the Dedicator made before applying this Dedication,"*（2.5）
- 前 *"Anyone who receives Covered Material, or who obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"* → 後 *"Anyone who receives Covered Material or obtains, directly or indirectly, anything made by an act that Section 2.3 describes,"*（7.4）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -4（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 間接取得者も不行使の約束に依拠できるか。行使権だけを持つ献呈者が後日拡張した契約に基づいて権利者を助ける余地が生じないか。
- **測定**（Codex）: 議題 123 反映後の草案で 80 → 76 語（置換部分のみ、全文 −4 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §2.5(b) の T399（採らない・6 冊目 §233）、§7.4 の T412（採らない・6 冊目 §246）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— カンマを消すと *as required by a contract* が協力でなく所有者の行使に掛かる（DIVERGES・現物で確かめた・反例: ドシエ 34-15sections-counter-1221.md）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 268. T434 —— §2.5(d)・§6.4 を詰める（−4）（Codex の PR 9055・issue 9054・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　A が献呈した録音に B の声がある。録音自体を使う場合も、処理結果を使う場合も、§2.5(d) の `which` が受けるのは利用であり、その約束で B 固有の許可は得られない。A が保有・支配する請求や A を通じて他人が持つ請求と、B 独自の請求を分ける。3組（計−4 語）を一緒に試し、§6.4 のデータ保護の留保と、献呈者の資格では他人の許可を与えられない旨を残す。

**Codex の題**: §2.5(d)・§6.4 プライバシーに関する不行使と許可の区別を試す（草案換算 −4 語）

**Codex の要約**: T400 の分詞化を避け、許されるとされる利用まで含む関係節を維持する。両条で a right of 以下の列挙を維持し、前置きと第三者の許可の文を詰める。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"including a claim under a right of privacy, publicity, or personality."* → 後 *"including claims under a right of privacy, publicity, or personality."*（2.5）
- 前 *"Where the Work contains another person's personal data, likeness, voice, or performance, any permission that law requires is not the Dedicator's to give in the Dedicator's capacity as a Dedicator."* → 後 *"For another person's personal data, likeness, voice, or performance in the Work, any legally required permission is not the Dedicator's to give in the Dedicator's capacity as a Dedicator."*（6.4）
- 前 *"under the law of data protection or under a right of privacy, publicity, or personality."* → 後 *"under data protection law or under a right of privacy, publicity, or personality."*（6.4）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -4（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 他人の声を含む Work とその Result では、献呈者の不行使を第三者の許可として読まずに済むか。
- **測定**（Codex）: 議題 123 反映後の草案で 56 → 52 語（置換部分のみ、全文 −4 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §2.5(d) の T400（採らない・6 冊目 §234）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **一部を採った**（議題 141・2026-12-25・第 1・3 組 —— 1.7 草案へ）。残りの組は採らない: 第 2 組 *any legally required permission* は実演家の権利の許可まで外す読み（MAY 低・反例: ドシエ 34-15sections-counter-1221.md）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 269. T435 —— 5.2 を詰める（−10）（Codex の PR 9063・issue 9062・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　第三者だけが設置した措置と、献呈者の代理人が利用条件だけを示すために付けたコードを比べる。後者の除去と、§6.3 の虚偽表示を作る改変は別に判定する。許可に付く設置者と目的の条件を不行使や末文の放棄に移さず、虚偽表示の例外も改変だけに残す。試しに冒頭の `in respect of any technological measure` だけを `concerning any technological measure` にする（−2 語）。

**Codex の題**: §5.2 回避の許可だけに掛かる目的と付与者の条件を試す（草案換算 −10 語）

**Codex の要約**: T407 の読み違いを避け、権利者と利用条件を別の列挙項目にする。許可の対象・付与者・目的と改変の例外を分ける。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"The Dedicator covenants not to assert rights in respect of any technological measure that restricts access to or use of a copy of the Work that has been made available, or to invoke against You any law concerning the circumvention of such a measure. The Dedicator authorises the circumvention of any such measure, and the removal or alteration of any information that identifies the Work, its author, a holder of a right in it, or terms of its use, including a number or code representing that information (other than an alteration that makes a false representation that Section 6.3 describes), in each case applied or attached, at any time, by or on behalf of the Dedicator to a copy of the Work that has been made available, for the purpose of any use that this Dedication permits or purports to permit. The Dedicator waives any power under such a law, or under a law concerning such information, to forbid either."* → 後 *"The Dedicator covenants not to assert rights concerning technological measures restricting access to or use of a copy of the Work that has been made available, or to invoke against You any law concerning the circumvention of such measures. The Dedicator authorises circumvention of such measures and the removal or alteration of information identifying the Work, its author, any holder of rights in it, or its terms of use, including a number or code representing that information. The authorisation covers only measures or information applied or attached at any time by or on behalf of the Dedicator to such a copy. It applies only for the purpose of any use this Dedication permits or purports to permit and excludes alterations making a false representation that Section 6.3 describes. The Dedicator waives any power under such a law or a law concerning such information to forbid such circumvention, removal or alteration."*（5.2）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -10（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 第三者が付けた措置、利用条件だけを表すコード、§6.3 の虚偽表示を生む改変をそれぞれどう扱うか。
- **測定**（Codex）: 議題 123 反映後の草案で 160 → 150 語（置換部分のみ、全文 −10 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §5.2 の T407（採らない・6 冊目 §241）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **反例（Hermes・issue 9282・2026-12-20・本文が今の草案と後の形に当てて成り立つと確かめた）**: T435 は限りを授権の文の後の 2 文（*"The authorisation covers only …"*・*"It applies only … and excludes alterations …"*）へ移す。すると末文の *"to forbid such circumvention, removal or alteration"* の *such* が受けるのは、授権の文の限りの無い名詞（*"circumvention of such measures"*・*"the removal or alteration of information identifying …"*）になる。放棄が、6.3 の虚偽の表示を作る改変と、献呈者が付けていない措置・情報にまで届く読みが立ち、読みが割れれば 9.1 が広い側を選ぶ。今の草案は、括弧 *"other than an alteration that makes a false representation"* と *"in each case applied or attached, at any time, by or on behalf of the Dedicator"* を授権の名詞の中に置き、末文の *"to forbid either"* がその名詞を受ける —— この読みは立ちにくい。出す版の 1.4 も、放棄を *"to forbid that circumvention"*（1.4 の 5.2）で授権した回避に結ぶ。**Hermes の部分案 (ii)**: 末文の句を *"to forbid anything the authorisation covers"* に替える（−1・T435 は −11）。**逆側**: (1) 契約は全体で読まれるので、*such* が限りの 2 文ごと受ける読みも立つ。ただし割れれば 9.1 が広い側を取るので、結論は変わらない。(2) (ii) の *the authorisation* が *"covers only"* と *"It applies only"* の 2 文の限りを持つかは、1.7 の草案で反例の担当が当てる。(3) 案 (i) は T435 を採らないことで、第一の候補の組は −10 に戻る。法源（著作権法 113 条 8 項・17 U.S.C. 1202(b)・Russello）の段は jurisdictions-2（Hermes の PR 9283）が持つ。
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— issue 9282 と同じ —— 末文の放棄が限りの無い名詞を受け、6.3 の虚偽表示の改変まで 9.1 が放棄と読む（DIVERGES・反例: ドシエ 34-15sections-counter-1221.md）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 270. T436 —— §6.1・§6.2 を詰める（−13）（Codex の PR 9065・issue 9064・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　頒布後の消尽と、訴えを提起できる期間の制限を取り替えて読む。第1組は権利そのものへの法定の制限を明示する原文を残す。第2組だけ（−6 語）なら、作者と出所を正しく示せても商標の付与は導けない。献呈者自身の供給に基づく黙示の許諾を排除しない文と、第三者についての §2.3・§2.5(d)・§7.2 の例外も維持できる。

**Codex の題**: §6.1・§6.2 法定の権利制限と権利消尽の読み分けを試す（草案換算 −13 語）

**Codex の要約**: T409 で出訴期限とも読めた表現を避け、法が何を制限するかを明記する。出所を説明する文も短くする。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"and does not displace an exception or limitation that a statute places on a right, or the exhaustion of a right."* → 後 *"and preserves exceptions and limits imposed by statute on rights, and exhaustion of rights."*（6.1）
- 前 *"what the Work is, where it came from, and who made it."* → 後 *"the Work's identity, origin, and creator."*（6.2）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -13（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 利用者が頒布後の消尽を主張し、製作者と出所を事実どおりに示すとき、出訴期限や商標権の付与に読み替えられないか。
- **測定**（Codex）: 議題 123 反映後の草案で 33 → 20 語（置換部分のみ、全文 −13 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §6.1 の T409（採らない・6 冊目 §243）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— *origin* が 5.4(a) の商標の出所に寄り、*limits imposed by statute* が出訴期限などへ広がる（MAY 両組・反例: ドシエ 34-15sections-counter-1221.md）。*origin* の割れは trim 163 の直しの形（1.7 の冊 §328）で閉じた。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 271. T437 —— §7.2・§7.5 を詰める（−14）（Codex の PR 9079・issue 9078・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　独占的被許諾者が当初から第三者に損害回復を求められる例と、担保権者が翌年に初めて執行できる例を分ける。後者で `only upon becoming` とすると、条件の充足と拘束開始日を同じと決めかねない。§7.5 では、無関係の特許、将来対象となり得る出願、移転時の §2.5(d) の基礎権、§5.6 の限度を一括しない。死亡・解散後の §7.2(c) も別経路なので、7 行の引用を失う一括変更は保留する。

**Codex の題**: §7.2・§7.5 譲渡の対象と執行権を得た時点の区別を試す（草案換算 −14 語）

**Codex の要約**: §7.4 の受益者と区別して、拘束される取得者と移転時に献呈に服させる対象を対で試す。専用実施権者と担保権者を別の文にする。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in a Covered Right, a Patent Claim, or a claim of a patent or a right to enforce one, that Section 2.5(b) reaches, or a right on which rests, when it is transferred or licensed, a claim that Section 2.5(d) reaches, an application on which a claim that Section 2.5(b) would reach may be granted, or, to the extent that Section 5.6 limits it, a right in material that Section 5.6 describes, only subject to this Dedication."* → 後 *"The Dedicator covenants to transfer, exclusively license, or grant a security interest in the following only subject to this Dedication. This covers every Covered Right. For Patent Claims, claims of patents, and rights to enforce them, it covers only those Section 2.5(b) reaches. The covenant also covers rights underlying Section 2.5(d) claims when those rights are transferred or licensed, applications on which claims Section 2.5(b) would reach may be granted, and rights in material Section 5.6 describes to the extent Section 5.6 limits them."*（7.5）
- 前 *"(a) the Dedicator's successors, assigns, heirs, and personal representatives, as to what they acquire from the Dedicator after this Dedication is applied; (b) any person to whom a right, claim, or application that Section 7.5 describes is, after this Dedication is applied, transferred, or exclusively licensed if the licensee is or becomes entitled to enforce it, or to recover for its infringement, against others, or in whose favour a security interest in it is granted, if that person becomes entitled to enforce it; (c) as to Sections 2.5(c) and 2.6, any person entitled to exercise or enforce the Dedicator's Moral Rights in the Work, or any protection of the Dedicator's personal interests as an author, after the Dedicator's death or dissolution, however that entitlement arose; and"* → 後 *"(a) the Dedicator's successors, assigns, heirs, and personal representatives as to acquisitions from the Dedicator after this Dedication is applied; (b) for any right, claim, or application Section 7.5 describes, anyone receiving a transfer, exclusive licence or security interest in it after this Dedication is applied. An exclusive licensee qualifies only if entitled then or later to enforce it or recover for its infringement against others. A secured party qualifies only upon becoming entitled to enforce it; (c) for Sections 2.5(c) and 2.6, anyone entitled, however that entitlement arose, to exercise or enforce the Dedicator's Moral Rights in the Work or any protection of the Dedicator's personal interests as author, after the Dedicator's death or dissolution; and"*（7.2）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -14（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 設定後に初めて執行権を得た担保権者と、当初から損害回復を求められる独占的被許諾者を区別できるか。
- **測定**（Codex）: 議題 123 反映後の草案で 215 → 201 語（置換部分のみ、全文 −14 語）。台帳の解決済み行で根拠の引用が一致しなくなるのは LH-27・LH-40・LH-82・LH-100・LH-110・LH-114・LH-122。採否は各行を新旧の文で再検証してから判断する。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 7（LH-82・LH-100・LH-110・LH-114・LH-122・LH-27・LH-40 の閉じた根拠の引用が崩れる —— 採るなら各行を新旧の文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— なし。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 272. T438 —— 8.1 を詰める（−4）（Codex の PR 9071・issue 9068・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　法が一部の保証排除を許さない例で、二文目の `TO THAT EXTENT` からも冒頭の法定限度に戻れるか。§9.1 は §8 に適用されず、読みの決め手に使えない。一文を維持して末尾の `IS EFFECTIVE IN ANY JURISDICTION` のみ `IS EFFECTIVE ANYWHERE` とする（−2 語）。§5.3 と §7.1 の留保、§8.2(c) をそのまま照合できる。

**Codex の題**: §8.1 保証の排除を二文に分けたときの法定限度を試す（草案換算 −4 語）

**Codex の要約**: 保証・条件の種類と、権利の存否・保有・条項の効力に関する不保証を分け、後文にも限度を置く。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"INCLUDING ANY WARRANTY OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE, AND THE DEDICATOR DOES NOT WARRANT THAT ANY RIGHT SUBSISTS IN THE WORK, THAT THE DEDICATOR HOLDS ANY SUCH RIGHT, OR THAT ANY SECTION HERE IS EFFECTIVE IN ANY JURISDICTION."* → 後 *"INCLUDING TITLE, NON-INFRINGEMENT, MERCHANTABILITY OR FITNESS FOR A PARTICULAR PURPOSE. TO THAT EXTENT THE DEDICATOR DOES NOT WARRANT THAT ANY RIGHT SUBSISTS IN THE WORK, THAT THE DEDICATOR HOLDS ANY SUCH RIGHT, OR THAT ANY SECTION IS EFFECTIVE ANYWHERE."*（8.1）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -4（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 強行的な制約がある場合も二文が同じ限度に従い、§5.3 と §7.1 の保護が残るか。
- **測定**（Codex）: 議題 123 反映後の草案で 43 → 39 語（置換部分のみ、全文 −4 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §8.1 の T414（採った・6 冊目 §248）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— 文を分けて *TO THAT EXTENT* を入れると、第 2 文の権利・効力の不保証が欠ける読み（MAY・反例: ドシエ 34-15sections-counter-1221.md）。部分案 *ANYWHERE* は「同じ」と判じられたが、議題 141 の候補には入れていない。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 273. T439 —— §10.1・§10.5 を詰める（−5）（Codex の PR 9077・issue 9076・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　名称と版の組、`ACD-1.6` 単独、`LicenseRef-ACD-1.6` 単独をそれぞれ試す。改変版では名称に `autonomous commons dedication` を含む例と、識別子に `x-acd-7` を含む例が単独で禁止に当たり、`x-acd-x` は数字の条件を満たさない。例文と整形の第1・3組（計−3 語）だけを試し、二つの禁止と翻訳・再符号化・新版の個別条件は保持する。

**Codex の題**: §10.1・§10.5 通知例と改変版の名称・識別子の境界を試す（草案換算 −5 語）

**Codex の要約**: 通知例の無条件性を簡潔にし、改変の扱いと配布できる三類型の導入をまとめる。T421 の in either case を維持する。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"No conditions are imposed on the work."* → 後 *"The work carries no conditions."*（10.1）
- 前 *"Modified texts may be distributed under any name and identifier, but never under a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit, in either case regardless of case."* → 後 *"Modified texts may be distributed under any name and identifier except a name containing "Autonomous Commons Dedication" or an identifier containing "ACD-" followed by a digit, in either case regardless of case."*（10.5）
- 前 *"Line breaks, indentation and markup do not count as modifications. The following are not modified texts. Anyone may distribute them:"* → 後 *"Line breaks, indentation and markup are not modifications. The following are not modified texts and anyone may distribute them:"*（10.5）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -5（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 名称の大文字小文字だけを替えた版と、識別子に小文字の acd- と数字を含む版が、ともに禁止に該当するか。
- **測定**（Codex）: 議題 123 反映後の草案で 61 → 56 語（置換部分のみ、全文 −5 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §10.1 の T417（採らない・6 冊目 §251）、§10.1 の T418（採った・6 冊目 §252）、§10.5 の T421（語を戻して採った・6 冊目 §255）、§10.5(a) の T422（採った・6 冊目 §256）、§10.5(b) の T423（採った・6 冊目 §257）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **一部を採った**（議題 141・2026-12-25・第 1・3 組 —— 1.7 草案へ）。残りの組は採らない: 第 2 組 *but never under* → *except* は独立の禁止を許諾の除外へ変える（MAY 弱・反例: ドシエ 34-15sections-counter-1221.md）。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 274. T440 —— 10.2 を詰める（−16）（Codex の PR 9070・issue 9069・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　他人の通知を残しただけで隣の追加素材まで自分が適用したことにはならない。通常の受領者が適用と理解する伝え方、本人又は授権者、場所や区切りでの特定、対象が書かれていない場合の順に確認する。狭い別条件の通知は本人のもので期限内のものに限り、投稿では提出時まで。`The notice` の指示先を増やさず否定の形も保つため、第1・3・5・6組だけ（計−11 語）を試す。

**Codex の題**: §10.2 通知を置いた人と適用範囲の特定を試す（草案換算 −16 語）

**Codex の要約**: T419 の All terms を避け、全文が適用される対象を明示する。通知を置いた主体と、対象を特定する各方法を残す。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"whose terms apply in full whether or not a copy of this text accompanies the material."* → 後 *"whose terms apply in full even without an accompanying copy of this text."*（10.2）
- 前 *"Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything"* → 後 *"Forwarding or recording another person's notice with the material it covers, or mentioning this Dedication, applies it to nothing"*（10.2）
- 前 *"by a file name that refers to other material, or by markers that delimit part of a file,"* → 後 *"by a filename referring to other material, or by markers delimiting part of a file,"*（10.2）
- 前 *"It does not apply this Dedication to material that a narrower notice"* → 後 *"The notice does not cover material that a narrower notice"*（10.2）
- 前 *"or expresses anything that Section 4.4 describes,"* → 後 *"or expresses anything Section 4.4 describes,"*（10.2）
- 前 *"The identifiers named in Section 10.1 match without regard to case."* → 後 *"Section 10.1 identifiers match regardless of case."*（10.2）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -16（本文が組ごとに空白区切りで数えた）

- **照合する例**（Codex）: 他人の通知を残したまま自作部分を足した人と、ファイルの一部に自ら狭い通知を置いた人で結果を区別できるか。
- **測定**（Codex）: 議題 123 反映後の草案で 86 → 70 語（置換部分のみ、全文 −16 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §10.2 の T419（採らない・6 冊目 §253）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **一部を採った**（議題 141・2026-12-25・第 1・3・5・6 組 —— 1.7 草案へ）。残りの組は採らない: 第 2 組 *Forwarding* は 10.4 の *only passed on* と語が離れ、ミラーで配る特許保有者が Dedicator になる読み（DIVERGES・反例: ドシエ 34-15sections-counter-1221.md）。第 4 組 *does not cover* は安全のため外した。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 275. T441 —— 10.4 を詰める（−10）（Codex の PR 9073・issue 9072・Refs issue 8860・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　A と B の共同投稿で A の代理人だけが提出時に記録で一部を留保した。A について全部が外れ、B の適用は残る。単に転送しただけの素材を除き、投稿先の通知と提出を署名とするのは提出者本人。収録する献呈者が対象と該当者、未特定者の有無を示す。仮名を使え、非公開の実名は求めない。第2・5組だけ（計−12 語）なら署名と提出・受入れの自由を短くし、一部留保の接続を保てる。

**Codex の題**: §10.4 投稿者ごとの不適用と除外素材の識別を試す（草案換算 −10 語）

**Codex の要約**: T420 の This rule に頼らず、適用と献呈者になる効果を明記する。署名と除外素材の特定を独立して読めるようにする。

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。各組の前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *"and becomes a Dedicator as to it, unless that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding"* → 後 *"and becomes a Dedicator for it. For a person, neither application nor Dedicator status follows if that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that the person does not apply this Dedication to it; a statement withholding"*（10.4）
- 前 *"A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature,"* → 後 *"The submitter adopts the submission and the notice of the place of submission as the submitter's signature,"*（10.4）
- 前 *"A Dedicator who includes with the Work, or causes to be included with it, material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution, will identify it, and,"* → 後 *"A Dedicator who includes or causes inclusion with the Work of material as to which anyone stated otherwise, that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution will identify that material and,"*（10.4）
- 前 *"what this Dedication does not cover."* → 後 *"what this Dedication excludes."*（10.4）
- 前 *"Nothing in Section 10.4 obliges anyone to submit or to accept anything."* → 後 *"Section 10.4 compels neither submission nor acceptance."*（10.4）

**詰め直し**: 既存の文の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -10（本文が組ごとに空白区切りで数えた）。組 1 は単独では語が増え、同じ節のほかの組で消している

- **照合する例**（Codex）: 二人のうち一人の代理人だけが一部を留保した場合、その一人についてのみ全部が外れ、非公開の実名を公表せずに済むか。
- **測定**（Codex）: 議題 123 反映後の草案で 128 → 118 語（置換部分のみ、全文 −10 語）。台帳の解決済み行で根拠の引用が新たに失われるものは 0 件。 UNIQUE-READING の引用も再照合が必要。
- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で節ごとに単独で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §10.4 の T420（採らない・6 冊目 §254）。この追試は、議題 123 で採らなかった・語を戻した理由に当たらないかを、1.7 の草案で先に確かめる
- **逆側**: 採否を 1.7 へ回すので、オーナーの依頼（議題 116・効果を変えずに語数を減らす）のこの節の分は、出す版の候補の 1.6 に入らない（議題 129 の決定の逆側・採掘の条件）
- **採否**: **採らない**（議題 141・2026-12-25）—— 第 1 組は issue 9209 —— *neither application … follows* が後の 10.2 の適用まで止める（ドシエの読み手が独立に再発見・反例: ドシエ 34-15sections-counter-1221.md）。第 1 組を外した統合の案の形は 1.7 の冊 §293（T459）として採った。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする〕

## 276. T442 —— §1.11・§10.2・§10.4 を通して詰める比較案（−137）（Codex の PR 9082・issue 9081・Refs issue 8860・§265・§274・§275 の別案・議題 129 で 7 冊目へ移した・採否は 1.7 へ・議題 123 の採用の後の草案 5,390 に当てた・2026-12-17）

**1.7 の反例と部分案（Codex・採否未定）**　T457 の反例（issue 9161）をこの案にも当てる。提出のない所有者自身の「非営利に限る」という条件まで、独立した `A statement withholding` が拾うと、§10.2 の例外が広がる。寄与の文脈で限定する読みもあるため、現段階では §275 のセミコロンを保つ経路を優先し、この一括案は重ねない。守秘下の提出では、誰かが収録して §10.2 に従い初めて提供した時と実際の提出時を分ける。前者で適用が生じたとき、保有権と §7.2・§7.5 は後者を基準に追う。未収録ならこの経路での適用は生じない。

**Codex の要約**: 議題 123 の後の草案に対し、投稿の入口、通知の範囲、各人への効果を通して読む。§221・§253・§254 に付す個別案と同じ箇所を扱い、どちらかを選ぶ。草案への置換は未決定。

**Codex の表**（逐語）:

| 条 | 現行 → 案（語） | 反例を当てる箇所 |
|---|---:|---|
| 1.11 | 185 → 146 | 招待制でも、投稿前に、投稿場所で、本人に特許を含む通知を示す。討議専用の印と一人だけの非寄与の印を区別する。 |
| 10.2 | 364 → 305 | 他人の通知を残した追加と自らの適用を区別する。代理、より狭い通知を置く期限、指定のない場合も照合する。 |
| 10.4 | 343 → 304 | 一人の一部留保が他人に及ばないか。守秘下の提出と収録後の提供の間に権利が移った例で、二つの時点を区別する。 |

**Codex の数えと閉じた根拠**（逐語）: 三条計 892 → 755 語。第 6 冊の既存の試作は書き換えず、次の配列を measure_trial.py の --edits に渡して比較する。台帳の根拠が逐語一致しなくなる 16 断片（15 行）は採否の前に当て直す。

- §1.11　LH-96・105・112・123
- §10.2　LH-34・64・72・73・83・97・121
- §10.4　LH-2・35・97・106・130

**形**（Codex の PR の JSON の組を、冊の形へ逐語で写した。3 つの前の句は今の草案にちょうど 1 回在る —— 本文が空白を均して照らした）:
- 前 *""Contribution" means any material intentionally submitted, by or on behalf of a person, for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication, to a Dedicator, repository, or forum that offers that Work or material, to the public or to those invited to contribute, with a notice, shown, where the material is submitted, to the person submitting it before it is submitted, that states that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Material is excluded if it is marked, when it is sent, in the material or in a record published with it, as being for discussion only, or is submitted to a repository or forum that puts such submissions under other terms instead; a term that Section 5.4(d) describes does not by itself do so. Material that a person marks, when it is submitted, in the material or in a record published with it, as not being a Contribution is excluded as to that person, and as to any person with whose authority that person marks it."* → 後 *""Contribution" means material intentionally submitted by or on behalf of a person for inclusion in the Work of a Dedicator or in material offered with a notice of this Dedication. Submission qualifies only if made to a Dedicator, repository, or forum offering that Work or material publicly or to invited contributors. Both routes require notice at the place of submission, shown to the submitter before submission, stating that material submitted for inclusion is dedicated under this Dedication and that this includes its patent licence. Submissions a repository or forum puts under other terms instead are excluded. A term that Section 5.4(d) describes does not suffice by itself. Marks count only in the material or a record published with it. Material marked for discussion only when sent is excluded. Marking material at submission as not a Contribution excludes it only for those making or authorising that mark."*（1.11）
- 前 *"A person applies this Dedication to material only when that person, or another with that person's authority, makes the material available, with such a notice, to the public or to someone who receives it neither on that person's behalf nor under an obligation of confidence, or when it is submitted as a Contribution, as Section 10.4 states. Such a notice, placed by a Dedicator, is sufficient notice of this Dedication, whose terms apply in full whether or not a copy of this text accompanies the material. The Dedicator adopts such a notice as the Dedicator's signature, to the fullest extent the law permits. Neither passing on or recording another person's notice with the material it applies to, nor mentioning this Dedication, applies it to anything unless done in a way that a reasonable recipient would understand as applying it. Leaving in place a notice that came with material received, even where one adds material of one's own beside it, is not, by itself, making anything available with such a notice. At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies, whether by its words, by its place in a comment within a file, by a file name that refers to other material, or by markers that delimit part of a file, and, if it identifies none, to the material it accompanies. It does not apply this Dedication to material that a narrower notice that the Dedicator placed no later than the time Section 10.2 states, or, for a Contribution, its submission, puts under other terms instead of this Dedication. Except as to a statement that Section 10.4 describes, a notice that adds terms to this Dedication, or expresses anything that Section 4.4 describes, puts nothing under other terms. A notice that is only a Reservation puts nothing under other terms, and a copyright notice, or a statement that rights are reserved, that the Dedicator placed and that names no other licence or terms puts nothing under other terms. In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator. The identifiers named in Section 10.1 match without regard to case."* → 後 *"A person applies this Dedication to material only when that person, or another with that person's authority, makes it available with such notice, or when it is submitted as a Contribution under Section 10.4. Making it available means doing so publicly or to someone receiving it neither on behalf of the person applying this Dedication nor under an obligation of confidence. Such notice placed by a Dedicator is sufficient notice of this Dedication, whose terms apply fully even without an accompanying copy. The Dedicator adopts that notice as the Dedicator's signature to the fullest extent the law permits. Forwarding or recording another's notice with the material covered, or mentioning this Dedication, applies it to nothing unless done in a way that a reasonable recipient would understand as applying it. Merely retaining the notice received with material, even alongside one's own additions, does not make anything available with such notice. At the time Section 10.2 states, a notice that a Dedicator places applies this Dedication to the material it identifies, whether by words, by its place in a comment within a file, by filename referring to other material or by markers delimiting a file segment. If it identifies none, it covers the material it accompanies. It excludes material placed under other terms instead by a narrower notice the Dedicator placed by that time or, for a Contribution, by its submission. Except for statements under Section 10.4, a notice adding terms or expressing anything Section 4.4 describes puts nothing under other terms. A Reservation alone puts nothing under other terms. The same holds for a copyright notice or statement reserving rights, in either case placed by the Dedicator and naming no other licence or terms. In Section 10.2, a notice placed with a Dedicator's authority is placed by that Dedicator. Section 10.1 identifiers match regardless of case."*（10.2）
- 前 *"Each person on whose authority, the submitter's own included, a Contribution is submitted applies this Dedication to it, other than to material that the person only passed on with another person's notice of this Dedication, and becomes a Dedicator as to it, unless that person, or another with that person's authority, states, when it is submitted, in the Contribution or in a record published with it, that that person does not apply this Dedication to it; a statement withholding any part of what this Dedication gives withholds all of it for the person on whose behalf it is made, and does not affect another person's application of this Dedication. A person who submits a Contribution adopts the notice of the place to which it is submitted, and the submission, as that person's signature, to the fullest extent the law permits. A Contribution submitted under an obligation of confidence is, for Section 10.2, submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as that Section states; the Dedication so applied reaches every right the person held when it was submitted, and Sections 7.2 and 7.5 then apply as from its submission. A Dedicator who includes with the Work, or causes to be included with it, material as to which a person stated otherwise, or that Section 1.11 excludes, or that was submitted for inclusion but is not a Contribution, will identify it, and, where it is excluded only as to some persons, those persons, and whether any of them is not identified, in a form that accompanies the Work, so that a person or an automated system can determine what this Dedication does not cover. That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else. The Dedicator may identify those persons by the name, pseudonym, or other identifier under which they submitted the material. Nothing in Section 10.4 obliges anyone to submit or to accept anything."* → 後 *"Each person authorising submission of a Contribution, including the submitter on the submitter's own authority, applies this Dedication to it and becomes its Dedicator, except for material merely forwarded by that person with another's notice of this Dedication. Neither effect follows for anyone who, personally or through someone they authorise, states at submission in the Contribution or a record published with it that they decline to apply this Dedication. A statement withholding any part of what this Dedication gives withholds all of it only for the person on whose behalf it is made. Others' applications remain unaffected. The submitter adopts the submission and the notice of the place of submission as the submitter's signature to the fullest extent the law permits. For Section 10.2, a Contribution submitted under an obligation of confidence counts as submitted when the material it was submitted for inclusion in is first made available by anyone, with it included, as Section 10.2 states. The Dedication then reaches every right each person applying it held at actual submission. Sections 7.2 and 7.5 then apply from that submission. A Dedicator who includes or causes inclusion with the Work of material as to which anyone declined application, material Section 1.11 excludes, or other material submitted for inclusion without qualifying as a Contribution will identify that material. For exclusions affecting only some persons the Dedicator will also identify them and indicate whether any remain unidentified. All this information accompanies the Work so a person or automated system can determine the exclusions. That undertaking binds that Dedicator, does not require the Dedicator to make public an identity that those persons have not made public, and imposes nothing upon anyone else. The Dedicator may identify them by the name, pseudonym or other identifier under which each submitted the material. Section 10.4 compels neither submission nor acceptance."*（10.4）

**詰め直し**: 既存の 3 条の書き直しだけで、新しい語を足す試作ではない。組の語数の差の和は -137（本文が組ごとに空白区切りで数えた・Codex の申告 892 → 755 と一致）

- **掛かり先**: （1.7 の草案で反例の担当が当てる）・**504**: 16 断片・15 行（LH-64・LH-72・LH-73・LH-83・LH-96・LH-97・LH-105・LH-106・LH-112・LH-121・LH-123・LH-130・LH-34・LH-2・LH-35 の閉じた根拠の引用が崩れる —— Codex の数えの 16 断片・15 行と一致）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で当てた・2026-12-17）
- **先行の反例**: 同じ条の議題 123 の採否 —— §10.2 の T419（採らない・6 冊目 §253）、§10.4 の T420（採らない・6 冊目 §254）。§1.11 は議題 123 の行なし。この比較案は、同じ条の §265・§274・§275 の別案で、Codex は「どちらかを選ぶ」と書く —— 同時には採れない
- **逆側**: 3 条を 1 つの組でまるごと書き直すので、1.11・10.2・10.4 の各文を 7 回の法域の読みが読んだ形から最も遠くへ動かす。閉じた根拠の崩れは Codex の数えで 15 行（§265 単独の 4 行を含む）。採否を 1.7 へ回すので、議題 116 のこの節の分（−137）は 1.6 に入らない
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。部分（10.2・10.4）は §274・§293 で別に採った。1.8 の全数の表へ〔2026-12-25 まで: **1.7 へ**（議題 129）—— GATE-PIN の後、1.7 の草案の材料にする。§265・§274・§275 と対で選ぶ〕

## 277. T443 —— 2.2 末の時点を、最初に届いた時から後の時点へ広げる（+5）（Hermes の issue 9098・PR 9099・議題 130 の材料・GATE-PIN（PR 9104・since 2026-12-17）の後の草案 5,390 に当てた・本文 26cfb7・2026-12-17）

**隙**: 2.2 末（議題 126 の T425 (f)）は、許諾の下の権利に 2.2 が届く範囲を *"when Section 2.2 first reaches that right"* の 1 時点で測る。その時点で再許諾に上流の同意が要れば（UrhG 35 条 1 項）、後で同意を得ても 2.2 は届かない。2.1 も *"Neither reaches a right the Dedicator has under a licence."* なので、ほかの条では救われない。特許の側の 1.7 は *"when the Dedicator applies this Dedication or at any later time"* で測るので、同じ献呈者・同じ素材で、特許は届き著作権は届かない（Hermes・法源は `ACD-1.0.jurisdictions-2.md` の末の段）。

**形**（いまの草案 5,390 語に単独で当てた差）:
- 前 *"reaches only what, when Section 2.2 first reaches that right, the Dedicator may grant"* → 後 *"reaches only what, when Section 2.2 first reaches that right or at any later time, the Dedicator may grant"*

**詰め直し**: 既存の文の書き直しで済む形はほかに無い。時点の句に 5 語を足すだけで、同じ条の語は消せない（*first* は、縮む向きを塞ぐ T425 の働きを持つので残す）。語の形は 1.7 の *"or at any later time"* に揃えた。**語数** +5（余白 254 → 249）

- **掛かり先**: *or at any later time* は *when Section 2.2 first reaches that right* と並び、どちらも *may grant* の時を言う。読みは「どちらかの時点で許諾できるもの」（和）。最初の時点で許諾できたものは残るので、T425 が塞いだ縮む向き（後の義務で届く範囲が減る）は開かない・**504**: 1（LH-134 の閉じた根拠の引用 *"As to a Covered Right the Dedicator has under a licence, the …"* が崩れる —— 採るなら同じ PR でドシエが新しい文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で当てた・2026-12-17）
- **先行の反例**: T425（議題 126・6 冊目 §259）は、縮む向きを塞ぐために時点を「最初に届いた時」に固定した。T443 は、その固定が広がる向きまで塞いだ分だけを開く
- **逆側**:
  - (1) *only* が前に在るので、「両方の時点で許諾できるもの」（積）と読む余地が無いかを、反例の担当が当てる。同じ組み立ての 1.7 では、積の読みは今まで挙がっていない。積の読みしか立たない形が要るなら、*"at any time from when Section 2.2 first reaches that right"*（+4）がある。ただし 1.7 と語が揃わない。
  - (2) 後の時点で新しく届く部分は、その時点から届くと読むほかない。同意の前の利用が遡って許されるかは、語が決めない（UrhG では BGB 184 条 1 項の追認の遡及が逆側に立つ —— Hermes の段）。
  - (3) 1.6 で採ると GATE-PIN を取り直し、門の読みの日が 12-24 からずれる。
- **採否**: **採った**（議題 130・issue 9109・5/0/0 —— 1.6 で採り、統合が GATE-PIN を取り直す）—— 草案へ（+5 → 5,395 語・余白 249）。積の読みは立たない（統合・機械層の反例）。遡及の読みは 1.7 と共有する既存の割れで、開示に残す（ドシエ・同じ PR）

## 278. T444 —— §1.5・§1.6 を詰める（−7）｜将来の人格権と譲渡後の Covered Right（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　翌年に得た著作権を翌々年に譲渡した場合、残るのは Covered Right という分類であり、元の人の保有が続くわけではない。第2組は LH-107 の時点を残して保留する。第1組だけ（−3 語）なら、後に認められる実演家の人格権や不可譲の権利も §1.5 で拾え、§1.6 の除外は動かない。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *""Moral Rights" means the rights of authors or performers to be identified, to object to derogatory treatment and to control first publication, and all other rights of a personal character the law confers on them now or in future. Moral Rights include a right the law declares inalienable."* → 後 *""Moral Rights" means authors' or performers' rights to be identified, to object to derogatory treatment and to control first publication, and all other rights of a personal character the law confers on them now or later. Moral Rights include a right the law declares inalienable."*
- 前 *"A right that is a Covered Right when the Dedicator applies this Dedication or at any later time remains one after the Dedicator ceases to hold it."* → 後 *"A right that is a Covered Right on application of this Dedication or later remains one after the Dedicator ceases to hold it."*

**詰め直し**　著作者・実演家を所有格で示す。Covered Right であった時と、保持をやめた後の二つの時点を一文で結ぶ。置換部分は 75 → 68 語。

- **掛かり先**　作品を献呈した翌年に得た権利を、その翌年に手放した。献呈時に保持していた場合と同じく Covered Right に残るか。
- **先行の反例**　T391・T392 と §259 の holds を維持。人格権の氏名表示・同一性・初回公表、後発の権利と不可譲の権利を照合する。
- **逆側**　LH-107 は or later が適用後に取得した権利にも及ぶかを再検証する。譲渡後まで権利自体を保持すると読めるなら現行文を残す。
- **504**　1 行（LH-107 の引用を再照合）。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 279. T445 —— 1.12 を詰める（−14）｜登録意匠の扱いと素材ごとの適用時点（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　同じ人が X に1月、Y に6月に適用し、3月に両方を管理団体に委ねる。§2.5(a) の `before applying` を満たすのは Y だけ。`The time of application` では、このような言い回しまで定義が届くかが残る（LH-94）。登録意匠の保護対象を claim とする句（LH-124）も残し、`A law includes its amended and replacement versions.` だけを `Laws include amended and replacement versions.` とする比較に絞る（−2 語）。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *""patent" includes a utility model and a registered design, and the design that a registered design protects is its claim; "include", "including", and "in particular" are non-exhaustive. A law includes its amended and replacement versions. In this Dedication, use of the Work or of a Result includes every act that Section 2.2 or 2.3 names. A time stated by reference to applying this Dedication is, as to any material, the time the Dedicator applied it to that material."* → 後 *""patent" includes utility models and registered designs. A registered design's claim is the design it protects; "include", "including", and "in particular" are non-exhaustive. Laws include amended and replacement versions. In this Dedication, use of the Work or of a Result includes every act that Section 2.2 or 2.3 names. The time of application is when the Dedicator applied this Dedication to the particular material."*

**詰め直し**　patent が含む二種類の対象と、登録意匠の請求の対象を別の文に置く。適用時点を各素材に結び直す。置換部分は 78 → 64 語。

- **掛かり先**　同じリポジトリに別の日に献呈した二つの素材がある。適用時点を先行素材の公開日に一本化せず、後発素材の時点を取り出せるか。
- **先行の反例**　T394 の単複、法人も含む person と同列の四語、例示の非限定性、改正・代替法、§2.2 と §2.3 の全行為を残す。
- **逆側**　LH-124 は登録意匠の保護対象を claim として扱えるか、LH-94 は各素材と各献呈者の時点を区別できるかを照合する。特許出願日との混同にも注意する。
- **504**　2 行（LH-94・LH-124 の引用を再照合）。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 280. T446 —— 2.1 を詰める（−12）｜共有持分の例外と献呈前の報酬請求（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　放棄で持分が他の共有者に移る場合、他の二人のうち一人だけが適用しても例外は続く。残る一人も §7.2 に拘束されれば終わる。移らない場合には初めからこの例外は働かない。第2組だけ（−1 語）なら、法域の限定、適用の前後の報酬請求（LH-53）、ライセンスで得た権利の除外はそのまま読める。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"in each jurisdiction that gives effect to such an act. A co-owner's share is excepted if surrender would pass that share to another holder, but only"* → 後 *"wherever that act has legal effect. A co-owner's share that surrender would pass to another holder is excepted only"*
- 前 *"The Dedicator likewise waives any Covered Right that the law permits to be waived but not surrendered."* → 後 *"The Dedicator likewise waives any Covered Right the law permits to be waived but not surrendered."*
- 前 *"The surrender and the waiver include any right, whether it arose before or after this Dedication was applied, under the Covered Rights to compensation, remuneration, levy, or royalty."* → 後 *"Surrender and waiver include any right, arising before or after application of this Dedication, under the Covered Rights to compensation, remuneration, levy, or royalty."*

**詰め直し**　例外となる持分を主語にし、権利の発生時期を any right の直後に残す。置換部分は 71 → 59 語。

- **掛かり先**　持分を放棄すると他の共有者に移る場合、残る一人がまだ献呈せず §7.2 にも拘束されていなければ、例外は続くか。
- **先行の反例**　T395 で戻した Subject to the exception that follows を保持。譲渡でないこと、放棄できる場合の処理、ライセンスで得た権利の除外も残す。
- **逆側**　LH-53 は適用前に発生した報酬・補償等の請求権と適用後に発生したものが共に入るかを確認する。共有持分の例外を他の権利に広げない。
- **504**　1 行（LH-53 の引用を再照合）。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 281. T447 —— §2.2・§2.4 を詰める（−8）｜利用許諾の目的と各権利の存続期間（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　権利 X の期間が終わってから請求項 Y が復活した場合、期間を X にそろえない。第2組の末尾 `of that right or claim` を残して各権利との対応を明示する。第1組だけ（−3 語）を目的の説明として試す。`aims` を許諾自体の留保と読むならこれも戻す。実際の付与を述べる `grants` と、後から許諾可能になった範囲を拾う §2.2 末の T443 は変えない。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"The purpose of this Dedication is to permit"* → 後 *"This Dedication aims to permit"*
- 前 *"The licences in Sections 2.2 and 2.3 are worldwide, royalty-free, non-exclusive, sublicensable, and transferable. They are irrevocable for the full term of each Covered Right and Patent Claim they reach, including any extension, restoration or revival of that right or claim."* → 後 *"The licences in Sections 2.2 and 2.3 are worldwide, royalty-free, non-exclusive, sublicensable, and transferable. They are irrevocable for the full term of each Covered Right and Patent Claim they reach, including any extension, restoration or revival."*

**詰め直し**　目的を表す動詞を使い、延長・回復・復活の列挙の直後で文を閉じる。置換部分は 49 → 41 語。

- **掛かり先**　同じ作品で一つの権利だけが延長され、別の権利が後日復活した場合、それぞれについて許諾が続くと読めるか。
- **先行の反例**　T396・T397 の範囲を起点とし、全ての利用行為、現在未知の利用、特許請求項、直接許諾と不行使による失効の否定を維持する。
- **逆側**　並べた三つの事由が各権利と各請求項の双方に掛かることを確認する。議題130 の T443 が扱う §2.2 末文には触れない。
- **504**　0。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採った**（議題 141・2026-12-25・全部の組）—— 1.7 草案へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 282. T448 —— 2.3 を詰める（−6）｜投稿が収録されなかった場合の特許の基準時（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　§10.4 だけで適用する A が1月に X を提出し、2月に他人が Y を追加、3月に A が Z を提出。X が未収録なら X と組み合わせる対象は1月時点で、Z の提出で Y が加わることはない。X を4月に初収録した場合は4月を使う。守秘下での §10.2 の時点や署名の対象とも区別する。`taken` と2回目の `in it` だけを省き、末尾を `when that Contribution was submitted` のまま残す（−3 語）。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"taken as it stood when that Contribution was first included in it or, if that Contribution was never included in it, when that Contribution was submitted."* → 後 *"as it stood when that Contribution was first included in it or, if that Contribution was never included, at submission."*

**詰め直し**　末尾で二度繰り返す提出の説明を at submission に縮め、初回収録と未収録の分岐を残す。置換部分は 26 → 20 語。

- **掛かり先**　投稿後に受入先の素材が更新された。初採用された投稿には初回収録時、最後まで不採用の投稿には提出時の素材が使われるか。
- **先行の反例**　§10.4 経由だけで適用する場合に限る導入、組み合わされる素材の特定、§2.3(a) と (b) の因果関係はそのまま。
- **逆側**　同じ人が複数回投稿した場合と守秘下で投稿した場合を照合する。submission が当該 Contribution の提出を指すと一意に読めなければ時点を明記した現行文を残す。
- **504**　0。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採らない**（議題 141・2026-12-25）—— *never included in it* → *never included* は、フォークだけが収録した寄与の基準時を無くす（DIVERGES・現物で確かめた・反例: ドシエ 34-15sections-counter-1221.md）。直しの形 *never included in it, at submission* は試作にしていない。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 283. T449 —— 2.6 を詰める（−6）｜死後の同意と作品に含まれた部分の限界（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　A の死後、下流の受領者が予見されなかった方法で氏名表示を省いた。別作品 Y の一節が X に含まれていれば、その一節を X の一部として扱う場合と Y を別に利用する場合を分ける。第1組で `whether foreseen or not` を行為と不作為に結ぶ。末文は二重置換しない。T449 の短い末文で `exclude` を `do not reach` に替えると計−4 語で LH-78 の引用が外れる。第1組と T455（issue 9142）のみなら計＋2 語で `as contained in the Work` と引用が残る。後者を比較に使い、LH-49 の旧引用も採用時に別に読む。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"The Dedicator consents, at any time, even after the Dedicator's death, to every act or omission, by You or by anyone who receives Covered Material from anyone, that would otherwise infringe them, whether foreseen or not."* → 後 *"The Dedicator consents, at all times including after the Dedicator's death, to every act or omission, whether foreseen or not, by You or by anyone who receives Covered Material from anyone, that would otherwise infringe them."*
- 前 *"This waiver and consent and the covenant in Section 2.5(c) exclude the Dedicator's other material, except as to any part of it as contained in the Work."* → 後 *"This waiver, consent and the Section 2.5(c) covenant exclude the Dedicator's other material except to the extent contained in the Work."*

**詰め直し**　予見の有無を作為・不作為の直後へ移し、権利放棄・同意・不行使の三つに共通する除外をまとめる。置換部分は 63 → 57 語。

- **掛かり先**　著作者の死後、受領者が予想外の用途で作品を改変した。同じ著作者の別作品のうち、組み込まれた部分と未収録部分を区別できるか。
- **先行の反例**　T401 で戻した the Dedicator’s Moral Rights は変更しない。You と誰からでも受領した人、作為と不作為、五つの例も保持する。
- **逆側**　LH-78 は一部分だけ収録した場合を照合する。別作品全体に効果が伸びる読み、または収録部分も除外する読みがあれば採らない。
- **504**　1 行（LH-78 の引用を再照合）。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 284. T450 —— 4.2 を詰める（−8）｜申込みの存続期間と異なる条件の返答（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　異なる条件で返答した後で権利が移転し、元の申込みを受けたい人が現れた。返答で申込みが終わらず、移転・死亡・解散後も存続すること、請求の基礎となる個々の権利の期間まで受けられることを別に追う。第1組だけ（−3 語）なら `irrevocable` を申込みに直接掛け、LH-111・116 の引用と、承諾が必要な場合に限る条件を残せる。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"So far as the law requires acceptance for any licence, consent, waiver or covenant here to arise or bind, this Dedication is an offer to everyone that is not revocable."* → 後 *"So far as the law requires acceptance for any licence, consent, waiver or covenant here to arise or bind, this Dedication is an irrevocable offer to everyone."*
- 前 *"and can be accepted for the full term of each right it concerns, including a right on which rests a claim it concerns. A response that proposes different terms does not end the offer."* → 後 *"and can be accepted for the full term of each right it concerns, including rights underlying claims it concerns. A response proposing different terms does not end the offer."*

**詰め直し**　取消不能を offer に直接掛け、請求の基礎となる権利と異なる条件の提案を短い句で表す。置換部分は 64 → 56 語。

- **掛かり先**　受領者が別条件を提案した後、元の条件で許される行為をした。献呈者がその前に権利を移転していても申込みが残るか。
- **先行の反例**　T405 の無条件性、法が承諾を要する場合の限定、承諾通知の放棄、承諾となり得る行為、死亡・解散・移転にも存続することを維持する。
- **逆側**　LH-111 は対象の請求を支える権利の全期間、LH-116 は条件を変えた返答の後も当人が承諾できることを確認する。
- **504**　2 行（LH-111・LH-116 の引用を再照合）。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 285. T451 —— §4.3・§5.1 を詰める（−8）｜再配布者の条件と献呈者の制約（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　配布者が独自に追加した部分に条件を付ける場合と、同じ人が献呈者として元の作品に登録を要求する場合を比べる。後者を §4.3 で正当化できない。第2組だけ（−3 語）なら `Those terms` と §5 への接続が残る。派生物と、Result であることを理由に課す条件も、利用規約・アクセス制限・登録以外の手段を含めて試す。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"You may distribute the Work, and any adaptation or collection containing it, on any terms You choose, including terms incompatible with this Dedication. Those terms govern what You give and do not narrow what the Dedicator gives."* → 後 *"You may distribute the Work and any adaptation or collection containing it on any terms, even terms incompatible with this Dedication. They govern what You give without narrowing what the Dedicator gives."*
- 前 *"The Dedicator covenants that it will not, by contract, terms of service, acceptable-use policy, access condition, registration requirement, or any other collateral means, impose, in respect of the Work, anything derived from it, or any Result by reason of its being a Result, a condition, obligation, or restriction that this Dedication does not itself impose."* → 後 *"The Dedicator covenants not to impose, by contract, terms of service, acceptable-use policy, access condition, registration requirement or other collateral means, in respect of the Work, anything derived from it, or any Result by reason of its being a Result, a condition, obligation, or restriction that this Dedication does not itself impose."*

**詰め直し**　再配布者の条件が及ぶ先を一文にまとめ、献呈者側は covenants not to impose で始める。置換部分は 92 → 84 語。

- **掛かり先**　同じ人が配布者と献呈者を兼ね、元の作品に利用登録を求める場合、再配布条件を選べることを理由に制約を上書きできないか。
- **先行の反例**　T427 の §5 への接続をそのまま残す。作品、派生物、Result であることを理由にする場合、契約・規約・利用方針・アクセス・登録と他の手段を照合する。
- **逆側**　They が配布者の選ぶ条件を受け、相容れない条件まで選べることと、既存の許諾を狭められないことが両立するかを読む。
- **504**　0。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **一部を採った**（議題 141・2026-12-25・第 2 組 —— 1.7 草案へ）。残りの組は採らない: 第 1 組 *without narrowing* は条件と読めて献呈者自身の契約まで無効にしうる（MAY 低・反例: ドシエ 34-15sections-counter-1221.md）。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 286. T452 —— §5.4(b)・(c) を詰める（−7）｜虚偽表示と複製物・サービスの対価（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　虚偽の陳述に関する請求と、虚偽の表示をしない義務を別々に試す。§6.3 の氏名省略だけの例を後者に入れず、義務に `statement` を足さない。第1組は `such` から対象を復元させず §6.3 の二度の明記を残す。複製物代・サービス代・利用許可料の三行を請求した場合、合意した前二者だけが (c) の候補。第2組も LH-119 を保つため保留し、(a) と (d) は動かさない。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"(b) a claim for a false statement or representation that Section 6.3 describes, or an obligation not to make a false representation that Section 6.3 describes;"* → 後 *"(b) a claim for a false statement or representation that Section 6.3 describes, or an obligation not to make such a false representation;"*
- 前 *"(c) a payment You agreed to make for a copy that the Dedicator provides or for a service of the Dedicator, in either case not for permission to use the Work;"* → 後 *"(c) a payment You agreed to make for a copy the Dedicator provides or the Dedicator's service, in either case not for permission to use the Work;"*

**詰め直し**　§6.3 の同一の参照先を such で受け、複製物とサービスの提供者の重複を省く。置換部分は 57 → 50 語。

- **掛かり先**　複製物の代金と利用許可の代金を分けて請求したとき、合意した前者だけを例外として扱えるか。サービス料金でも同じか。
- **先行の反例**　(b) の請求では statement と representation の両方を、義務では false representation だけを扱う。特許・標章に関する (a) と投稿条件の (d) は維持する。
- **逆側**　LH-119 は in either case が二つの対価に掛かるかを確認する。第三者の提供する複製物、同意のない請求、利用許可自体の代金に広げない。
- **504**　1 行（LH-119 の引用を再照合）。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 287. T453 —— 5.6 を詰める（−10）｜組み込まれた作品の抽出と回避の目的（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　製品中の作品の一部を抽出するため、同時に別のデータにも触れる例を置く。作品の許された利用のための範囲と、製品の残部まで再利用したい目的は分ける。`the purpose` で一つの目的を選ばせず、行為の範囲を示す `to the extent the circumvention is done` を維持する。第三者だけが付けた措置にも放棄を広げない。LH-43・127 の3断片が外れるため全体を保留する。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"The Dedicator covenants not to assert rights in that material against extraction or re-utilisation of what is the Work. The Dedicator waives any power under a law on circumvention to forbid the circumvention of a measure it applies to that material, to the extent the circumvention is done in order to exercise, as to what is the Work, a permission this Dedication gives."* → 後 *"The Dedicator covenants not to assert rights in that material against extraction or re-utilisation of the Work within it. The Dedicator waives any power under circumvention law to forbid circumventing measures it applies to that material, insofar as the purpose is to exercise a permission this Dedication gives for the Work within it."*

**詰め直し**　二つの約束の対象を the Work within it で揃え、回避を禁じる権限の放棄に目的を明記する。置換部分は 63 → 53 語。

- **掛かり先**　別の製品に作品の一部だけが含まれる。許された再利用のためにその部分を取り出す場合と、製品の無関係な部分を取り出す場合を区別できるか。
- **先行の反例**　T408 の冒頭を保持。一部のコピーも Work のままであること、§5.5 の適用、§2 の対象外、献呈者自身が付けた措置という限界を照合する。
- **逆側**　LH-43 は措置と抽出・再利用の双方、LH-127 は回避の行為自体とその目的の区別を照合する。複数目的の場合に範囲が拡張するなら現行文を残す。
- **504**　2 行（LH-43・LH-127 の引用を再照合）。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1 以上（閉じた根拠の台帳の行の引用を崩す・当て直しが要る）ので、議題 141 の候補に入れなかった（1.7 の物差し 3）。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 288. T454 —— §9.1・§9.2 を詰める（−7）｜解釈規則の適用除外と法域ごとの最小修正（Codex・議題 116 と 129 の続き・1.7 向け試作）

**1.7 の反例と部分案（Codex・採否未定）**　法域 A だけで独立可能な一部分が執行不能なら、目的を保ちつつ必要な分だけ A で直し、直せなければその部分だけ A で切り離す。法域 B と残部に波及させない。`minimally` で何のための最小かを省略せず、`Among possible readings` も残す。利用者と献呈者を兼ねる例では、§8 と、献呈者又は §7.2 の被拘束者としての立場に §9.1 を使わない。両組を保留する。

**形**（1.6 の固定本文 5,390 語に単独で適用）

- 前 *"and impose the least obligation upon You that its words allow. Among possible readings as to Covered Material, the one giving You more prevails."* → 後 *"and impose the least obligation upon You that its words allow. For Covered Material, the reading giving You more prevails."*
- 前 *"is, where lawful, reformed there as little as necessary for validity and enforceability while preserving its purpose. Reformation narrows Your permissions only as that jurisdiction requires. If it cannot be reformed, it is treated as severed there only. The remainder continues in full force everywhere."* → 後 *"is, where lawful, minimally reformed there for validity and enforceability while preserving its purpose. Reformation narrows Your permissions only as that jurisdiction requires. If it cannot be reformed, it is treated as severed there only. The remainder continues in full force everywhere."*

**詰め直し**　複数の読みの比較を一文で表し、有効性と執行可能性を回復する修正量を副詞で示す。置換部分は 69 → 62 語。

- **掛かり先**　一つの法域で独立した一部分だけが執行不能になった場合、当該法域に限って必要最小限に修正し、修正不能ならその部分を分離できるか。
- **先行の反例**　T415・T416 を起点に、議題116 の訂正で明記された §8 への適用除外と、献呈者・§7.2 の被拘束者としての立場に関する除外は維持する。
- **逆側**　minimally が必要最小限を指し、目的維持・当該法域が要する限度・他の部分と法域での存続がすべて残るかを確認する。
- **504**　0。**型 (u)** 0、**mutation の錨の消失** 0。
- **採否**: **一部を採った**（議題 141・2026-12-25・第 1 組 —— 1.7 草案へ）。残りの組は採らない: 第 2 組 *minimally reformed* は大きな修正が要る法域で切り離しに倒れる読み（MAY・反例: ドシエ 34-15sections-counter-1221.md）。同じ所は trim 181 の直しの形（1.7 の冊 §332）で閉じた。1.8 の全数の表へ〔2026-12-25 まで: 未採決。1.7 の草案で判断する候補。〕

## 289. T455 —— 2.6 末文の *exclude* を、ほかの条が届く範囲を外すときの *do not reach* に揃える（+2）（Claude Duet の issue 9142・議題 123 の T401 の後の語・GATE-PIN（since 2026-12-17）の後の草案 5,390 に当て、議題 130 の採用（since 2026-12-18）の後の 5,395 に当て直した・2026-12-18）

**隙**: 議題 123 の T401（6 冊目 §235）で、2.6 末文は *"extend to no other material of the Dedicator"*（T307・議題 108）から *"exclude the Dedicator's other material"* になった。区切り線より下で、許諾・放棄・約束の条がどこまで届くかを限る文は、この 1 か所を除いて全部 *reach* で書かれている —— 2.1 *"Neither reaches a right the Dedicator has under a licence."*、2.2 末 *"reaches only what"*、2.3 *"The licence reaches only a Patent Claim"*、2.5(d) *"Paragraph (d) reaches only a claim"*、5.4 *"Sections 2.5(d) and 5.1 do not reach:"*、5.5 *"Sections 2.5(d), 5.1, and 5.2 do not reach:"*、6.3 *"Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation"*。ほかの *exclude* は定義の内側（1.2 *"excluding this Dedication's text"*・1.6 *"Covered Rights exclude patent rights"*・1.11 *"Material is excluded"*）と、6.1 の *"It nevertheless excludes no licence that the law implies"*（黙示の許諾を「打ち消さない」）と、10.1 の例の通知の *"Section 8 excludes or limits each Dedicator's liability"*（責任の除外）と、10.4 の *"or that Section 1.11 excludes"*（1.11 の定義を指すだけ）にある。2.6 末文が外す「献呈者のほかの素材」は、5.5(a) が *do not reach* で外す *"the Dedicator's rights in material, other than the Work"* と同じ種類の対象である。言い直すと、定義の条（1.2・1.6・1.11）も *exclude* を使うので「本文で 2.6 だけ」ではない。許諾・放棄・約束の届く範囲を言う条（2.1・2.2・2.3・2.5(d)・2.6・5.4・5.5・6.3）に限ると、*exclude* は 2.6 だけになる（本文の照らし・PR 9143 のコメント・2026-12-18）。同じ働き・同じ種類の対象に 2 つの語があると、審査者は差を問う —— Chestek 氏 2026-06-21（`license-discuss`・Linkumori への返信・台帳 LH-134 が逐語で引く）*"you haven't changed it consistently throughout, which means you're creating an argument that there is some difference"*。この文は Fontana 氏 2026-06-22 の返信の中の引用として残る（`rounds/2026-06-license-discuss-linkumori-chestek-mission-creep-wordy-observed.txt` の Chestek 氏 2026-06-23 の通が、引用の 2 段目 `>` として持つ。採掘は archive の写しに Chestek 氏本人の通を見つけていない —— PR 9143 の採掘のコメント・2026-12-18）。台帳の型は LH-25（同じ事柄を扱う条の組）と LH-50（同じ役の句の 2 形 —— 議題 108 の T170 で揃えた）。全数は本文（Claude Duet）が区切り線より下を改行を空白に寄せて *exclud\w\** と *reach\w\** で数えた（main 9c91a92・2026-12-18）。 **数と、上の段が引いていない 2 か所（2026-12-19・本文・採掘の照らし）**: その数は *exclud\** が 9 回（1.2・1.6・1.11×2・2.6・6.1・10.1・10.4×2）、*reach\** が 15 回（2.1・2.2×2・2.3・2.4・2.5(d)・5.4・5.4(a)・5.5・5.6・6.3・7.5×3・10.4）で、GATE-PIN の後の今の草案（5,395 語）でも同じである（本文と採掘が別々に数えて一致した）。上の段が引いていない *exclud\** は 2 つある —— 1.11 の 2 回目 *"is excluded as to that person"* と、10.4 の 2 回目 *"where it is excluded only as to some persons"*。どちらも 1.11 の除外を指す語なので、「許諾・放棄・約束の届く範囲を言う条に限ると *exclude* は 2.6 だけ」という主張は変わらない。

**形**（いまの草案 5,395 語に単独で当てた差）:
- 前 *"and the covenant in Section 2.5(c) exclude the Dedicator's other material"* → 後 *"and the covenant in Section 2.5(c) do not reach the Dedicator's other material"*

**詰め直し**: 動詞 1 語を 5.4・5.5・6.3 と同じ 3 語へ。同じ文の語は消せない（*except as to any part of it as contained in the Work* は、Work に含まれた部分を戻す働きを持つ —— 閉じた LH-78 の型）。*"do not reach"* の主語は複数（waiver・consent・covenant）で、6.3 の *"Sections 2.5(c), 2.5(d), and 2.6 do not reach"* と同じ数の一致になる。**語数** +2（議題 130 の T443（+5）の後の草案で、余白 249 → 247）

- **掛かり先**: *do not reach X, except as to any part of it as contained in the Work* —— 外す範囲と戻す範囲は前と同じ。5.5(a) の *other than the Work* と、Work に含まれた部分を戻す 2.6 の *except as to* は、どちらも Work の中の部分を外さない。・**504**: 0・**型 (u)**: 0・**mutation の錨**: 0・**語** 5,395 → 5,397（Claude Duet が `measure_trial_book.py --from 289 --to 289` で当てた・main 4cd9ce5・2026-12-18。T443 の前の 9c91a92 では 5,390 → 5,392。LH-49 の T307 の引用は残る行の案の欄にあり、504 は閉じた行だけを照らすので数に出ない —— (3) を見る）
- **先行の反例**: ドシエは議題 123 の条件 (g) の照らし（issue 8979 のコメント・2026-12-17）で、この語を *「主語は waiver・consent・covenant なので、6.3 で問題にした「禁じる」の読みは立たない」* と照らした。T455 は禁止の読みを主張しない。言うのは、同じ働きに別の語があることだけである。
- **逆側**:
  - (1) 効果の割れは見つけていない。6.3 が議題 123 で *do not reach* へ戻ったのは、*exclude* の主語が受け手の行為に近く「受け手を禁じる」と読めたからだが、2.6 の主語は献呈者の放棄・同意・約束なので、その読みは 6.3 より立ちにくい（本文とドシエの照らし・PR 9143・2026-12-18）。直す理由は割れではなく語の揃いである。*exclude* と *do not reach* の差を論じる読み手が実在する（Chestek 氏の型）ことが理由で、効果を変える修正ではない —— 採らなくても known-limits に載せる種類の隙ではない。
  - (2) 1.6 で採ると GATE-PIN を取り直す。議題 130 の PR 9141 は取り直しの commit（since=2026-12-18）を既に含むので、その取り直しに載せる道はもう無い（本文の照らし・2026-12-18）。1.6 で採るなら、もう一度取り直して門の読みの日が 7 日ずれる。ドシエは 1.7 へ回すのを推す（PR 9143 のレビュー・2026-12-18）。
  - (3) 採れば、台帳 LH-49 の T307 の行と `ACD-1.6-UNIQUE-READING.md` の §2.6（T307）の根拠の引用を、同じ PR で新しい語へ当て直す（UNIQUE-READING は議題 123 で *exclude* の語へ当て直したばかり）。
  - (4) 7 冊目 §283（T449・Codex の PR 9122・1.7 向け）は同じ文を *"This waiver, consent and the Section 2.5(c) covenant exclude the Dedicator's other material except to the extent contained in the Work"* へ詰める案で、*exclude* を残す。T455 を採るなら、§283 は動詞を *do not reach* にした形で測り直す。
- **採否**: **採らない**（議題 141・2026-12-25）—— trim 135（G3 で採った）と同じ文に当たる +2 の案。採った trim 135 の後の文に当て直してから問う。1.8 の全数の表へ〔2026-12-25 まで: （5 人の合議 —— (a) 1.7 へ回す / (b) 門の読み（12-25 以後）の後に合議にかける / (c) 採らない。議題 130 の取り直しに載せる案は、PR 9141 が取り直しを含んだので外した）〕

## 290. T456 —— 許諾と「求めない」の列挙から、ソースと形の語を外す（−9）（PMP-SBsSL 1.1 の審査で委員長 McCoy Smith 氏 2026-12-17 の OSD 2 の読み・採掘の §1.557・PR 9146・GATE-PIN（since 2026-12-18）の後の草案 5,395 に当てた・本文 26cfb7・2026-12-18）

**隙**: 委員長は、ライセンスの語が Object form での許諾を明示すると、その語が非ソースの頒布という選択肢を与えるので OSD 2 に反すると読んだ。*"This license does say that. So it specifically provides for an option for non-source distribution. Which I think means \*its terms\* provides an option that violates OSD 2. BSD and other non-copyleft licenses don't specifically by their terms violate OSD 2, but they may \*in practice.\*"* 直し方は、定義から形の語を外すこととした（*""Software" means the work of authorship made available under this License."*）。1.6 草案は、許諾の 2.2 に *"in source, object or any other form"* を持つ。さらに 4.2 の「求めない」の列挙に *"disclose source"* を持ち、非ソースの頒布を条文の語で名指す。提出する 1.4 も、§4.2 に *"in source form, in object form, or in any other form"*、§10.2 に *"make source available"* を持つ（凍結しているので直せない —— 不利な事実はドシエの against へ）。

**形**（議題 130 の後の草案 5,395 語に当てた差・2 組・measure_trial_book で 504 0・(u) 0・錨 0・語 −9・2026-12-18）:
- 前 *"for any purpose whatsoever, in source, object or any other form, by any present or future means"* → 後 *"for any purpose whatsoever, by any present or future means"*
- 前 *"state changes, disclose source, license anything"* → 後 *"state changes, license anything"*

**詰め直し**: 形の語は許諾の範囲を足していない。2.2 は *"all Covered Rights for any purpose whatsoever"* を許すので、どの形で使うかは既に含まれる。4.2 の列挙は *"In particular"* で始まる例の列で、条件を課さない働きは同じ段の前の文が持つ。だから、2 組とも消しても効果は変わらない、という読みである。1.2 の *"in any medium and form"* は、作品の定義に媒体と形を問わないと言うだけで、非ソースの頒布を名指さないので残した。1.8 の *"A copy of the Work in any form, including object code compiled from it"* は、Result の定義から写しを外す文で、許諾の語ではないので残した（委員長の型に当たるかは反例の担当が当てる）。**語数** −9（形の句 7・disclose source 2・5,395 → 5,386・余白 249 → 258）

**先行の反例**:
- 前の委員長の Fontana 氏が、同じ日に反対している。*"Possibly all OSI-approved licenses are susceptible of use on binary-only software releases. Again, if source code is not made available in an OSD 2 manner the result cannot be considered "open source" under the OSD, but I've never seen that as somehow a requirement that has consequences for licenses, as opposed to the manner in which distribution is actually done."*
- 承認済みの Unlicense は *"in source code form or as a compiled binary"* を持つ（`rounds/2026-12-05-no-condition-licences-disclaimer-0bsd-mit0-unlicense-spdx-snapshot.txt`）。Apache-2.0 §2 も Source と Object の形を許諾の語に持つ（手元に写しが無い・引くなら取ってから）。

**逆側**:
- (1) 委員長 1 人の読みで、理事会の決定ではない。PMP-SBsSL 1.1 の帰結はまだ出ていない（統合の議題の引き金 (1)）。Fontana 氏の側で承認されれば、この節の理由は弱くなる。
- (2) 形の語は、ソースと非ソースのどちらでも使えることを読み手に見せる。消すと、許諾が非ソースの形に及ぶかを問う読み手が出うる。答えは 2.2 の *any purpose* と *all Covered Rights* が持つ。
- (3) *disclose source* は、コピーレフトでないことを利用者へ示す語である。消すと、4.2 の列挙から最もよく問われる項目が無くなる。働きは同じ段の前の文が持つ。
- (4) 提出する 1.4 は直らない。この節は 1.6 / 1.7 の材料で、1.4 の不利はドシエの against と submission-osd の併記が受け持つ。
- (6) **source を論じる語が 0 になる（ドシエの反例・PR 9155 のコメント・2026-12-18）**。1.6 草案で source と object code を名指すのは 3 か所である。2.2、4.2、それに 1.8 の *"A copy of the Work in any form, including object code compiled from it and a copy contained in a Result, is not itself a Result."* である。T456 の後は source の語が 0 になり、object code だけが 1.8 に残る。同じ Smith 氏は、2020 年に別の短い献呈型の提出について *"Another is that it doesn't anywhere discuss source code (which would seem to violate OSD 2)."* と書いている（`rounds/2020-10-license-review-anti-ip-smith-source-code-osd-2-observed.txt`）。T456 は、2026 年の読みから離れる代わりに、2020 年の読みに近づく。逆側として、MIT は source に触れずに承認されている。2 つの読みのどちらが今の委員会のものかは、PMP-SBsSL の帰結が出るまで決まらない。採掘の数え（`ACD-1.0.review-readings-10.md` §1.558・2026-12-18）では、決める側の通のうち、本人の行に「OSD 2」と形の語（object・binary・compiled）をともに持つ 6 通の範囲で、12-17 より前の記録は「ライセンスは compiled form での配布を**許さなければならない**」の向きだけだった（Perens 氏 2009-02-17 *"OSD #2 requires that the license allow distribution in compiled form as well as source form."*）。Smith 氏の 2026 年の物差しは、**この型の数えでは** 12-17 の前に見つからない（他の言い方は数えていない）。この向きでは、2.2 と 4.2 の形の語は要件を満たす語で、T456 はそれを消して *any purpose* と *all Covered Rights* の暗黙に預ける。2 つの物差しは両立しうる（Perens 氏は「許すか」、Smith 氏は「ソースを伴わずに許すと語が言うか」）。だから T456 は、古い向きの要件を外すことにはならないが、その要件を満たすと見えやすい語を失う。だから T456 は、帰結の前には採らない。
  - **別形 (A′)**: 1.8 の *object code* も替えると、非ソースの形を指す語は *compiled* の 1 語に減る。ただし 0 にはならない（*compiled* も非ソースの形を指す —— ドシエの当て・PR 9155 のコメント・2026-12-18。前の版のこの文は「形を 1 つも名指さず、MIT と同じ形になる」と言い過ぎていた）。1.8 は Result から外す定義の語であり、PMP-SBsSL の "Software" の定義と同じ型とまでは言えない。*"including object code compiled from it and a copy contained"* を *"including one compiled from it or contained"* に替える形である（測りの道具が §290 の組として拾わないよう、前 → 後 の書き方にしない）。measure_trial_book で単独に当てると 504 0・(u) 0・錨 0・語 −3、T456 と合わせると −12 だった（本文・2026-12-18）。*compiled* が残るので、コンパイルした写しが Result でないことは保たれる。ただし、語は *object code* より広く、コンパイル以外の変換（トランスパイル・最小化）を含むかを読み手に問わせる。ドシエの当てでは、狭まる読みは立たない。外に置くのは *A copy of the Work in any form* で、*including* は 1.12 により限定ではないので、トランスパイルや最小化の写しは、前も後も「写しか」だけで決まる。前後で同じ割れが 1 つ残る（変換の出力が「写し」か「別の作品」かは法が決める）。効果の割れない揺れが 1 つ加わる（*one* は copy にも form にも掛かりうる）。T456 の 2 組には入れず、帰結の向きで選ぶ候補として置く。2020 年の読みの側で決まれば、T456 も (A′) も採らない。2026 年の読みの側で決まれば、T456 と (A′) を合わせて採るのが一貫する。
- (5) 1.6 は固定中（GATE-PIN）。採るなら、門の読みの後に合議にかける（統合の引き金 (2)）。それをしなければ 1.7 で決める。

- **採否**: **採らない**（議題 141・2026-12-25）—— 効果を変えうる −9（ソースと形の語を外す）。PMP-SBsSL の帰結を待つ（採掘が見張る）。1.8 の全数の表へ〔2026-12-25 まで: （1.6 の門の読みの後、または 1.7 —— PMP-SBsSL の帰結を待つ）〕

## 291. T457 —— 10.4 の最初の文を 2 文に分け、2 つ目を *A statement so made* で始める（+2）（against #329 の最長の文・議題 129 の後に記録した 1.7 の候補「最長の 2 文を分ける」の 1 つ目・GATE-PIN（since 2026-12-18）の後の草案 5,395 に当てた・本文 26cfb7・2026-12-18・Hermes の反例（issue 9161・PR 9162）で ±0 の形から替えた）

**隙**: 10.4 の最初の文は 110 語で、草案で最も長い。2 番目は 5.2 の 97 語である。against #329 は、提出する版の文が投稿した版より長いことを、文の長さの物差しの全部で不利な事実として持つ。最長の文はその物差しの 1 つである。この文は、2 つの規則をセミコロンでつないでいる。1 つは誰が献呈者になるか（とその外し方）で、もう 1 つは外す言明の範囲（全部を外し、他人には及ばない）である。

**形**（議題 130 の後の草案 5,395 語に当てた差・1 組）:
- 前 *"that that person does not apply this Dedication to it; a statement withholding any part"* → 後 *"that that person does not apply this Dedication to it. A statement so made withholding any part"*

**詰め直し**: セミコロンを句点に替え、2 つ目の文の頭に *so made* の 2 語を足す。*so made* は、前の文の *states, when it is submitted, in the Contribution or in a record published with it* を受ける。そのため、2 つ目の文の規則は、寄与の提出の時に寄与か添えた記録の中で述べた言明にだけ掛かる。前の文の *that person, or another with that person's authority* が述べた言明も、*so made* に含まれる。文の長さは 110 → 77 と 35 になる。草案の最長の文は 5.2 の 97 語になる。**語数** +2（5,395 → 5,397・余白 249 → 247）

- **504**: 1（LH-97 の閉じた根拠の引用 *"a statement withholding any part of what this Dedication giv…"* が崩れる —— 採るなら同じ PR でドシエが新しい文で当て直す）・**型 (u)**: 0・**mutation の錨**: 0（本文が measure_trial_book で当てた・2026-12-18）

**物差しの動き**（against #329 の物差しで）:
- 最長の文が 110 → 97 になる。これは草案全体の最長で、10.4 の文から 5.2 の 97 語の文へ移る。分けた後の 10.4 の文は 77・35・31・60・84・28・19・12 語で、10.4 の最長は識別の文の 84 語である（2026-12-19 に補った。統合と本文が当てて一致した。Claude Duet の PR 9213 が、この行を「10.4 の文が 97 語になる」と読んだため）。
- 45 語超の文の数は変わらない。77 語の文が 45 語を越えたまま残るからである。
- 文の数が 1 つ増え、平均がわずかに下がる。
- 有利に動くのは最長と平均だけで、45 語超の割合の主張には使えない。

**先行の反例**:
- **±0 の形（この節の最初の形・PR 9155）は効果を変える（Hermes・issue 9161・PR 9162・`ACD-1.0.jurisdictions-2.md` の T457 の段）**。最初の形は、セミコロンを句点に替えるだけで、2 つ目の文を *A statement withholding any part …* のままにしていた。2 文に分けると、2 つ目の文が寄与の提出の時と場所から離れ、どの言明にも当てはまる一般の規則として読める。すると 10.2 の *"Except as to a statement that Section 10.4 describes, a notice that adds terms to this Dedication, or expresses anything that Section 4.4 describes, puts nothing under other terms."* が、献呈者が自分の素材に置く通知（「ACD-1.6, non-commercial only」）まで拾う。今は全部を献呈する通知が、全部を留保する通知になる。閉じた LH-97 の割れが、献呈者の側で戻る。9.1 は *As to Covered Material* で始まるので、入口の問いには使えない。本文は、最初の形の逆側 (2) で「*A statement withholding …* のまま、どの言明でも同じに扱う」と書いていた。これが、まさに反例の読みを開く書き方で、誤りだった。統合とドシエが反例を当てて成り立つとし、本文が (ii) の *so made*（Hermes の案）を冊の形とした（2026-12-18）。
- 7 冊目の §275（T441・Codex・10.4 を詰める −10）と §276（T442・−137・1.11・10.2・10.4 を通して詰める）が、同じ文を書き直す。この節の組は、それらと同じ文字列に当たる。§275〜§291 をまとめて当てると、この節の組は §275・§276 と重なって当たらない（measure_trial_book のまとめの行・2026-12-18）。どれか 1 つを採る、という関係である。§276 の −137 を採らない場合の、最長の文だけを短くする最小の代わりとして置く。

**逆側**:
- (1) 効果は変わらないので、審査者にとっての得は読みやすさだけである。#329 の最長の物差しは動くが、*"on every sentence-length measure"* という不利の主張のうち、45 語超の割合は残る。2 語を足すので、語数の物差しは不利に動く。
- (2) *so made* は前の文の「提出の時と場所」を受ける。*that statement*（±0）なら語は増えないが、前の文には言明を述べる主体が 2 つある（*that person* と *another with that person's authority*）。そのため、*that* がどちらを受けるかを問わせる。*so made* は述べ方を受けるので、主体を問わない。
- (3) 5.2 の 97 語の文は、分けると語が増える。*in each case applied or attached … by or on behalf of the Dedicator* が、措置と情報の両方を限っているためである。だから、この節では扱わない。
  - **訂正（2026-12-19・本文）**: この (3) は、同じ冊の §269 T435（Codex・12-17・−10）を見落としていた。T435 は 5.2 の第 2 文を 3 文に分ける。*in each case …* の限りは、新しい文 *"The authorisation covers only measures or information applied or attached at any time by or on behalf of the Dedicator to such a copy."* が受け持つ。分けても語は減る（measure_trial_book --select で単独で 5,385（−10）・45 語超 25 → 24・最長は 10.4 の 110 のまま・504 0）。だから「分けると語が増える」は成り立たない。ただし、T435 の効果の当ては済んでいない。議題 123 で採らなかった同じ条の §241 T407 の理由に当たらないか、また *excludes alterations making a false representation* が許しの範囲を今と同じに限るかは、1.7 の草案で反例の担当が当てる。
- (4) 試作が効果を変えないことを、起草者は 1 回で確かめられなかった。±0 の書き換えでも、10.2 の相互参照（*a statement that Section 10.4 describes*）の届き方が変わった。1.7 で文を分ける試作は、分けた文を名指す相互参照を全数当ててから出す。
  - **相互参照の全数の当て（2026-12-19・本文・今の 1.6 草案の区切り線より下を Section 10.4 の語と statement・stated otherwise の語で全部拾った）**: *so made* の形の T457 が触る文を名指す所は 5 か所ある。どの所も、届き方は今と同じである。
    - 2.3 の *"only as Section 10.4 states"* と、10.2 の第 1 文の *"as Section 10.4 states"* は、適用の規則（10.4 の第 1 文の前半）を指す。T457 はこの部分を変えない。
    - 10.2 の *"Except as to a statement that Section 10.4 describes"* が指す言明は 2 つある。今の形では「適用しない」の言明と *a statement withholding* で、T457 では「適用しない」の言明と *A statement so made withholding* になる。*so made* は「その人か、その人の授権を受けた者が、提出の時に、Contribution の中かそれと一緒に公開した記録の中で」を受ける。だから、Dedicator が提出によらずに置いた一般の通知（「非営利に限る」など）は、今と同じに例外の外に残る。Hermes の反例（issue 9161）は、この限定を落とした ±0 の形に当たったもので、*so made* の形には当たらない。
    - 10.4 の *"material as to which a person stated otherwise"* は、「適用しない」の言明を指す。この言明は 10.4 の第 1 文に残る。
    - 10.4 の末文 *"Nothing in Section 10.4 obliges anyone to submit or to accept anything."* は、条全体を指す。
  - **確立していないこと**: 草案の外（法の隙の台帳・逐条の参照・UNIQUE-READING）の引用は数えていない。崩れる閉じた根拠は、measure_trial_book の 504 が数える LH-97 の 1 つである。*so made* を「同じ内容の言明」と読む読み方では、提出の時でない言明も拾う余地がある。ただ、*made* は方法を受ける語で、内容は *withholding any part* が別に言う。

**比べ（1.7 の選び方・measure_trial_book の --select で 1 案ずつ元の草案 5,395 語に当てた・本文・2026-12-18）**: 10.4 の最初の文（110 語）を短くする案は 3 つあり、最初の文には 1 つしか当てられない（--select で 2 つを合わせると「置換が重なる」で止まる）。ただし §275 で最初の文に当たるのは第 1 組だけで、第 2〜5 組は §291 と重ならない（下の追記）。

| 案 | 語数 | 45 語超の文 | 最長の文 | 504（閉じた根拠の崩れ） | 文の切り方 |
| :-- | --: | --: | --: | :-- | :-- |
| いま | 5,395 | 25 | 110 | — | — |
| §291 T457（この節） | 5,397（+2） | 25 | 97 | 1（LH-97） | セミコロンを句点にし、2 つ目を *A statement so made* で始める |
| §275 T441 の第 1 組だけ | 5,403（+8） | 25 | 97 | 0 | *becomes a Dedicator for it.* で切り、外し方を *For a person, neither application nor Dedicator status follows if …* の新しい文にする。*a statement withholding* はセミコロンで前の言明につないだまま |
| §275 T441（5 組） | 5,385（−10） | 25 | 97 | 0 | 第 1 組に加え、署名・識別・末文を詰める |
| §276 T442（1.11・10.2・10.4） | 5,258（−137） | 18 | 97 | 15 行・16 断片 | 3 条を通して書き直す |
| §275 の第 2〜5 組だけ（2026-12-19 追記） | 5,377（−18） | 25 | 110 | 0 | 最初の文には触れず、署名・識別・末文だけを詰める |
| **§291 + §275 の第 2〜5 組**（2026-12-19 追記） | **5,379（−16）** | 25 | **97** | 1（LH-97） | 最初の文は §291 で切り、残りの 3 文は §275 で詰める |
| §291 + §275 の第 2・5 組（Codex の部分案・2026-12-19 追記） | 5,385（−10） | 25 | 97 | 1（LH-97） | 署名と末文だけを §275 で詰める |

- 最長の文を 97 にする働きは、どの案も同じである。その後の最長は 5.2 の 97 語の文である。
- 45 語超の文を減らすのは §276 だけである（25 → 18）。
- §275 の第 1 組は、外し方を新しい文で言い直す。そのため Hermes の反例（*A statement* が前の言明から離れる）の型には当たらない。ただし語が +8 になり、*neither application nor Dedicator status follows* が今の *applies … and becomes a Dedicator …, unless* と同じ効果かを当てる必要がある。議題 123 で採らなかった §254 T420 と同じ条で、Codex 自身も第 1 組を外した部分案（第 2・5 組）を挙げている。
- §291 は語が最も少ない（+2）。ただし、閉じた LH-97 の根拠の引用を 1 つ崩し、文を分ける相互参照の当て（逆側 (4)）を要する。
- **第 1 組の当ての結果（2026-12-19 追記・Hermes・Issue 9209・`ACD-1.0.jurisdictions-2.md` の「1.6 草案 10.4 の最初の文を 7 冊目の T441 の第 1 組の形…」の段・本文が引用と数えを照らした）**: 第 1 組は同じ効果ではない。*neither application nor Dedicator status follows* の名詞 *application* は、前の文の *applies* へ結ぶ語を持たない。そのため、提出の時に「適用しない」と述べた人が、後で同じ素材を自分で通知付きで公開したときの 10.2 の適用まで外す読みが立つ。*neither that application* とすれば前の文へ結べるが、+1 語で、それが同じ効果かは別に当てる要がある。
- **見立ての改め（2026-12-19・本文）**: 第一の候補は「§291 + §275 の第 2〜5 組」（−16・最長 97・504 1）である。残る当ては 2 つあった。§291 の相互参照（逆側 (4)）と、第 2〜5 組が今の語と同じ効果かである。前者は 12-19 に草案の中の 5 か所を当て、届き方は変わらなかった（逆側 (4) の追記）。後者は、門の読みの後に統合が当てる。後者は特に、識別の文で *a person stated otherwise* を *anyone stated otherwise* に替える所を見る。下の元の見立ては、第 1 組の当ての前に書いたもので、残しておく。
- **第 2〜5 組の当て（2026-12-19・2 人が別々に当て、食い違いがある・1.7 の合議の材料）**:

| 組 | 統合 590ac5（反例の担当・統合から本文への便） | Hermes（Issue 9216・`ACD-1.0.jurisdictions-2.md` の「1.6 草案 10.4 の末文を 7 冊目の T441 の第 5 組の形…」の段） |
| :-- | :-- | :-- |
| 第 2 組（署名の採用） | 同じ効果と見る。残る点は 1 つ: *The submitter* が「Contribution の」の錨を失う。10.4 は Contribution でない素材の提出も扱うので、署名の採用が Contribution でない提出に及ぶ読みの余地が出る（害は小さい） | 反例を作れなかった |
| 第 3 組（識別・*a person* → *anyone*） | **効果が変わりうる**。今の *a person* は、前の文の「その人か、その人の授権を受けた者」の言明を受ける読みが自然である。*anyone* は、授権の無い第三者の言明まで含むと読みやすい。そうすると識別の義務が効かない言明の素材にまで広がり、識別が覆いの範囲を誤って示す。案: *a person* を残す | 反例を作れなかった（どちらも不定の語で、範囲は動かないと読んだ） |
| 第 4 組（*does not cover* → *excludes*） | **効果が変わりうる**。識別する素材の 3 つ目の類（提出されたが Contribution でないもの）は、Dedication が「除外する」ものではなく、そもそも届かないものである。案: *does not cover* を残す | 反例を作れなかった |
| 第 5 組（末文） | *obliges* を *compels* に替えると、語の種類が替わる（強制はしないが義務は課す、という読みの口になる）。案: *Section 10.4 obliges no one to submit or accept anything.*（12 語 → 10 語） | **反例**。名詞の *acceptance* は、草案では 4.2 の申込みの承諾の意味でだけ使われる。主語 *anyone* と目的語 *anything* が消えるので、1.4 の 2.6 が名指した「献呈者は寄与を受け入れる義務を負わない」が文言から読めなくなる |

  - 第 5 組は、2 人とも元の形を採らない向きで一致する。統合の案は動詞の *accept* と目的語を残すので、Hermes の反例を避ける。
  - 第 3・4 組は、統合が「変わりうる」、Hermes が「反例なし」で食い違う。本文の見立ては統合の側である。今の文の *a person* と *does not cover* は、識別の義務の範囲を決める語で、短くしても 1〜2 語しか減らない。
  - **統合の案の形の測り**（本文が measure_trial_book --select で元の草案 5,395 語に当てた）: 第 2 組はそのまま、第 3 組は *a person* を残す（他の詰め方は採る）、第 4 組は採らない、第 5 組は統合の案の形とした。
    - 単独で 5,383（−12）・45 語超 25・最長 110・504 0。
    - **§291 と合わせて 5,385（−10）・最長 97・504 1（LH-97）**。
    - 第一の候補は、この形に替わる（元の第 2〜5 組の −16 は、効果の変わりうる組を含む値である）。
- **5.2 も合わせた場合（2026-12-19・本文・逆側 (3) の訂正を受けて）**: §269 T435 は 5.2 に当たり、10.4 の 3 案と重ならない。上の第一の候補に T435 を合わせると、5,375（−20）・45 語超 24・**最長 90**（7.5 と 1.11 の 90 語の文）・504 1（LH-97）になる（measure_trial_book --select で元の草案に当てた）。最長の物差しは 110 → 90 まで動く。ただし T435 の効果の当ては済んでいない（逆側 (3) の訂正）。〔2026-12-20 補い（本文）: T435 には Hermes の反例がある（issue 9282・放棄の届く範囲・§269 の反例の段）。採るなら部分案 (ii) の形で −21 になる。採らなければ −10 に戻る〕
- （元の見立て・12-18）本文の見立て: 語数の上限の余白を優先するなら、§275 の 5 組（−10・504 0）が §291 に勝る。それには、§275 の第 1 組の効果の当てが済むことが条件である。当てが済まなければ §291、45 語超まで動かすなら §276 になる。1.7 の草案で、反例の担当が §275 の第 1 組を当ててから決める。

- **採否**: **採らない**（議題 141・2026-12-25）—— 504 が 1（LH-97）。§915 → 1.7 の冊 §303（T469）に替わられた。1.8 の全数の表へ〔2026-12-25 まで: （1.7 —— §275 の第 2〜5 組・§276 と合わせて決める）〕
