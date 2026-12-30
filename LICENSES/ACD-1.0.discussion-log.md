---
file: LICENSES/ACD-1.0.discussion-log.md
audience: ai, human (提出者), 監査人, 第三者全般
last-updated: 2026-12-28
canonical-ref: LICENSES/ACD-1.0.submission.md (提出パケット・§B が license-review 宛の文面) / LICENSES/ACD-1.0.review-responses.md (想定問答) / LICENSES/FROZEN.md (凍結と VENUE-DATA)
---

# ACD-1.0 — 議論ログ（license-discuss → license-review の橋渡し）

> **発信は 2026-09-17 に再開した**（オーナーが ACD-1.1 の短い Discussion Request を自分の言葉で `license-discuss` へ送った）。2026-09-09 から 09-17 までは止めていた —— OSI Moderators が両リストへ「AI が全部または大半を書いたと疑われる投稿は拒否する」と投稿したため（`ACD-1.0.against.md` #119 / `ACD-OSI-BOTTLENECKS.md` **B14**・逐語は `rounds/`）。**再開後の 1 通（2026-09-17）は moderation で拒否されており、リストに届いていない**（`against.md` #215・2026-09-23 に steward が提供した転記による。09-21 時点の「現れたかは未確認」は #192）。**単一ソースは `FROZEN.md` の `POSTING-STATUS` marker**で、**Check 467 が状態を述べる面と恒久の手続きの面を両方向で照合し、467c が「停止している」という現在形の残存を LICENSES 全体で禁じる。**


```
現在の venue : LICENSES/FROZEN.md の VENUE-DATA marker が単一ソース (Check 458 が整合を強制)
本書の役割   : license-discuss で実際に何を言われ、それにどう答え、何が変わったかの記録
なぜ要るか   : 次の段階 (license-review) で「その点は discuss で扱った」と示せるようにするため
本書の性質   : 非規範。ライセンス本文の一部ではない
```

## 0. なぜこの記録が要るのか

OSI の通常の順序は **`license-discuss`（議論）→ `license-review`（承認申請）**である。後段へ進むとき、**前段で何が起きたかを示せるかどうかで受け取られ方が変わる**。

- 示せる場合 —— 「この点は discuss で指摘され、こう答えた／こう直した」と書ける。読む側は同じ議論を最初からやり直さずに済む。
- 示せない場合 —— 提出は「前の議論を無視してもう一度出してきた」ように見える。**これは内容の是非以前に心証を損なう**。

そして人間の記憶は当てにならない。**言われた直後に書く**のが唯一の方法である。

## 1. 書き方

指摘を受けたら、その日のうちに 1 行足す。**自分に不利な指摘ほど先に書く。**

| 列 | 何を書くか |
|---|---|
| 日付 | 受けた日（YYYY-MM-DD）|
| 指摘 | **相手の言葉に近い形で**。要約して角を丸めない |
| 出典 | list 名 + 日付（公開アーカイブなので辿れる形で）。**個人名を推測で書かない** |
| こちらの答え | 実際に返した内容（返していないなら「未回答」）|
| 帰結 | `認めた` / `反論した` / `次版候補` / `撤回検討` / `未回答`（**2026-09-28**: 旧値 `1.1 候補` を改めた。1.1 は凍結済みで、次版候補の行き先は**その時点の草案の CHANGELIST**（2026-11-01 時点は `ACD-1.4-CHANGELIST.md`。旧記述は `ACD-1.2-CHANGELIST.md` で、1.2 と 1.3 は確定済み））|

### 守ること

1. **予測が外れたことも書く。** 想定問答（`ACD-1.0.review-responses*.md`）が当てにいって外した項目は、削らずに「外れた」と記録する。**次に読む者にとっては、当たった予測より外れた予測のほうが情報量がある。**
2. **本文は直さない。** 凍結中であり、妥当な指摘への正しい対応は「次版でこうする」と書くことである（**2026-09-28 訂正**: 1.1 は 2026-09-17 に確定・凍結済みなので、いま直す先は次版である。旧文は「1.1」を名指ししたまま残っていた。**2026-10-17 追記**: 1.2 も確定したので、いまの作業場は `ACD-1.3-DRAFT.txt`。**2026-10-29 追記**: 1.3 も 2026-10-25 に確定したので、いまの作業場は `ACD-1.4-DRAFT.txt`。**2026-11-23 追記**: 1.4 も 2026-11-23 に確定したので、いまの作業場は `ACD-1.5-DRAFT.txt`。**2026-12-04 追記**: 1.5 も 2026-12-04 に確定したので、いまの作業場は `ACD-1.6-DRAFT.txt`。**2026-12-25 追記**: 1.6 も 2026-12-25 に確定したので、いまの作業場は `ACD-1.7-DRAFT.txt`。版が動くたびにここが古くなるので、以後は `LICENSES/README.md` の「次版の草案」行と Check 468k が権威）（Check 453 が機械強制）。
3. **相手の主張を代弁しない。** 引用は最小限にし、解釈を加えるなら「こちらの読み」と明示する。公開アーカイブに残る議論なので、歪めた要約は後から照合されうる。
4. **反論した場合も、反論の根拠を書く。** 「納得しなかった」だけでは、後で自分が正しかったのか判らない。

## 2. ログ

<!-- 新しい entry を **上** に足す（新しい順）。**空のログは「何も起きていない」を意味しない** ——
     何も書いていないだけかもしれない（`REVISION-PROTOCOL.md` §3.5）。だから沈黙は §2.5 に
     日付つきで**明示的に記録する**。この comment はかつて「空のままなら事実の記録である」と
     述べており、protocol が退けている当の考えを本文側で主張していた（2026-09-06 に是正）。 -->

| 日付 | 指摘 | 出典 | こちらの答え | 帰結 |
|---|---|---|---|---|
| — | *（まだ記録なし。license-discuss へ投稿済み・反応待ち）* | — | — | — |

## 2.5 沈黙の記録（`REVISION-PROTOCOL.md` §3.5 が要求する層）

**沈黙は既定の状態であって異常ではない**（同分野で審査中の ModelGo は、2026-01・05・07 の 3 回の
フォローアップの後、2026-08-27 に McCoy Smith 氏が委員会を代表して初めて返事をした。
2026-12-26 訂正（issue 21634）: ここは「いずれも返信を得ていない」と書いていた）。だが**沈黙を記録しないと、後から「何も来なかった」のか
「誰も書き留めなかった」のかを区別できない**。区別できない記録は、審査者にとって記録ではない。

**ここに書くのは「観測した」という事実であって、アーカイブを我々が走査した結果ではない。**
返信はオーナーがメーリングリストで追い、来たときは**全文そのまま**渡される運用なので、
この表が言えるのは「その日までに転送されたものは無い」までである。**言えることの範囲を
先に書く**のは、後から「確認した」と読まれないためである。

| 観測日 | 対象期間 | 状態 | 何によって言えるか |
|---|---|---|---|
| 2026-09-06 | 2026-08-27（受理）〜 2026-09-06 | **反応の転送なし** | 返信が来たらオーナーが全文そのまま渡す運用。その転送が無い |
| 2026-09-06 | 同上 | **アーカイブにも後続なし**（転送の不在より強い） | **公開アーカイブを直接読んだ** —— `license-discuss` 2026-08 に我々の 1 通（08-26 17:17）、同題の後続 **0 通**。2026-09 は別スレッド 2 通のみ。**この行だけは「我々が走査した結果」である**ので、上の但し書きの例外として明記する |

**⚠ 混同しないこと**: 同じ期間に steward は `license-review` へ 4 通投稿し、4 人が関与している
（`PEER-REVIEW-WATCH.md` §0.6 / `rounds/`）。**それは沈黙の反証ではない** —— どれも他者の提出に
ついての質問であって、ACD-1.0 への応答ではない。**この 2 つを混ぜると、記録が実態より良く見える。**
逆に、混ぜないために「返信ゼロ」とだけ書くと、読み手は venue 全体についての主張として受け取る
（`AS-OF.md` はこの理由で 2026-09-06 に射程を書き足した）。**沈黙は必ず「何についての沈黙か」と対で書く。**

**催促はしない**（`REVISION-PROTOCOL.md` §3.5: フォローアップは稀に、そして繰り返さない）。
**沈黙の間にやることは決まっている** —— 本文は凍結のまま、ドシエの精度を上げ、同時代 instrument を
観察し、指摘が来たときに即座に回せる状態を保つ。**待つことと止まることは違う。**

## 3. license-review へ進むときに使う要約（ログが埋まってから書く）

提出時、§2 のログから **3 点だけ**選んで本文に織り込む。全部並べると読まれない。

選ぶ基準:

1. **最も強い反対意見**（それに答えていないと見なされるのが一番痛い）
2. **こちらが認めた点**（誠実さの証拠になり、かつ相手の労力に報いる）
3. **テキストに影響した点**（あるなら。無ければ「変更には至らなかった」と書く）

英文の型:

> **What came out of the license-discuss thread.** I raised this on license-discuss on
> <date>. The strongest objection was <X>; my answer is in <section>. I accepted <Y> and
> have recorded it as a change for a successor version — the text under review here is
> unchanged, because I did not want the document being read to drift while it was being
> read. Nothing raised there has been left unanswered; the full log is at <URL>.

**「答えていない指摘がある」場合は、それも書く。** 隠すと、指摘した本人が review 側にいた場合に必ず露見する。

## 3.5 これまでの経緯（事実の記録）

| 日付 | 何が起きたか | 出典 |
|---|---|---|
| 2026-08 | **申請はしていない。** 承認を求めようとした際、OSI 側（Nick Vidal 氏）から「**まずはディスカッション**」と案内があり、`license-discuss` へ出した。**実際に出したのは discussion のみ** | オーナーの直接の説明（2026-09-04・同日に補足） |
| 2026-08-27 | `license-discuss` が投稿を受理（メーリングリストの受領通知）。返信はまだ無い | 受領通知 |
| 2026-09-04 | レビューの経過はオーナーがメーリングリストで追っている。返信は**全文そのまま**渡される運用 | オーナーの説明 |

**なぜこれを書くか**: `REVIEWERS.md` は当初「discussion を先にするのは意図的な順序である」と
書いていた。**順序は OSI 側の案内によるもので、こちらの見通しの良さではない。**

**そしてこの記録自体を 1 度直している。** 最初の是正で「まず OSI へ申請に行った」と書いたが、
**申請はしていない**（2026-09-04 オーナー補足）。過大に書いたのを直す過程で、今度は逆方向へ
行き過ぎた形である。**「discussion に先に出した」は事実**であり、変わったのは
「その順序を我々が選んだのか」だけである。

一般化すると: **是正は一方向に偏らない。** 過大を直すと過小になりうる。共通するのは
**確かめずに書いた**ことで、書けるのは (a) 本人が述べたこと (b) リポジトリに証跡があること
の 2 つだけ、どちらでもないなら「した」とも「していない」とも書かない。

なお SPDX を出していないのは**こちらの判断**である（実使用 1 件で「相当程度の実使用」を
満たさないため）。順序の話と混ぜない。

## 3.6 Nobody replied on license-discuss. Is the text ready for license-review?

*(Added 2026-12-28, issue 21778. For reviewers, in English. An AI model wrote it; it is a record, not text to be sent to a list.)*

**Short answer: on one measure that people on the deciding side have used, no.** ACD-1.0 has been on `license-discuss` since
2026-08-26 and has drawn no reply, so nobody can say that its discussion has matured, and the silence is not agreement
(`ACD-1.0.against.md` #109). What the record does not show is that a reply is required before a submission. Both sides follow.

**What OSI's page says.** The process page encourages the step and does not make it a condition:
[*"we also encourage license submitters to ask for advice on the license-discuss list before formally submitting a license to license-review"*](rounds/2026-09-14-osi-normative-pages-snapshot.txt#L28-L28).

**What people on the deciding side have asked for** (15 messages that sent a licence or a topic to `license-discuss` before review,
found by pattern, so a lower bound; `ACD-1.0.review-readings-12.md` §1.585, in Japanese):

| Measure | Messages | ACD-1.4 today |
|---|--:|---|
| The state of the discussion. The latest is Simon Phipps, in a personal capacity, to another submitter: do [*"not attempt review until the discussion has reached a point where that is appropriate"*](rounds/2026-12-license-review-ef-nitrogen-1-0-smith-phipps-chestek-defer-human-in-loop-observed.txt#L247-L248) (2026-12-22) | 6 | **Not met.** No reply to 1.0, and 1.4 has not reached the list |
| Days. Pamela Chestek, to another submitter: [*"at least 30 days for feedback on license-discuss before submitting to license-review"*](rounds/2026-01-license-review-project-tick-v2-chestek-30-days-hard-no-observed.txt#L22-L23) (2026-01-23) | 1 | **Not met by 1.4.** Only 1.0 has had the days. The plan is to post the version to be submitted, or its difference from 1.0, and wait at least that long |
| The topic belongs on the other list; or the order alone, with no measure given; or a lawyer first | 8 | The order is the one we follow. No lawyer has read ACD |

**What points the other way.**

- **A licence whose draft drew no discussion there went on to review and was approved.** Luis Villa brought a draft of MPL 2.0 to `license-review`
  for early comments in October 2010 and wrote that [*"submission of Alpha 2 to license-discuss created no discussion there"*](rounds/2010-10-license-review-mpl2-alpha3-villa-discuss-no-discussion-early-review-observed.txt#L86-L87).
  The discussion then took place on `license-review`, and [*"the OSI has approved MPL 2.0 as an open source license"*](rounds/2012-01-license-review-mpl2-fogel-osi-approved-mpl-2-0-observed.txt#L28-L28) (January 2012).
- **McCoy Smith, who now chairs the committee, described the list as a place some people use:** using it [*"to get an initial sense of whether a license might get approved"*](rounds/2026-01-03-license-discuss-curl-license-observed.txt#L132-L133)
  is *"OK"* (2026-01-05, on the curl licence). The message does not call it a stage that has to be completed.
- **Of the six messages that measure the discussion, the five about a particular licence came after that licence had drawn objections.** None of the
  15 tells a submission that has drawn none to wait until its discussion is ripe.

**Why that is weaker than it looks.** MPL 2.0 revised an approved licence that thousands of projects used, had Mozilla's lawyers behind it, and had been
discussed on a public list of its own. ACD is a new text with one adopter, the steward's own repository, and no lawyer's review. The MPL case shows
that going on after silence was not held against that licence; it does not show the same for a new one. Five of the 15
messages are from 2026, as many as in any year, so the advice to go to `license-discuss` first is not fading. And part of our silence may be
non-delivery: at least three of the project's posts were rejected in moderation, one of them the request about ACD-1.1 (`ACD-1.0.against.md` #215).

**What a submission should therefore say, as facts for the owner to put in their own words:** when each text was posted and whether it arrived, that no one
replied, and what changed since the posted text ([`REDLINE-1.0-TO-1.4.txt`](REDLINE-1.0-TO-1.4.txt)). It should not say that the list raised no objection:
nobody is known to have read the text and found none. If the committee would rather see a discussion first, withdrawing
and going back to `license-discuss` is open to the steward, and no frozen text has to change for it.

## 4. 現在の状態

- **license-discuss**: 投稿済み・反応待ち（`LICENSES/FROZEN.md` の VENUE-DATA が単一ソース）
- **license-review**: 未投稿。文面は `ACD-1.0.submission.md` §B にあるが、**§3 の要約を織り込んでから**送るのが望ましい
- **SPDX**: 未提出（実使用が薄いため意図的に見送り）
- **本文**: 凍結中。ACD-1.0 が指すテキストは動かさない

---

**Lost?** [`QUESTION-INDEX.md`](QUESTION-INDEX.md) indexes every worked entry in this directory by
the question it answers. [`AS-OF.md`](AS-OF.md) lists which claims about the outside world were
verified when. [`ACD-1.0.against.md`](ACD-1.0.against.md) is the case against approving this.

---

## ラウンド 0（リスト外・2026-09-14）—— 初めて届いた、本文への実質的な外部レビュー

**このログは「license-discuss で実際に何を言われたか」の記録として作られ、そこは空のままである。**
**これはリスト外で届いたものなので、別の欄として置く。混ぜない。**

**出自（正確に）**: **Perplexity のレビューをオーナーが受け取り、共有した**（本人申告）。
逐語は `rounds/2026-09-14-external-review-acd-1.1-draft-received.txt`。
**リストには届いていない。公開アーカイブに無い。我々が発注したものでもない。**

**照合した対象は当時の草案。** [受領記録](rounds/2026-09-14-external-review-acd-1.1-draft-received.txt#L13-L20) によれば、オーナーが渡した現物は 2026-09-14 時点の `LICENSES/ACD-1.1-DRAFT.txt` と byte 一致した
（`sha256 e61f9f6a278d8fa636cac01c887f3fd6b70c24e31e7b8587002e78c98a9bc3ba` / 38,432 bytes）。
後に凍結した [ACD-1.1.txt](ACD-1.1.txt) は 35,203 bytes で、[凍結表](FROZEN.md) の SHA-256 は `79f54dc6cea8bde42df651ebbcccbf60aa943e44bf8219aed7e4caf4a2223b38`。以下の分類が対象にしたのは草案であり、1.1 確定版や提出候補 1.4 にも同じ指摘が当たるかは各版で照らし直す。
**下の分類はすべて「現行の草案に当てて確かめた」結果なので、もし読まれたのが旧版だったなら、
全部が別の成果物についての測定になっていた。**
**⚠ そしてこの照合は分類を書いた*後*に行った** ——**書いている間、レビュー対象の同一性は
仮定のままだった。** 結果は合っていたが、仮定は仮定である。
**次に外部レビューが届いたら、分類より先に対象の byte を pin すること。**
**したがってこれは (a) OSI のフィードバックではなく、(b) `license-review` 参加者の見解でもなく、
(c) 法的レビューでもない** —— **B1 は 1 ミリも動かない。**
**言えるのは 1 つだけ: 本文を冷たく読んだ外部の読み手が、最初に何を見るか。**
**それは B13（理解コスト）の直接の観測である。**

### 分解と分類（15 点）

**分類**: `新規` = ドシエに無かった / `既知` / `部分` = 一部は既出 /
`不採用` = 指摘は受けるが処方は採らない。**現物に当てて確かめた結果だけを書く。**

| # | 指摘 | 判定 | 根拠（実測） |
|---|---|---|---|
| 1 | **§15.1 の解釈規則（widest permission と least obligation）が曖昧な条項を利用者有利へ広げる ——特許許諾の範囲も広がりうる** | **🔴 新規（本レビュー最大の収穫）** | **⚠ 初版はここで「`widest permission` は全 .md で出現 0 ＝解釈規則を一度も分析していなかった」と書いたが誤り**（**想定問答 Q22 が §15.1 を正面から扱っている**。**文字列の出現数を被覆の主張として報告した** ——#87 の誤りの再発）。**新しいのは「一度も見ていない」ではなく「向きを見ていない」ほうである** ——Q22 は*執行可能性*を扱い、**どちらの向きに効くかを扱っていない。しかも向きは我々に不利側** ——§8.4 の広さは B7（uptake）の中心で、**§15.1 はその曖昧さを採用者の不利に解決する。§15.1 → B7 の連結は誰も書いていない** |
| 2 | **条文の中に立法理由が入り、説明文が operative term と一体化する** | **🔴 新規（B3 の言い換えではない）** | B3 は**語数**、B13 は**審査者の注意**の問題として記録されていた。**これは解釈上の危険**（理由部分が後から別の意味で読まれる）。**本文の構成原理としては論じていない** |
| 3 | **§8.4「使用に依存する請求項」の境界事例 6 件**（学習データの一部／埋め込みの再利用／必要条件でない場合／同一構成へ独立に到達可能／請求項の一要素のみ／配布でなくサービス提供） | **🔴 新規（材料として）** | E6 / E15 / B7 で**広さは論じたが、境界の作例が 1 つも無い**。**想定問答へそのまま使える。** ただし**「曖昧だ」という結論自体は既知**（E15） |
| 4 | §6.3 が、権限の無い第三者の Reservation まで撤回するように読める | **部分** | **#36 が §6.3 の射程を扱っている**が、論点は「我々の逐条説明が実際より狭かった」であって**明確性の危険ではない**。現物では **"to the fullest extent the Dedicator is able"** が限定し、§6.2 末文が「他者の Reservation を破らない」と述べる。**実体は防御可能だが、§6.2 が「§6.3 が扱う」と送った先で、送り主が否定したことを述べているように読める ——読み順の問題（E7 と同族）** |
| 5 | §2.6 の opt-out に未処理の実務ケース 7 件（うち **"not a Contribution" 表記の曖昧さ**） | **部分 —— 独立収束が重要** | **2026-09-13 に我々が単独で見つけた穴**（§1.9 が「Contribution ではない」と標示された材料を定義から除外するので §2.6 の識別の約束が起動しない）**と同じ箇所を、独立の読み手が挙げた。** 収束は、その穴が**冷たい読み手にも見える**ことの証拠 |
| 6 | §16.4 の冒頭が、改変版の配布自体を禁じているように読める | **部分（実測で 5 件中 4 件は既に本文に在る）** | 現物に当てた: (1) Work へ不適用 = **§16.5 が明言**、(3) 禁止対象は誤認させる同名配布のみ = **§16.4 の目的節**、(4) 別名なら可 = **§16.4 第 3 文**、(5) 条件を課さない = **§16.5 + §10.5**。**欠けているのは (2)「改変版を*作ること*自体は禁じていない」だけ。** 残るのは**第 1 文の第一印象** |
| 7 | SPDX 識別子を本文に書くと登録済み・承認済みと誤認されうる | **部分 + 処方は不採用** | **E1 として記録済み**だが、E1 の害は**非適合**であって**「地位の誤認」ではない ——この面は新しい。** ただし処方（*"Proposed … / Pending OSI and SPDX review"*）は**採らない**: **一時的な状態を恒久のテキストへ書き込むこと**であり、**E1 を「直さない」と決めた理由そのもの**（`ACD-1.1-CHANGELIST.md` §0.7）。**⚠ 2026-11-03 注**: E1 はこの #7 を契機に **2026-09-14 に「直さない」を覆し、1.1 で閉じた** —— 処方の一時的な告知ではなく、いつの時点でも真な形（推奨 notice に *"(LicenseRef-ACD-1.1 while not on the SPDX License List)"* を添える・SPDX の規則そのもの）で（`ACD-1.0.errata.md` の E1・`ACD-1.1-CHANGELIST.md`）。処方を採らなかったことは正しい記録として残す |
| 8 | §2.8 の承継人拘束が Dedicator の権限内に限定できているか | 既知 | §2.8 は 2026-08-23 に追加した条項で `acd-license-rationale.md` に設計根拠がある |
| 9 | §5.3 / §8.6 / §12.4 の第三者受益者効果が法域を跨いで断定的すぎないか | **既知の対象・未使用の角度** | `jurisdictions.md` が法域地図を持つが**「断定的すぎるか」では見ていない。要確認として残す** |
| 10 | §11.3 の false attribution が利用者に実質的義務を課していないか | 既知 | #100 / #101 と `comparison.md` §1.7（**BSD-3 第 3 条は条件、Apache §6 は reach の限界、我々は後者より弱い**） |
| 11 | §15.4 の "reformed to the minimum extent" が裁判所の再構成を広く許しすぎないか | **新規（小）** | §15.4 の分析がドシエに無い。**ただし OSD 適合には効かない**（分離可能性条項は承認済みライセンスに広く在る） |
| 12 | §16.2 が、本文なしで名称・識別子だけで全条件を適用する構造 | **部分** | **E16 が同じ条項の逆側**（§2.6 の痕跡なき opt-out と §16.2 の "terms apply in full" が逆を向く）を扱う。**「偽版との混同」という面は未記録** |
| 13 | 三重構造（§3 / §4 / §5）の意図が明確で強み | 既知（有利） | B4 の分析と一致。**外部の読み手に意図が伝わったことの実測** |
| 14 | 無条件性は強く書けている（§4.3 / §10.1〜10.4） | 既知（有利） | OSD 逐条照合と一致 |
| 15 | §9 が機械生成物の権利不存在を断定していない点は維持すべき | 既知（有利） | E4 で *"no enforceable claim arises"* へ改めた判断と**同じ方向。外部の読み手が独立に支持した** |

### この分解が establish しないこと

- **承認確率について何も示さない。** 出自が AI レビューであり、**リストの審査者が何を重視するかの標本ではない。**
  **その優先順位を OSI の優先順位として読むのは #109 と同じ誤り**（標本と母集団の取り違え）。
- **B1 を動かさない。** 「レビューを受けた」とは書けるが、**「法的レビューを受けた」とは書けない。**
  **提出パケットでこれを第三者レビューとして提示してはならない** ——
  **AI 起草への懸念（B14）が現に在る場で、AI 由来の批評を人手のレビューとして示すのは最悪の形である。**
- **有利な 3 点（#13〜#15）を「外部が支持した」と強く読まない。** 同じ理由で標本にならない。

### 逆側（常設の逆読み）

**最大の効用は指摘そのものではなく「冷たく読むと何が最初に目に入るか」である。**
**#1 / #2 / #3 は「最後まで読めば答えがある」類ではなく「読んでも境界が決まらない」類**で、
**それは B13 が測っている当のもの**。**逆に #6 のように 5 件中 4 件が既に本文に在る指摘は、
「答えが在っても、読む順によっては届かない」ことを示す ——これも B13 の観測であって本文の欠陥ではない。**

**過大評価の危険**: **1 件の外部レビューは 1 件である。**
**「外部レビューで指摘されたから直す」を積み上げると、リストが実際に論じる論点集合
（§1.78 の実測: 条件・義務・終了・束ね方）から**優先順位**が離れていく。**

> **⚠ 2026-09-14 に、この段落の結論を撤回した。** 直前までここは
> **「採るのは『我々の測定に無かった次元』だけにする」**と書いていた。**これは誤りである。**
> **オーナーの指摘（同日）**: *「レビュー主体が何だとしても、有用な部分は取り込むべきだと思うよ。
> 内容と、レビュー主体は異なると思うよ。」*
>
> **2 つの別々のことを、1 つの規則に畳んでいた。**
>
> | 主張 | 出自は関係するか | 判定 |
> |---|---|---|
> | **どう提示するか**（「法的レビューを受けた」と書けるか）| **する** | 維持。**B1 は動かない**し、AI 由来の批評を人手のレビューとして提出パケットに出してはならない |
> | **優先順位をどれだけ動かすか** | **する** | 維持。1 件は 1 件で、ロードマップを 1 レビューで組み替えない |
> | **個々の指摘が正しいかどうか** | **しない** | **撤回対象。条文についての指摘は、本文に当てれば真偽が決まる。誰が言ったかは真偽を変えない** |
>
> **実害が出ていた。** 上の分類で `部分` / `既知` と付けた項目のうち、**#4（§6.3 の読み順）と
> #6（§16.4 の第一印象）は、現物に当てた結果「実体は防御可能だが読みには危険が残る」と
> 自分で書いておきながら、直さずに置いた。**
> **「既に論点としては知っている」は「本文が最善である」を意味しない。**
> **そして 1.1 は草案であって凍結されていない** ——Check 453 が pin するのは 1.0 の 3 file だけで、
> **直せる状態にありながら直していなかった。**
>
> **正しい規則**: **出自は*帰属*と*重み付け*にのみ効く。個々の指摘は本文に当てて可否を決め、
> 通ったものは取り込む。**

### ラウンド 0 の適用（2026-09-14）

| 指摘 | 適用 | 形 |
|---|---|---|
| **#4 §6.3** | **本文を改訂** | **レビューの処方（狭める）は採らなかった** ——第三者が付した Reservation で Dedicator が現に撤回できるものが射程から落ちるため。**射程を保ったまま誤読だけを殺す**形にし、**撤回（できる場合に限る）と依拠しない宣言（常に成り立つ）を分けた** ——元の条文はこの区別を持っていなかった |
| **#6 §16.4** | **本文を改訂** | 実測で**5 点中 4 点は既に在った**ので、欠けていた 1 点だけ: *"Making a modified text is not restricted; what is restricted is distributing one."* |
| **#1 §15.1** | **register + 提出資料へ**（本文は変えない）| B7 の欄に分析、想定問答へ **Q22b**（「どちら向きに効くのか ——特許許諾まで広げるのではないか」）。**Q22 は §15.1 を*執行可能性*の角度で既に扱っており、向きは扱っていなかった。** **§15.1 は削れない**（利用者保護であり、**承認基準「曖昧さが実質的効果を持たない」の側では有利** ——外すと曖昧な条項が許諾を*狭める*方向に主張されうる）|
| **#3 §8.4 の境界 6 件** | **想定問答へ**（本文は変えない）| 6 件すべてを条文に当てた。**5 件は条文の語（"use" / "resulting from" / "depends upon"）で答えが出る** ——「射程は無限」への反論が抽象論でなく作例で示せる。**6 件目（連鎖の深さ）は答えを持っていないので、持っていないと書いた。** **🔴 副産物: 4 件目で 1.0 と 1.1 の答えが割れる** ——**1.0 には因果の文が無く、"resulting from that use" は事実的因果として読める**ので **Work が不可欠でなくても射程に入る。E15 で 1.1 に足した 1 文が実際に何をしているかが、この 1 件で目に見える** |
| **#2 立法理由の混入** | **測った → 移さない**（下の §「#2 を測った」）| **10.0%**（operative 4,441 語中 **442 語 / 11 文**）。**大半が gap 主張の担い手**で、外へ出すと**非重複性の根拠が本文から消える。** そして**レビューが名指しした危険（説明文が義務を生む）は §10.1 が構造的に封じている** |
| #7 SPDX | **処方は不採用・面は記録** | 一時的な状態を恒久テキストへ書くのは E1 を「直さない」と決めた理由そのもの（**2026-11-03 注**: E1 はこの #7 を契機に 2026-09-14 に別の形 —— LicenseRef- の併記 —— で閉じた。上の #7 の行）|
| **#9 §5.3 / §8.6 / §12.4** | **🔴 当てたら出た → E17 → 1.1 に反映済み** | 第三者受益者の法理はドシエで未分析だった。当てると**非対称が出た** ——**§12.4 は *"to the fullest extent the law permits the Dedicator to bind them"* と限定し、§5.3 は同じことを限定なしで述べていた。** **2026-09-14 にオーナー裁可で 1.1 へ反映** ——**§12.4 と同一の限定**を付け、第三者受益者としての依拠にも法域の限定を付け、***"run with the Work"* を落とした**（無体物への不動産の比喩・直後の明示的拘束と重複）。**記録時の見積もり「限定を付けると保証が弱くなる」は高すぎた** ——**§8.6 が「§5 は第三の footing」と述べており、§3 と §4 が直接働くので穴は開かない。§5 を単独で見ていたから出た見積もりだった** |
| **#11 §15.4**（1.1 では §15.2）| **当てた → 実害小・ただし観察が 1 つ** | 「裁判所の再構成を広く許しすぎないか」。**構造は健全**（*"minimum extent necessary … preserving its purpose"* に限定され、**再構成できなければ当該法域についてのみ分離**する fallback がある）。**観察**: **reformation 条項は通常*制限的な*条項（競業避止等）を救うためにある。本 instrument には救うべき制限が無い** ——**実務的な仕事をしているのは再構成の枝ではなく分離の枝である。** OSD 適合には効かない |
| **#12 §16.2** | **当てた → 答えは既に条文にある** | 「本文なしで識別子だけで全条件が適用される構造。偽版との混同は」。**§16.2 は *"this Dedication"* に錨を下ろしており、§16.4 が名称と識別子を固定テキストに結び付ける** ——**したがって偽の「ACD-1.0」が流通しても、識別子が指すのは真正なテキストのままである。** 他人の著作物に無断でタグを付ける場合は **§2.7**（Dedicator が持つ権利にしか及ばない）と **§16.3**（1.1 で E2 により *"in which they hold rights"* を追加）が答える。**1.1 の E14（識別子を族へ拡張）がさらに強める** |

**⚠ 本文を変えた 2 件で、1.1 は初めて語数が増えた（4,866 → 4,919）。**
**理由と、その理由を繰り返し使わない旨は `ACD-1.1-CHANGELIST.md` §0.10 に書いた。**

### #2 を測った —— 立法理由は 10.0%、そして大半は外へ出せない（2026-09-14）

**レビューの指摘**: *「条文の中に立法理由が入っており、説明文が operative term と一体化する。
`Commentary (non-operative)` として本文外に出す検討を勧める」*。
**「移す」と決める前に測った。**

**測り方**: `1. DEFINITIONS` 以降を条ごとに分解し、**説明を導く語**
（*"This is stated expressly because"* / *"The grant is necessary because"* /
*"deliberately absent"* / *"would be read down"* 等）**を含む文**を数えた。
**これは下限である** ——語で拾える形の理由文しか数えていない。

| 測定 | 値 |
|---|---|
| operative body | **4,441 語 / 77 条** |
| 理由文として拾えた文 | **11 文 / 442 語** |
| 割合 | **10.0%** |
| 集中先 | **§8.4（3 文 138 語）**・§2.6・§2.8・§8.6・§6.5・§12.4 |

**結論 1: 外へ出しても B3 は解けない。** 442 語を全部落としても **4,919 → 約 4,477 語**で、
**Chestek 氏（委員・元委員長）が *"excessively wordy"* と呼んだ 3,888 語に届かない**（§1.78 / B3 の実測と整合）。
**「長さの解決策」としては成立しない。**

**結論 2: 大半は gap 主張の担い手である ——ここが決定的。**
- **§8.4 の 3 文**は *"This is a grant in its own right and not a clarification of Section 8.1"* と
  述べる。**これは「読み下される（read down）」ことを防ぐために在る** ——外せば、
  **その文が防いでいる読みを招き入れる。**
- **§6.5** は *"silence on this subject has proved ambiguous in practice"* ——**gap 主張そのもの。**
- **§4.4** は、提出文 §B.0 が **Unlicense との差**として挙げている当のもの ——
  *"That argument is not in the Unlicense's text — it had to be made on this list. §4.4 states it."*
  **「本文に書いてあること」が価値なので、本文外へ出すと主張が消える。**

**つまりレビューの処方は、我々の非重複性の根拠を削る。** **移さない。**

> **2026-12-25 訂正（issue 20410）**: 結論 2 のうち §6.5 の行は、いまは成り立たない。提出の材料 `ACD-1.0.submission.md` §B.0 の 4 は §6 を独自性の根拠にしないと書く。§6.5 の経験の言明も 1.4 で別の文に替わった。1.5 と 1.6 は §6.5 に当たる条を持たない。1.4 に残る理由の文の一覧は `ACD-1.0.objection-map-reasoning.md` の O8 に在る。

**結論 3: レビューが名指しした危険は、既に別の条項が封じている。**
指摘の中身は「説明文が operative term と一体化し、義務を生む」だが、
**§10.1 は *"This Dedication imposes no condition, obligation, restriction, or requirement upon You
in respect of the Work"* と述べる** ——**説明文が義務を生む経路が構造的に無い。**
残る危険は**義務ではなく射程の解釈**（§8.4 の説明が許諾を広げ/狭めて読まれる）で、
**そこは §15.1 が「広い方が勝つ」と決めている**（B7 の欄を参照）。
**レビューは §10.1 と §15.1 をこの論点に接続していない。**

**⚠ 逆側**: **それでも「読む側の負担」は減らない。** 10% は減らせないが、
**B13 への対処は本文の外（入口ページ・提出文の短い形）で行う**という既存の判断は変わらない。
**この測定が変えたのは「移せるか」への答えであって、「読みにくくないか」への答えではない。**

