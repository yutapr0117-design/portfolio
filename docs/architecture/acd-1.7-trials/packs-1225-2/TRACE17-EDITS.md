# TRACE17 の手書きの冊 —— 最初の 5 件・検査と行き先の直し 15・条文の案 6（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-25）／元の zip の sha256: `40fddb8b9aeab6c1…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。土台は変更の一覧の PR 21503 の木（5,251 語・63 項）。

## 最初の確認に使う5件

### 1　13件から14件に変わった検査結果

最初のPR案 には既存の検査を直す差分がある。実行したのは個別スクリプト。#21500 の時点では一覧に6件と対応表に7件、#21503 では新たに1.7-61に範囲を示す語が加わり、一覧7件と対応表7件になった。自己テストだけではいずれも発見できなかった。手順と限界

### 2　旧1.5-18からどこへ進むか

提案0003 は、条を丸ごと削除した箇所と、条は残るが語を省いた箇所への二つの参照を提案する。0095 は編集前の実在の対応が基準。提案後に対応表が変われば再点検の対象になる。

### 3　合併で元から持っていた特許

統合の例0528 では、旧1.5-3と旧1.6-60が新1.7-47に集まる。両者の説明が過去に別の方向を指した理由を、1.4 §2.8、§8.1と草案§1.3、§7.2(a)で検討する。会社AがBに吸収されるとき、Bの従来の特許とAから移った権利を別々に書く。存続会社を入れ替え、本人が別途適用した場合も確認する。1188 では、同じ§7.2の別項を選んだときの取り違えを試す。

### 4　既存の選択肢で間に合うか

比較の進め方 と TRACE17-0087 を使う。新しい許諾が必要という仮説を退ける材料も残す。個別案件を立証できなければ、新設理由は未確認のままにする。

### 5　その場で実行できるか

TRACE17-0086 で仮名の寄与、管理団体に預けた素材、登録に必要な署名を一つの配布例で扱う。TRACE17-0072 でソースの入手経路を具体的に確認する。TRACE17-0082 では単なる再配布者がどこまで保護されるかを別に読む。

### 提出前に残る判断

OSIの手続 では、新規ライセンスの提出者は自然人。実際の提出者と管理者の連絡先、採用実績、法的レビュー歴、既存識別子の有無、単独のプレーンテキスト、名称と版を人が確認する。OSD全体と特に3・5・6・9の説明は裏付けを取ってから確定する。審査中に文章を変える場合は元の版を取り下げて改訂版を再提出する手順を確認する。この資料では送信も適合宣言もしていない。

### TRACE17-0001　変更一覧の左右の版を分け、対応表の記法を正しく読む

#### 論点

チェック用の小例10件に合格する一方、基準コミットの63項を直接渡すと7件、旧133項の対応を渡すと7件の診断が出る。角括弧の内外、範囲を指す narrower、自版のファイル名、末表の記法が原因。単独コマンドで再現したもので、CI全体の失敗を示さない。

#### 変更案

角括弧内だけを比較元の条として数える。方向を表さない二つの語法と自版の既知の限界へのパスを限定的に区別する。=条、#removed、#words、理由付きの除外を認め、未知の参照、重複、壊れた番号を検出する。

#### 採否の基準

既存の自己検査10件を維持し、実資料の二コマンドで診断0件、誤りを含む24例で検出24件。文脈の例外は限定列挙で、新しい言い回しの見落としは別に読んで確認する。

#### 根拠

実装 ・ 説明 ・ 新一覧 1.7-33 ・ 新一覧 1.7-47 ・ 新一覧 1.7-60 ・ 新一覧 1.7-61 ・ 新一覧 same ・ 対応表 1.5-18

### TRACE17-0002　番号が実在する別項への誤対応も履歴と比較できるようにする

#### 論点

出所と行き先の番号が双方とも実在しても、同じ条に別の方向を示す項があれば取り違えが残る。1.7-47と48はどちらも§7.2を扱う。

#### 変更案

対応表・旧一覧・新一覧・条文を読み取る照合ツールと、検査スクリプトの回帰試験を追加する。個別の試験には --case を使用する。

#### 採否の基準

基準版では指定の試験に合格し、該当する参照が変わったときは REVIEW として再読を促す。意図した編集の良否は決めない。

#### 根拠

対応表 1.5-3 ・ 新一覧 1.7-47 ・ 新一覧 1.7-48

### TRACE17-0003　旧1.5-18から条全体の削除と一部の語の削除を両方たどる

#### 論点

旧1.5-18は前文・旧§6.5、8.3、9.4のほか、旧§12.3、9.2、16.3の文にも触れる。現行の #removed だけを開くと後者の説明に届かない。

#### 変更案

1.5-18の行き先に #words を追加する。元の #removed は保ち、条が残る場合に省かれた文の記録へも進めるようにする。

変更候補　`1.5-18 → #removed,#words`。旧一覧と凍結された付録は変更しない。

#### 採否の基準

前文と3条を Removed で、目的・権利がない場合・特定プロジェクトの3件を Words で確認する。二種類を併記できる読取側を先に点検する。

#### 根拠

旧一覧 1.5-18 ・ 対応表 1.5-18 ・ 新一覧 removed ・ 新一覧 words

### TRACE17-0004　1.7-19　追加特徴を§8.1へ送る根拠を補う

#### 論点

組合せの一般則は旧§8.1だが、後付けの特徴をそこへ送る文は旧§8.4にある。

#### 変更案

1.7-19 の見出しの比較元を `[ACD-1.4 Section 8.1]` から `[ACD-1.4 Section 8.1, 8.4]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §8.4　The Dedicator further grants You a licence on the terms of Section 8.1 to put the Work to Computational Use and to make, have made, use, offer, sell, lend, lease, import, export, keep, possess, and otherwise practise or transfer any…

#### 採否の基準

モデルに独立の機能を加えた場合、改変部分の扱いと出力の因果条件が別々に読める。1.7-18の限定と併読し、併用すれば自動的に許諾されるという説明を採らない。

#### 根拠

新一覧 1.7-19 ・ 草案 §2.3 ・ 1.4 §8.4

### TRACE17-0005　1.7-22　モデルに対する旧版の扱いを見出しでも追えるようにする

#### 論点

旧§6.4を本文で明示しているが、角括弧から直接たどれない。

#### 変更案

1.7-22 の見出しの比較元を `[ACD-1.4 Section 5.1, 5.2, 7.1, 8.6, 12.2]` から `[ACD-1.4 Section 5.1, 5.2, 6.4, 7.1, 8.6, 12.2]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §6.4　To the fullest extent the law permits, no enforceable claim arises against You, under this Dedication or under any Covered Right of the Dedicator, in respect of a model, parameter set, weight, embedding, output, or other data, in each…

#### 採否の基準

モデルだけを取得した人への請求について、不行使約束と請求が発生しない旨の記述を比較できる。旧§5.1の作品一般に関する約束まで否定しない。

#### 根拠

新一覧 1.7-22 ・ 草案 §2.5 ・ 1.4 §6.4

### TRACE17-0006　1.7-43　消えた限定句を実際に置いていた旧条へ戻す

#### 論点

旧§2.7の範囲と、旧§11.4の末尾にある限定句の所在は異なる。

#### 変更案

1.7-43 の見出しの比較元を `[ACD-1.4 Section 2.7]` から `[ACD-1.4 Section 2.7, 11.4]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §11.4　This Dedication, in respect of the Work, reaches Covered Rights, the patent claims Section 8 reaches, and Moral Rights to the extent stated in Section 12. It reaches nothing else, save that the covenants in Section 5 are promises…

#### 採否の基準

限定句の削除と、供給行為による黙示の許諾を別の差として検討できる。旧§2.7だけにその文言があるという整理は避ける。

#### 根拠

新一覧 1.7-43 ・ 草案 §6.1 ・ 1.4 §11.4

### TRACE17-0007　1.7-58　通知例と識別子だけで足りる根拠を別に示す

#### 論点

旧§16.1は様式を示し、番号のみの十分性は旧§16.2が示す。

#### 変更案

1.7-58 の見出しの比較元を `[ACD-1.4 Section 16.1]` から `[ACD-1.4 Section 16.1, 16.2]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §16.2　Where material to which a Dedicator has applied this Dedication is accompanied by the identifier "ACD-1.4", by an "SPDX-License-Identifier: ACD-1.4" or "LicenseRef-ACD-1.4" tag, or by a reference to this Dedication by name and…

#### 採否の基準

例文を使わず識別子だけを付した配布と、投稿時の特許告知を比べられる。通知の体裁だけで代理権や外部への提供まで証明したことにしない。

#### 根拠

新一覧 1.7-58 ・ 草案 §10.1 ・ 1.4 §16.2

### TRACE17-0008　1.7-20　承諾不要の比較元を直接示す

#### 論点

旧§4.6は承諾について§2.3を参照する。直接取得と承諾不要の出所を分けたい。

#### 変更案

1.7-20 の見出しの比較元を `[ACD-1.4 Section 4.1, 4.6, 8.1]` から `[ACD-1.4 Section 2.3, 4.1, 4.6, 8.1]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §2.3　This Dedication takes effect without any act of acceptance by You. To hold a permission granted here, You need not know of this Dedication, sign, register, notify, request, or agree to anything, and nothing You do or fail to do can…

#### 採否の基準

先に入手した人と未入手の人で、承諾行為と許諾開始の時点を区別できる。承諾を要する法の下での実効性は別途審査する。

#### 根拠

新一覧 1.7-20 ・ 草案 §2.4 ・ 1.4 §2.3

### TRACE17-0009　1.7-28　例外の説明が参照する承継と責任制限を補う

#### 論点

本文が挙げる旧§2.8と第14節の負担を、旧§10.1だけからは検証できない。

#### 変更案

1.7-28 の見出しの比較元を `[ACD-1.4 Section 10.1]` から `[ACD-1.4 Section 2.8, 10.1, 14.1]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §2.8　This Dedication, in respect of the Work, binds the Dedicator's successors, assigns, heirs, and personal representatives, and any person to whom a Covered Right, or a patent claim that Section 8 reaches, is transferred, to the fullest…

> 1.4 §14.1　EXCEPT FOR ANY LIABILITY FOR WILFUL MISCONDUCT, GROSS NEGLIGENCE, DEATH, OR PERSONAL INJURY, IN EACH CASE WHERE APPLICABLE LAW DOES NOT PERMIT IT TO BE EXCLUDED, WHICH NOTHING IN SECTION 14 LIMITS, AND TO THE FULLEST EXTENT PERMITTED…

#### 採否の基準

利用者が後で権利を取得した例で、旧版にもあった負担と新版が明示した例外を切り分ける。第8節を利用者への積極的な履行義務だと決めつけない。

#### 根拠

新一覧 1.7-28 ・ 草案 §4.1 ・ 1.4 §2.8 ・ 1.4 §14.1

### TRACE17-0010　1.7-47　合併会社の固有特許を問う比較の前提を示す

#### 論点

旧§2.8の承継だけでは、誰が将来の特許を許諾するかを追えない。旧定義と特許許諾の主語も要る。

#### 変更案

1.7-47 の見出しの比較元を `[ACD-1.4 Section 2.8, 5.3]` から `[ACD-1.4 Section 1.4, 2.8, 5.3, 8.1]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §1.4　"Dedicator" means each person or entity applying this Dedication to the Work, to the extent that person or entity holds or may hold Covered Rights, Moral Rights, or patent claims in it. Where the Work has more than one Dedicator, this…

> 1.4 §8.1　The Dedicator grants You a worldwide, royalty-free, non-exclusive, irrevocable, perpetual, sublicensable, and transferable licence to make, have made, use, offer, sell, lend, lease, import, export, keep, possess, and otherwise…

#### 採否の基準

A社が残る合併とB社が残る合併で、譲り受けた権利と各社の独自特許を別に記録する。旧版で固有特許が常に届くという断定はしない。

#### 根拠

新一覧 1.7-47 ・ 草案 §7.2 ・ 1.4 §1.4 ・ 1.4 §8.1

### TRACE17-0011　1.7-15　共有持分の例外と金銭請求を分けて比較する

#### 論点

後半は共有持分の放棄を扱う一方、比較先は報酬を扱う旧§3.2のみ。

#### 変更案

1.7-15 の見出しの比較元を `[ACD-1.4 Section 3.2]` から `[ACD-1.4 Section 3.1, 3.2]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §3.1　The Dedicator irrevocably surrenders, abandons, and relinquishes all Covered Rights in the Work, to the fullest extent permitted by the law of each jurisdiction, and places the Work in the public domain in each jurisdiction that gives…

#### 採否の基準

未参加の共有者に持分が移ると仮定したときの、放棄と許諾の順序を説明できる。持分が移るかは準拠法の問題として残す。

#### 根拠

新一覧 1.7-15 ・ 草案 §2.1 ・ 1.4 §3.1

### TRACE17-0012　1.7-18　所有と支配を分ける旧版の基準を示す

#### 論点

主題の一つは自由に許諾できない請求項であり、旧§8.5が支配の判定基準を述べている。

#### 変更案

1.7-18 の見出しの比較元を `[ACD-1.4 Section 6.1, 8.1, 8.4]` から `[ACD-1.4 Section 6.1, 8.1, 8.4, 8.5]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §8.5　Sections 8.1 to 8.4 are subject to Section 2.7: they reach only patent claims the Dedicator owns or controls, now or in future, and are neither a representation nor a warranty that practising the Work infringes no claim held by…

#### 採否の基準

先に独占許諾した発明について、所有、支配、本人の不行使を別々に扱える。以前の独占先が当然に同じ約束を負うとはしない。

#### 根拠

新一覧 1.7-18 ・ 草案 §2.3 ・ 1.4 §8.5

### TRACE17-0013　1.7-61　提出を授権しない制作者の比較元を示す

#### 論点

旧§2.6では寄与した人を扱う。誰による意図的提出かという先決問題は旧§1.9にある。

#### 変更案

1.7-61 の見出しの比較元を `[ACD-1.4 Section 2.6]` から `[ACD-1.4 Section 1.9, 2.6]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §1.9　"Contribution" means any work of authorship, including any modification, addition, correction, translation, or accompanying material, that a person intentionally submits to the Dedicator or to a repository or forum, in either case…

#### 採否の基準

外注先が制作し発注者が無断で投稿した例で、制作と提出の授権を区別できる。送信権限と基礎となる権利の保有を混同しない。

#### 根拠

新一覧 1.7-61 ・ 草案 §10.4 ・ 1.4 §1.9

### TRACE17-0014　1.7-62　本人に代わる提出と、本人が献呈者になることを分ける

#### 論点

旧§1.9は代理で意図して投稿する場合を既に含む。新しいのは誰が適用するかの明示。

#### 変更案

1.7-62 の見出しの比較元を `[ACD-1.4 Section 2.6]` から `[ACD-1.4 Section 1.9, 2.6]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §1.9　"Contribution" means any work of authorship, including any modification, addition, correction, translation, or accompanying material, that a person intentionally submits to the Dedicator or to a repository or forum, in either case…

#### 採否の基準

雇用主の授権で従業員が送った場合、本人と送信者を別列にして確認できる。旧版が代理提出そのものを排除していたとの説明は見送る。

#### 根拠

新一覧 1.7-62 ・ 草案 §10.4 ・ 1.4 §1.9

### TRACE17-0015　1.7-50　間接の取得を既に認めていた根拠を併記する

#### 論点

旧§4.6も受領者からの間接取得を明記し、約束への依拠を旧§5.3に結ぶ。

#### 変更案

1.7-50 の見出しの比較元を `[ACD-1.4 Section 5.3, 12.2]` から `[ACD-1.4 Section 4.6, 5.3, 12.2]` へ変更する案。説明本文と方向は維持する。

比較する旧条の冒頭（空白を整理）

> 1.4 §4.6　Section 4.5 does not cut Your recipients off from this Dedication: a person who exercises a permission granted here is You in their own right (Section 1.6), the covenants may be relied upon by anyone who receives the Work from You,…

#### 採否の基準

間接取得の有無と、取得物が作品か製品かの差が混ざらない。製品の間接取得と作品の間接受領を同一視しない。

#### 根拠

新一覧 1.7-50 ・ 草案 §7.4 ・ 1.4 §4.6

### TRACE17-0016　§2.2　編集物を配る目的語

#### 論点

§4.3の配布と§2.2の列挙を近づける試案。

#### 変更案

語を置き換えて再読するための比較メモを加える。元の条文に直接適用する処理は含めない。

原文の該当箇所

> the Work and any adaptation of it.

比較用の英文

> the Work, any adaptation of it and any collection containing it.

この断片の空白区切りで +4 語。版全体の公式集計には加えない。

#### 採否の基準

第三者の収録作品まで再許諾できるように読めるなら見送る。対象となる動詞が配布に限られない点がリスク。 効果を足す案は1.7の同効短縮から外し、別の版の検討候補として扱う。

#### 根拠

草案 §2.2 ・ 既知の限界 LH-52

### TRACE17-0017　§4.1　第8節の効果を義務の例外から分ける

#### 論点

免責が受領者の新たな義務を示すとの誤読を試す。

#### 変更案

語を置き換えて再読するための比較メモを加える。元の条文に直接適用する処理は含めない。

原文の該当箇所

> so far as Section 7.2 binds You, or as Section 8 states.

比較用の英文

> or so far as Section 7.2 binds You. Section 8 remains effective on its own terms.

この断片の空白区切りで +4 語。版全体の公式集計には加えない。

#### 採否の基準

修正後の文が第8節の効力を法の許す範囲以上に保証する読みなら採用しない。 効果を足す案は1.7の同効短縮から外し、別の版の検討候補として扱う。

#### 根拠

草案 §4.1 ・ 既知の限界 LH-98

### TRACE17-0018　§8.1　保証否認の対象に成果物を加える場合

#### 論点

自ら提供した出力の保証を争う仮定で、§8.2との距離を試す。

#### 変更案

語を置き換えて再読するための比較メモを加える。元の条文に直接適用する処理は含めない。

原文の該当箇所

> THE WORK IS PROVIDED

比較用の英文

> THE WORK AND ANY RESULT THE DEDICATOR PROVIDES ARE PROVIDED

この断片の空白区切りで +6 語。版全体の公式集計には加えない。

#### 採否の基準

免責が広がり受領者の救済を狭め得る。効果を追加する案として次版以降の比較に限定する。 効果を足す案は1.7の同効短縮から外し、別の版の検討候補として扱う。

#### 根拠

草案 §8.1 ・ 既知の限界 LH-84

### TRACE17-0019　§2.1　共有者の判定に用いる権利をそろえる

#### 論点

持分の移動先と例外が終わる時の共有者について、同一権利を指すことを明示する。

#### 変更案

語を置き換えて再読するための比較メモを加える。元の条文に直接適用する処理は含めない。

原文の該当箇所

> would pass it to another co-owner,

比較用の英文

> would pass it to another co-owner of that right,

この断片の空白区切りで +3 語。版全体の公式集計には加えない。

#### 採否の基準

独占許諾を共同で受けた者が共有者かは決まらない。定義を解決した扱いにしない。 効果を足す案は1.7の同効短縮から外し、別の版の検討候補として扱う。

#### 根拠

草案 §2.1 ・ 既知の限界 LH-140

### TRACE17-0020　§8.2　単なる配布者に保護を及ぼす場合

#### 論点

再配布者との非対称を減らす代わりに免責を広げる比較案。

#### 変更案

語を置き換えて再読するための比較メモを加える。元の条文に直接適用する処理は含めない。

原文の該当箇所

> THE DEDICATOR IS NOT LIABLE

比較用の英文

> NEITHER THE DEDICATOR NOR ANY PERSON MERELY REDISTRIBUTING THE WORK IS LIABLE

この断片の空白区切りで +7 語。版全体の公式集計には加えない。

#### 採否の基準

受領者側の救済を狭める可能性がある。販売者自身の保証を打ち消す読みが出れば棄却し、1.7の短縮として扱わない。 効果を足す案は1.7の同効短縮から外し、別の版の検討候補として扱う。

#### 根拠

草案 §8.2 ・ 既知の限界 LH-137

### TRACE17-0021　§10.1　通知例で特許範囲の限界を見えるようにする

#### 論点

短い表示だけで全特許が許諾されるとの推定を抑える。

#### 変更案

語を置き換えて再読するための比較メモを加える。元の条文に直接適用する処理は含めない。

原文の該当箇所

> A patent licence is granted.

比較用の英文

> Section 2.3 specifies the scope of the patent licence.

この断片の空白区切りで +4 語。版全体の公式集計には加えない。

#### 採否の基準

投稿時に特許も含むことを伝える別の文は残す。告知要件が不明になれば採らない。 効果を足す案は1.7の同効短縮から外し、別の版の検討候補として扱う。

#### 根拠

草案 §10.1 ・ 既知の限界 LH-91

## 使う前に読む注（5 人の読みの「直し」）

元の字は直していない。使うときは、右の行のとおりに読む。全部の読みは [READINGS-5.md](READINGS-5.md)。

| 記号 | 注 |
| :-- | :-- |
| 0001 | 採った。同梱の誤りの例 24 に当てて、我々の検査が見逃していた 3 つと、落ちた 1 つを直した（機械層） |
| 0002 | 道具として足さない。一覧の字が 1 字動くと「要再読」になる作りなので、表を直した日に手で回す（機械層） |
| 0003〜0015 | 13 件とも採った。変更の一覧の 12 項に比べる元の条を足し、旧 1.5-18 の行き先を直した（本文・機械層・採掘） |
| 0016〜0019・0021 | 1.8 の材料（本文） |
| 0020 | 採らない。8.2 の責任の限りを、渡すだけの人へ広げると、受け手の救済を狭める。開示で言う（本文） |
