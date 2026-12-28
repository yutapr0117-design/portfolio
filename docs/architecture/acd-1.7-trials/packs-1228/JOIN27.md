# JOIN27 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-28）／元の zip の sha256: `df5a1c33a4495a7c…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## まず判断する3点

### 1　投稿が要件を満たさないとき、別の適用をどう説明するか

0001のIssue　／　英文修正　／　通知例の試案0007

Dの投稿フォームには特許への言及がない。Pがそこで修正を送り、翌日、同じ修正を本人が有効な通知付きで公開した。Dが三日目にその修正を収録する。

| いつ | 確認するもの | この例での扱い |
|---|---|---|
| 投稿時 | §1.11の事前表示 | 当初の送信だけを根拠にPの特許許諾を説明しない |
| 翌日 | §§10.1–10.2の別の行為 | 通知が何を指すか、本人の権限、実際の提供先を調べる。特許はさらに§2.3を確認 |
| 収録時 | §10.4後半 | 収録のために送られたがContributionでなかったという経緯を、別の適用で消してよいかを問う |

「後日の適用で実質的な対象外が解消した」と「投稿経由の除外を識別する約束が残る」は異なる読みを生む。§10.4の目的句と列挙する対象のどちらを重く読むかを法律家に確認したい。現段階では履歴と独立の適用を併記する。権限の有無を付表だけで決めない。

### 2　同じ行に二つの表示が必要なとき、どちらを失うか

0002の設問　／　0405の試験　／　配布例

架空のPythonファイルのうち、4〜13行は共同寄稿者namiだけが辞退した部分。10〜20行についてはDが自分の複製権を事前にNorthへ委託したと仮定する。両者は別の権利・人の記録。ファイルを1〜14行、10〜24行に分け、重なる5行を両方に入れる。

| 出力 | namiに関する部分 | Northに関する部分 | 両方の印が必要な部分 |
|---|---:|---:|---:|
| unit1.py | 4–13 | 10–14 | 10–13 |
| unit2.py | 1–4 | 1–11 | 1–4 |

一行につき一つの表示に限定すると、延べ8行で一方が失われる。入力行番号を出力1だけに転記した対照では、namiの4行、Northの11行を見落とし、Northについては存在しない6行も指定する。二つの出力に同じ元の行があるので、異なる原文が8行あるという意味ではない。

**推奨する対応**　§10.4では対象素材、該当する人、未識別者の有無を、§2.5(a)では団体、素材、権利のつながりを別々に読める例を置く。この例のJSON、行番号、ハッシュの使用は任意。書式を指定する条文追加の根拠にしない。情報が欠けることと利用許諾の失効を区別する。

[既存PR 16208](https://github.com/yutapr0117-design/portfolio/pull/16208)は同じファイルの別の部分を例示した。過去のPIPE17にはJSONLの分割や未識別者の例もある。ここでは同一の行への重複、同じ内容の異なる版やパス、複数の権利の対応を組み合わせ、元の各行から再構成できるようにした。

### 3　実装で解ける問題は、新しい許諾を必要とするか

0026の対案　／　0028の判断条件　／　証拠の一覧

上記の付表はMIT-0を使う配布にも添えられる。付表の試験合格だけから、独自ライセンスが必要とはいえない。残る候補は、表示を後の配布者に課さず、必要な請求項の明示的な特許許諾と、献呈者自身の約束を同じ配布で必要とする場合。実際にこの条件が揃う案件は確認できていない。

#### 読む順番

- 0004・0011で代理受領と承継人の扱いを確認する。
- 0015・0019で改変と権利の伝達を確認する。0028・0030で需要と不履行の扱いを検討する。
- 65例の一覧から反論を一つ選び、草案を直接読んだ予想と、ツールの期待値を比較する。過去の読みを使わない正式な内部審査とは別の作業である。

## 新しい許諾が必要な場面を絞る

[OSIの審査手続](https://opensource.org/licenses/review-process)と[Open Source Definition](https://opensource.org/osd)を2026年12月27日に参照した。以下の新規1〜8は新規ライセンス審査基準の掲載順。OSDの番号とは独立している。以下はAIの仮説であり、審査側の判断を表さない。

### 共通する仮説

販売者が共同開発のソフトウェアを改変し、単体でも製品に同梱しても販売する。再配布者には表示の引継ぎを求めず、特定の組合せについて権限のある側から特許の明示的許諾を得たい。寄稿受付の担当者は、ある人だけが辞退した箇所と、自分が以前から権利を委託していた箇所を区別して伝えたい。すべてを同じ販売行為で比較する。

| 先に検討する選択肢 | 満たし得る点 | この一件で確かめる差 |
|---|---|---|
| [Apache-2.0](https://opensource.org/license/apache-2.0) §§1, 3–5 | 寄稿処理と特許の許諾がある | 寄稿の収録、必要な侵害、特許訴訟での終了、通知の扱い。表示を維持できれば候補に残す |
| [UPL-1.0](https://opensource.org/license/upl-1.0) | 指定した大きな著作物を含めた特許条項がある | LARGER_WORKS.TXT等による指定の可否、権利の範囲、表示保持の可否 |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | 追加時の特定の組合せと明示の特許許諾を比較できる | 追加時に必要な侵害が生じるか。ソースとバイナリの条件を満たせるか |
| [MIT-0](https://opensource.org/license/mit-0) | 表示の引継ぎを条件にせずソフトウェアを広く扱える | 任意の表と組み合わせれば十分か。特許許諾を明記する必要の有無 |
| [0BSD](https://opensource.org/license/0bsd) | 目的・有償無償を問わず広い利用ができる | 運用方針の公開で足りるか。機械学習を名指すことだけで差としない |

**ACDに不利な点**　§2.3にも支配と行為の関連性の要件がある。投稿前の通知がなければ投稿だけで特許を得たとはいえない。§2.5(a)で管理団体の権利を消せるとは限らず、§10.4の記録も権利の保有を保証しない。別のライセンスで足りる場合、またはACDでも必要な許諾に届かない場合、その実例による新設の主張を見送る。

### 申請前に残る証拠

| 項目 | 現状 | 審査資料へ移す条件 |
|---|---|---|
| 一件の実需 | 未確認 | 公開可能な案件、対象版、必要な行為、同じ要件で退けた代替案、担当者による確認 |
| 権利と特許 | 仮定 | 権限と時点、対象請求項、組合せ、特許許諾と不行使約束の違いを専門家が確認 |
| 実装の可否 | 模擬データのみ | 実務者が自分の配布工程、版、欠落例、手作業での代替と負担を記録 |
| 法的な検討 | 草案冒頭に法律家の審査なしとの記載 | AIによる起草、実際の審査者と範囲、未審査事項を正直に開示 |
| 提出者・版 | 1.7は未提出 | 自然人の提出者、管理者、連絡先、使用例の有無、独自名・版と既存識別子の有無を確認。短い識別子の記載をSPDX登録の証明にしない |
| 本文と説明 | ここでは分離 | 選択した版の完全なプレーンテキストと説明資料を分け、OSD全体と特に3・5・6・9の各適合表明を責任者が確認。審査中に改訂するなら取下げと再提出の手続を確認 |

### 反証を先に書くための記入欄

案件・版＿＿　必要な行為＿＿　配布する人＿＿　単なる受領者＿＿　対象となる権利と権限の根拠＿＿

既存許諾で実際に試したこと＿＿　それでも残った不都合＿＿　同じ条件でACDにも残る制約＿＿

当事者による確認日と公開可否＿＿　反対意見＿＿　判断と理由＿＿

### 新規基準と組番号

| 番号 | 調べること | 代表案 |
|---|---|---|
| 1 | 誰が適用しても同じ仕組みが使えるか | 0012、0029 |
| 2 | 許諾者だけに有利な構造がないか | 0029、0030 |
| 3 | 複数の読みで実際の結論が変わるか | 0001、0004、0011 |
| 4 | 英文の主語、列挙、例示が明瞭か | 0007〜0012 |
| 5 | 適用の仕方が異なってもOSDに合うか | 0013〜0022、0033〜0224 |
| 6 | いま実際に履行できるか | 0002、0032、0225〜2080 |
| 7 | 既存の許諾で埋まらない必要があるか | 0023〜0028 |
| 8 | 本文だけで完結しているか | 0031 |

[1.7草案](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt)を照合の基準とする。必要性と審査の見込みを混同しない。比較は5種に限定し、既存の全ライセンスを網羅したとは扱わない。

## 先に検討する32組

### JOIN27-0001　通知を見せなかった投稿と、本人による別の適用を分ける

既知の限界の第2節25項は、通知を見せなかった投稿を説明する末尾で、識別対象を未献呈の素材と要約する。同じ投稿者が後で自ら同じ部分に適用した場合、投稿経路の記録と最終的な権利状態を取り違え得る。

説明の置換案

> The repository notice alone cannot tell a reader which submissions followed this route. Section 10.4 names material sent for inclusion that fails the Contribution test. Check that history separately from any independent application under Section 10.2. A separate application may supply rights. The text does not expressly say that it cancels the identification undertaking.

版を示す文脈を残す。先行PRが同じ箇所を変更していれば再照合する。

**検討条件**　同じ修正を、投稿時に特許の通知なし、翌日に本人が有効な通知付きで公開、翌々日にDが収録の順で読む。投稿だけからの許諾は導かず、別経路を調べる。識別約束の消滅も断定しない。

1.7草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121) [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62)

[変更箇所 L125](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L125)　[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L550)　[旧§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0002　一つの出力行に二つの記録を残す実務者向け設問

実務者向けQ5の行の並べ替えだけでは、一つの位置に除外者と権利の委託先が同時に現れる場合の情報落ちを測れない。既存の二行の例を残して問う。

追記案

> **Separate trial for the ACD-1.7 draft (§§1.11, 2.5(a), 10.4).** One submitted range is excluded for one of two people. For an overlapping range, the including Dedicator previously entrusted a distinct right to a collecting society. After splitting the file, show the affected submission identifier and whether anyone remains unidentified. Separately show the society, material and right. Which entries vanish if your tool stores just one label per line? Repeat with a plain-text table. These formats are examples. The exercise asks nothing of a mirror merely passing on the release.

版を示す文脈を残す。先行PRが同じ箇所を変更していれば再照合する。

**検討条件**　出力が重なる一行で二記録を回収できるかを問う。片方の欠落を他方で補わず、紙の表でも対象を復元できる余地を残す。実務者の回答欄は未記入にする。

1.7草案　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121)

[変更箇所 L109](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L109)　[実務者向けQ5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L106-L113)　[1.7-23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245-L251)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0003　採用手順に提出全体の除外と一部の人の留保の対照を置く

採用手順のファイル別表示をそのまま使うと、同じ行を書いた二人のうち一人の留保がファイル全体に波及し得る。1.4の手順の隣に版を明示した説明を置く。

追記案

> **Reading the 1.7 draft only (§§1.11 and 10.4).** For an otherwise qualifying joint submission, distinguish a timely discussion-only mark on the material from one person's timely refusal on that person's own behalf. The former excludes the submission. In the latter case record the affected part, the person by a submission identifier where available, and whether anyone affected remains unidentified. Do not publish a private identity to fill a gap. The undertaking falls on the Dedicator who includes the material or causes its inclusion. A downstream copy alone creates no such task.

版を示す文脈を残す。先行PRが同じ箇所を変更していれば再照合する。

**検討条件**　両名とも提出を授権し、片方のみ本人分を適時に辞退した例を、討議専用の印がある例と比較。いずれも別途の利用権があるとは推定しない。

1.7草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)

[変更箇所 L204](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ADOPTING.md#L204)　[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L550)　[旧§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0004　守秘を負わない受領者が提出者の代理で受け取る場合を明記

逐条表§10.2の括弧は守秘義務の有無だけに触れる。公開前に本人のために代理受領した一人がいれば時点が早まる、という誤読が生じる。

説明の置換案

> 必要な通知を添えて、守秘義務を負わず、かつ適用者のために受け取るのでもない1人に渡す場合を含む

版を示す文脈を残す。先行PRが同じ箇所を変更していれば再照合する。

**検討条件**　守秘下の寄稿を含む版を、本人のために受け取る倉庫業者、その後独立の購入者の順に通知付きで交付。先の交付だけで狭い通知の期限を切らない。§10.4の個人の辞退期限とは別に確認する。

1.7草案　[§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62)

[変更箇所 L54](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L54)　[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0005　管理団体の識別と、団体に逆らう必要がない期間を分ける

逐条表の§2.5から1.6の表へ移る前に、管理団体との関係を維持できる条件と、何を識別するかを分けて確認したい。

説明の置換案

> 1.6と同じ。§2.5(a)では、適用前の譲渡・委託を引き揚げたり団体に対抗したりする必要がない期間と、適用時又は収録時の団体・素材・権利の識別を分ける。献呈者による直接徴収の放棄は可能な限度

版を示す文脈を残す。先行PRが同じ箇所を変更していれば再照合する。

**検討条件**　同じ素材で、従前の条件のままの委託と本人が変更に同意した委託を並べる。前者の例外を後者へ自動延長せず、団体の権利が消えるとも書かない。

1.7草案　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§1.12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L137) [§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397)

[変更箇所 L29](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L29)　[実務者向けQ5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L106-L113)　[1.7-23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245-L251)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0006　誰が識別するかを§10.4の逐条表だけで確かめる

外部の編集者に収録を指示する献呈者と、出来上がった版を運ぶだけの人を区別する短い案内が必要。提出の名義と収録者の名義も異なり得る。

説明の置換案

> 1.6と同じ。該当する素材を収録し、又は収録させた献呈者がその素材を識別する。一部の人だけが対象ならその人と未識別者の有無も示す。提出時の仮名等を使え、本人が公にしていない身元の公表は不要

版を示す文脈を残す。先行PRが同じ箇所を変更していれば再照合する。

**検討条件**　編集を外注したD、実際に編集したE、単に複製を転送したMの三者を分ける。Dの約束をMへ移さず、E自身の適用があれば独立に読む。

1.7草案　[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121) [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)

[変更箇所 L56](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CLAUSE-REFERENCE-DRAFT.md#L56)　[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L550)　[旧§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0007　適用通知の例からすべての投稿が自動で対象になる読みを除く

§10.1の通知例だけが切り出されると、討議専用や個別の留保がある提出まで無条件に特許を許諾したと受け取られ得る。

検討用の条文案を別紙に置く。採否は未決。

> Material submitted for inclusion in this work is dedicated under ACD-1.7, including its patent licence, subject to the definition of Contribution in Section 1.11 and the exclusions and rules in Section 10.4.

**検討条件**　現行例の提出に関する一文を置換して比較。提出前に見せるという要件も残す。留保のない投稿で§1.11が求める明示性を失うなら見送る。

1.7草案　[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531) [§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180)

[通知例の説明](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L487-L498)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0008　一部留保の効果を人別に二文で明示する

特許だけを留保したHと、留保のない共同提出者Sを一つのチェック欄で処理すると、Sの権利まで除外しやすい。

検討用の条文案を別紙に置く。採否は未決。

> A statement under this Section withholding any part of the Dedication withholds the entire Dedication for each person on whose behalf the statement is made. It leaves each other person's application of the Dedication unaffected.

**検討条件**　§10.4の二文目と交換し、S自身の留保、SがHだけの代理としてした留保、両者の留保を比較。「under this Section」が適時・記録場所の要件を弱める読みなら見送る。

1.7草案　[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121) [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549)

[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L550)　[旧§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0009　一部の人の識別と、未識別者の有無を二段に分ける

未識別者の有無を全員除外の場合まで必須とする読みと、仮名が一つあれば十分とする読みを切り分けたい。

検討用の条文案を別紙に置く。採否は未決。

> That Dedicator will identify the material. Where the exclusion applies only to some persons, that Dedicator will also identify those persons and state whether any of them remains unidentified. The information must accompany the Work in a form from which a person or an automated system can determine what this Dedication does not cover.

**検討条件**　§10.4の特定対象を列挙する長文の主語・発生条件を保ち、述部から再構成する部品。後続の非公開の身元の保護を残す。全員除外で人別列挙を強いるなら不採用。

1.7草案　[§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)

[1.7-63](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L544-L550)　[旧§2.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L168-L182)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0010　権利と管理団体を多対多の対応として読めるようにする

二団体と二権利を別々に列挙すると、同じ素材についてどちらへ何を委託したかを読み取れない。

検討用の条文案を別紙に置く。採否は未決。

> For each right so assigned or entrusted, the Dedicator will identify the organisation, the material and that right together, when applying this Dedication to the material or including it in the Work, in a form accompanying the Work from which a person or an automated system can determine their correspondence.

**検討条件**　§2.5(a)末文の試案。Northへの複製権とSouthへの頒布権を一つの文章でも判別できること。権利一つにつき一ファイルを要求する読みや識別範囲の拡大が生じるなら棄却。

1.7草案　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§1.12](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L137) [§6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397)

[実務者向けQ5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L106-L113)　[1.7-23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245-L251)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0011　§4.1の例外を三つの独立した文法単位にする

§7.2が拘束する範囲という句が、献呈者という資格だけを限定するのか独立の例外なのかで、譲受人の読みが分かれる。既知の限界第2節16項の問題を扱う。

検討用の条文案を別紙に置く。採否は未決。

> This Dedication imposes no condition, obligation or restriction upon You in respect of Covered Material except (a) in Your capacity as a Dedicator, (b) to the extent Section 7.2 binds You, or (c) as stated in Section 8.

**検討条件**　§4.1冒頭の置換案。通常の受領者、献呈者、権利を譲り受けただけの人を分ける。独立説を選ぶ実質変更になり得る。§8から新しい利用制限を導くなら採らない。

1.7草案　[§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294) [§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433) [§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62) [§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491)

[既知の限界 2.16](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L109)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0012　例示する通知で、権利未保有時の特許の説明を限定する

適用者が支配する請求項がない場合にも、例示の短文が利用者の全製品に特許許諾が届くと読まれ得る。

検討用の条文案を別紙に置く。採否は未決。

> The patent licence covers only claims and acts within Section 2.3. Section 2.5(b) sets out a separate promise concerning patent claims.

**検討条件**　§10.1の特許許諾の一文を差し替える比較案。支配する請求項ゼロの例と、保有するが自由に許諾できない例で、約束の可能性を別欄に残す。§1.11の通知に必要な提出時の特許説明は削らない。

1.7草案　[§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531) [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180) [§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90) [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)

[通知例の説明](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L487-L498)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0013　価格表で販売代金と再販売の許諾料を分ける

Dが配布するSDKを含む有償セットの代金と、再販売一件ごとにDに支払う許諾料を同列に記載してよいか。

内部検討用の英文を追加する。

> Separate the agreed price of a copy supplied by D from a charge D demands for permission to resell. The former can fall within §5.4(c). The latter cannot use that exception. Check any collecting society's independent claim separately.

**検討条件**　第三者が無償で配る場合も比べ、再販売の対価がACD上の義務に見えたら§5.1を再照合。第三者の権利を許諾済みと扱わない。

1.7草案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165) [§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207) [§5.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L327) [§5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0014　ビルド後の位置記録と編集用ソースの入手を分ける

配布物に除外一覧があっても、利用者はその一覧からプログラムを直せない。ソースを入手できることの根拠を別に示せるか。

内部検討用の英文を追加する。

> Record the preferred form for editing, how recipients obtain it and the cost. Section 2.2 permits distribution of source and object code. A location table alone supplies neither the source nor evidence of its availability.

**検討条件**　生成結果だけの配布と、編集用ソースとビルド手順も得られる配布を区別する。ACDが全配布者へソース公開を命じるとの説明は使わない。

1.7草案　[§1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102) [§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L480)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0015　共同改変の自分の部分を同じ条件で渡せるか

上流の表示を残して自作の修正を加えた人は、自分の修正に同じ版を選んだことになるか。別の投稿者の除外部分もある。

内部検討用の英文を追加する。

> Show the option to distribute a modification under the same terms. Check the upstream grant, the modifier's application to the new part, and authority over any excluded portion separately. Retaining an upstream notice alone does not establish the modifier's choice.

**検討条件**　自身の通知を添える場合と上流表示を残しただけの場合を比較。別条件の選択肢も残す。対象外の部分に独立の許諾がなければ全体については保留する。

1.7草案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314) [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0016　改変ソースの配布と虚偽の推薦表示を切り分ける

改変版の実行物を原作者公認と偽る場合の扱いが、改変ソースの配布を差分形式に限定する条件と混ざっていないか。

内部検討用の英文を追加する。

> Compare a full modified source release and the executable built from it. The false-endorsement boundary in §6.3 concerns specified promises and consent. It does not prescribe patch-only distribution.

**検討条件**　虚偽の推薦を付けた場合と出所を正しく書いた場合で§6.3だけを動かし、§2.2の改変・配布権を消さない。商標許諾も推定しない。

1.7草案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§6.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L405) [§6.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L410)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0017　仮名の受領者と提出者に同じ本人確認を求めない

仮名しか使わない人が修正を受け取る場合と、共同投稿でその人だけが辞退する場合に、識別の約束を誰が負うか。

内部検討用の英文を追加する。

> Keep ordinary receipt independent of identity disclosure. Where exclusion is personal, test whether the including Dedicator can use the submission alias and report any unresolved identities without publishing private names.

**検討条件**　実名・仮名・識別情報なしで受領者の許諾に差を作らない。同名の提出者は既存の公開識別子で区別できなければ未解決と記録。

1.7草案　[§1.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L70) [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0018　商用の再利用を拒む表示が出た場面を二つに分ける

Dが適用通知に商用禁止を付けた場合と、投稿者が提出時に商用利用を明示的に留保した場合で、同じ文言が違う役割を持つ。

内部検討用の英文を追加する。

> Test an added restriction in an application notice separately from a timely withholding statement in a Contribution. The latter may withhold that person's entire dedication. Do not advertise a field-limited ACD grant.

**検討条件**　独立の狭い別条件通知がない前提で、通常通知と寄稿時の明示的留保の二経路を照合。商用だけが欠けるACDという第三の結論を作らない。

1.7草案　[§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L276) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0019　複製から付表が落ちても直接の許諾の説明を保つ

ミラーから受け取る人に、消えた記録の再生成や署名を許諾の前提として求めてしまわないか。

内部検討用の英文を追加する。

> Test the direct grant even when an intermediary lost the index. Treat missing evidence about a part as a reason to investigate its provenance. The draft does not make recovery of this index a condition of the grant.

**検討条件**　Dが有効に適用したと確認済みの部分と、出所不明の別部分を分ける。§7.4の受益者の範囲や法律上の成立要件も直接許諾と混同しない。

1.7草案　[§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207) [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0020　ライブラリだけを取り出して元製品への依存を調べる

専用パッケージから関数を取り出すと元の表示位置が消える。その座標がなければ権利が失われるという読みが生じないか。

内部検討用の英文を追加する。

> Extract a separable copy of the Work from D's larger product. Check that relocating it does not condition its grant on the original package. Test any independent right in the surrounding material separately.

**検討条件**　元の製品、取り出した部分、移動後の製品を順に比較。独立した第三者コードまで自由化したという回答も退ける。

1.7草案　[§1.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L58) [§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207) [§5.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L372) [§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0021　無関係な同梱ソフトへの表示義務の広がりを点検する

Dが投稿を収録したプログラムと別の会社の製品を同じ媒体に入れる。後者の会社にも投稿者の一覧を作らせる根拠があるか。

内部検討用の英文を追加する。

> Compare a patch sent for inclusion with unrelated software merely shipped on the same medium. Identify the including Dedicator and the relevant submission before considering §10.4. Test the companion software on its own terms.

**検討条件**　別会社の同梱だけを理由とした義務が残らないこと。Dの通知が同梱物を指す場合は適用範囲とDの権限を先に分けて調べる。

1.7草案　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62) [§4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314) [§5.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L382) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0022　端末のない投稿経路と手書きの付表を検討する

ウェブフォームを経由しない提出でも、投稿前の 通知と識別の機能を果たせるか。専用ローダーの成功と混同していないか。

内部検討用の英文を追加する。

> Repeat the exercise by mail with the prior notice at the submission point and a plain table identifying parts, persons and managed rights. Log what a person and a program can each recover. Record doubts about what counts as shown.

**検討条件**　ブラウザと紙の双方で、通知を示した時点と判別可能な事実を記録する。メールにリンクがあっただけで示したと断定しない。

1.7草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121) [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0023　Apache-2.0で足りる寄稿受付を先に検討する

仮説は、共同開発のライブラリを修正して販売し、通常の寄稿に由来する特許を明示的に扱いたいというもの。共同作業だけでACDの必要性が生じるか。

内部検討用の英文を追加する。

> Apache-2.0 §§1, 3–5 already address contributions, specified patent claims and redistribution. Compare intentional submission, incorporation, litigation and delivery of notices in one actual release.

**検討条件**　同梱表示や特許訴訟時の条項を受け入れられ、必要な請求項にも届けばApacheを優先。ACDで通知を見せなかった投稿も権利取得の根拠にしない。

1.7草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121) [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[OSI掲載の比較本文](https://opensource.org/license/apache-2.0)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0024　UPLの指定した大きな著作物で足りるか試す

同じライブラリを特定の製品と組み合わせる。相手をあらかじめ特定できる場合にもACDの組合せ規定が必要か。

内部検討用の英文を追加する。

> For UPL-1.0, check the contributed Software, the Larger Works identified through the specified file, the licensor's patent rights and the notice condition. Compare the same combination under §2.3(a), including the contribution-only limit.

**検討条件**　相手を列挙でき、表示を運べ、必要な許諾が得られればUPLで足りる。ACDでも設計・文書・合理的予期や支配の不足があれば除外する。

1.7草案　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90) [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)

[OSI掲載の比較本文](https://opensource.org/license/upl-1.0)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0025　BSD+Patentの追加時の組合せを対照にする

提出から採用までに結合先が更新されたライブラリで、実際に必要な組合せがどの時点に存在したかを比べる。

内部検討用の英文を追加する。

> Under BSD-2-Clause-Patent examine necessary infringement by the contribution or its specified combination at addition. For the draft, identify first inclusion, any separate dedication and the §2.3(a) nexus. Record notice costs in both distribution forms.

**検討条件**　提出時、初収録時、製品更新時の三つの版を固定する。追加時の相手で足り、条件も履行できれば、用語の違いだけから新設の必要性を主張しない。

1.7草案　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90) [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180) [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216)

[OSI掲載の比較本文](https://opensource.org/license/bsd-2-clause-patent)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0026　MIT-0に任意の来歴表を添える対案と競わせる

ライブラリの再配布時に表示を残す必要がないことと、来歴を確認できることだけなら、別の許諾と任意の表で足りる可能性がある。

内部検討用の英文を追加する。

> MIT-0 provides broad permission without a notice-retention condition. Try the same voluntary inventory under MIT-0. Identify a concrete need for an express patent grant or an enforceable undertaking before relying on a difference.

**検討条件**　権利の所在を調べるだけなら付表を再利用する。明示の特許条項がないことから特許上の許可が一切ないとの結論には進まない。

1.7草案　[§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180) [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[OSI掲載の比較本文](https://opensource.org/license/mit-0)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0027　0BSDと短い公開方針で目的を満たせるか比べる

目的を問わず無償でも有償でも配れることが要望の中心なら、機械学習を名指す文言が本当に必要か。

内部検討用の英文を追加する。

> Check the same commercial redistribution under 0BSD and a voluntary publication policy. Distinguish general freedom of use from an express patent grant and a promise concerning reservations. A policy can describe behaviour without supplying either right.

**検討条件**　第三者の実例で、契約上の約束又は特定の特許許諾が必要だと示せなければ既存案を優先。0BSDで機械学習が禁じられているとの主張を置かない。

1.7草案　[§2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165) [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180) [§3.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L276) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)

[OSI掲載の比較本文](https://opensource.org/license/0bsd)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0028　実在する一件で新しいライセンスの必要性を反証できるようにする

同じ案件で成立しない要望を別々の事例から集めると、既存許諾を退ける理由がない。配布工程の工夫だけで解決できる部分もある。

内部検討用の英文を追加する。

> Use one release and one downstream act. Record the public project, responsible party, relevant patent claim if any, rights chain, delivery constraints, competing licences tried, and the reason each failed. State which limitation in ACD would also defeat this use.

**検討条件**　現時点の実在案件は未確認。実際の採用意思と公開可否を確認し、同じ行為で代替案が通るかACD側が失敗したら必要性の主張を撤回する。様式はreview/EVIDENCE.mdに置く。

1.7草案　[§1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90) [§2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180) [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0029　識別の負担がライセンサーを優遇するか役割を交換して読む

Dが元の配布者であり、別の箇所では単なる受領者でもある。同じ人が役割を入れ替えたときも適用結果を説明できるか。

内部検討用の英文を追加する。

> Swap a company and an individual while holding authority and conduct fixed. Then exchange the roles of the including Dedicator and a passive mirror. Track the §8.2 protection separately from rights over the Work.

**検討条件**　個人と組織を替えただけで結果を変えない。献呈者に寄る免責や、承継だけの人に及び得る拘束は反対材料として記録し、構造的優遇への回答を保留できるようにする。

1.7草案　[§1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62) [§2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207) [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294) [§7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433) [§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0030　識別の不履行に対する命令と損害を分ける

識別漏れが判明した場合に、許諾が失効する、又は損害の全額が当然に支払われると説明してよいか。

内部検討用の英文を追加する。

> Compare a bare omission with an affirmative assertion of rights. Test reliance under §7.4, the wording of §8.2(c) and the final sentence on orders to perform separately. Record any mandatory rule and leave the actual remedy open.

**検討条件**　§2.5(a)の記載漏れ、§10.4の記載漏れ、権利行使を伴う違反の三つを法律家へ提示する。履行命令の制限がないことを、命令取得の保証と書かない。

1.7草案　[§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294) [§7.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L458) [§8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584)

[責任制限の比較](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L456-L472)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0031　提出用本文と実証資料の混入を防ぐ

実証用の付表やプログラムがないとライセンスを適用できないと読める提出では、本文の完結性と技術中立性を説明できない。

内部検討用の英文を追加する。

> Identify the precise version under review. Keep the complete English licence in plain text separate from examples, test code and nonbinding commentary. Record the human submitter, steward, contacts, use, identifiers, review history and specific OSD affirmations before any submission.

**検討条件**　版の選定・人の確認・AI起草の明示・実際の法律家審査の有無・OSD全項特に3、5、6、9を個別に確認。提出済み文面を途中で差し替えない。今回の草案もツールも提出しない。

1.7草案　[§1.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L56) [§10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531) [§10.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L614) [§10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636)

[1.7草案の位置づけ](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L1-L23)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)

### JOIN27-0032　二種類の識別記録と提出者別の読みを再現する

記録を失う場合だけでなく、記載順だけが変わる場合や、同じ位置に複数の権利がある場合も同じ条件で追試したい。

Run the local fixtures with an interval implementation and a separate line-by-line reference. Check damaged and reordered records independently. Treat the role table as an explicit reading assumption. No tool output establishes permission or legal compliance.

標準ライブラリだけで動く検証器を追加。ZIPでは `python3 -I lab/runner.py` を使う。リポジトリへ単独で取り込む場合は少なくとも一つのケースを併用する。

**検討条件**　一件を出力して元の行と照合する。全件実行では区間法の結果と行別参照の一致、記録の損傷と順序変更の区別、役割別の期待表との一致を確認。ケースデータは個別に追加する。

1.7草案　[§1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121) [§2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216) [§10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584) [§4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300)

[実務者向けQ5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L106-L113)　[1.7-23](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L245-L251)　／　[OSD](https://opensource.org/osd)　[審査基準](https://opensource.org/licenses/review-process)
