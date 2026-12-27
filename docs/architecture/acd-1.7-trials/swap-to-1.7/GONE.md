# 1.7 では言えなくなる 238 か所

**作成: Claude（統合の workflow・2026-12-26〜27。別の読み手が条の字に当て直した後の字）。** 出す版を 1.4 から 1.7 へ替えると、
いまの外向きの冊が言っていることのうち、次の 238 か所は言えなくなる。多くは、1.7 が文を削ったか、条の中身を狭めたため。
替えた後の文は表（`swap.json.xz`）に在り、`apply_swap_table.py` がその日に当てる。行の番号は 2026-12-26 の木（5e344a5e82）のもの。

**逆側**: 言えなくなることの全部が弱みではない。理由を述べた文が消えただけで、効果は残っている行も多い（「なぜ」の列に書いてある）。

## `ACD-1.0.comparison-families.md`（3）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 41 | 8.2 | Section 8.2 explains that the absence of retaliation *"follows from the structure of this … | 特許報復が無い理由を述べた文は 1.7 から消え（1.7 の §8.2 は責任の制限）、残るのは、訴訟を理由にしても許諾は終わらず狭まらないという §4.1 の結果だけなので、理由の引用は落とす。 |
| 201 | 7（7.1, 7.2） | Section 7 exists precisely because the sui generis database right is a *different* right w… | データベース権だけの節は 1.7 に無く（Section 7 は「DURATION AND PERSONS BOUND」）、権利は §1.6 の定義に、行為は §2.2 の列挙に入った。1.4 §7.2 の「repeatedly and systematically, without limit」も無い。続く文は替えなくてよい。 |
| 206 | 7 | §7 の存在理由がそのまま答えになる。… | 独立した §7 が無くなるので「節の存在理由」は答えにならず、データベース権を名指して許諾していることを答えにする。 |

## `ACD-1.0.comparison.md`（9）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 199 | 6.5 | — and §6.5 states why legibility is the point: *"a permission that an automated system can… | この文は 1.7 に無く（CHANGES の Removed に 6.5 とある）、1.7 の §6.5 は別の主題なので、理由は文書の側の主張として述べるしかない。 |
| 353 | 前文（PREAMBLE）第 1・第 2 段 | ACD の前文（と提出の参照の §1）の gap 主張は、 まさに「機械学習と機械による著作が新しい事情である」というものなので、**審査者が明示した テストの、名指しされた例に当… | 1.7 には前文が無く、機械学習と機械による著作を新しい事情だと述べる文は本文のどこにも無い。提出の参照の §1 も今は特許・無条件・終了なしの組合せを理由とするので、事情の主張は提出者の説明として書き、本文からは扱う対象だけを指す。 |
| 404 | 8.3 | (ACD-1.0's words; ACD-1.4 §8.3 drops that rationale and reads *"Nothing in this Dedication… | 引用した 1.4 §8.3 の文は 1.7 で削られ、対応する条が無いので、引用を落として無いことを書く。 |
| 483 | 6.5（前文にも同旨） | ACD is written for works meant to be learned from (ACD-1.4 §6.5), which includes both, and… | 「学ばれるための作品」という目的の字は §6.5 も前文も 1.7 で消えたので、条を指す根拠としては落とし、1.7 が実際に許す範囲で言い直す。 |
| 543 | 1.3 | any material the Dedicator applies it to; data, metadata, audiovisual named (§1.3)… | 1.7 の Work の定義は data・metadata・audiovisual などの例を挙げず、Dedication の本文そのものを Work から除くので、「named」は言えない。 |
| 582 | 8.2, 10.1 | §8.2 gives the reason: a retaliation provision *"operates as a condition on permission alr… | 理由を述べた 2 つの引用は 1.7 の本文から消えたので、本文が理由を示すとは言えず、1.4 の字として、または説明者の理由として述べるほかない。 |
| 624 | 12.5 | **§12.5 は「reach の限界」ではない。実際に利益を残す。** そう書くのが正しい… | 1.7 の §6.3 は「LIMITS」の章に在って "do not reach" と書くので「reach の限界ではない」とは言えず、限界の形で書かれていて働きとして利益を残す、と言い直す（次の行の clause-reference.md への言及は 1.4 の §12.5 についての記述なので、その日に併せて確かめる）。 |
| 629 | 12.5 | その利益は *"survives all three"* と書く。… | "survives all three" の語は 1.7 から消えたので、利益が残ることは本文の語ではなく、及ばないと定めたことの帰結として述べる。 |
| 726 | §8.3 | Section 8.3 says that, as to the acts Sections 8.1 and 8.4 describe, nothing in the Dedica… | §8.3 は 1.7 で削られ（CHANGES-ACD-1.7.txt の Removed の項）、§2.5(b) には先の契約に従って持ち主を助ける例外も在るので、「何も留保しない」は落とし、約束の中身と例外と §6.1 の限界を書く。 |

## `ACD-1.0.objection-map-reasoning.md`（17）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 12 | 全体 | The text is moved unchanged.… | 1.7 に合わせて字を替えた後は、「変えずに移した」が事実でなくなる。 |
| 30 | 前文 | **The indication Piana asks for covers the preamble and nothing else.**… | 1.7 には前文が無く、「法的な字ではない」という表示が付く部分も無い。 |
| 30 | 前文, 1.1 | The preamble of ACD-1.4 says that it is not one of the operative terms and that Sections 1… | 前文が消え、条は 16 から 10 になった。1.1 は Sections 1 to 10 の全部を Dedication とするので、条の中に残る意図の文はどれも条の字として読まれる。 |
| 34 | 2.6, 4.5, 6.5, 8.2, 10.4, 12.3, 12.5 | \| Clause \| The words \| What they add \|… | 表の 7 行（36〜42 行）の条番号と引用はどれも 1.7 に無いので、見出しで 1.4 の物だと示し、行はそのまま記録として残す。 |
| 48 | 2.6, 4.5, 6.5, 8.2, 10.4, 12.3, 12.5 | ACD-1.4 is frozen and is still the version to be submitted, so the seven are in the text a… | 出す版が 1.7 になるので「7 か所は審査員が開く字に在る」は誤りになり、残るのは 7.1 の意図と 2.2 の目的の文である。 |
| 50 | 2.6, 4.5, 6.5, 8.2, 10.4, 12.3, 12.5 | ACD-1.4's seven are fixed words with no blank to fill, and none of them sets a condition.… | 比べる相手の 7 か所が 1.7 に無いので、残った 2 つの意図の文について言い直す。 |
| 50 | 6.5, 8.2 | the second reason is about drafting, and drafting is where §6.5 and §8.2 would be charged.… | 責められる所だった 6.5 と 8.2 の理由の文は消えたが、起草への批判は 2.2 の目的の文などに残りうる。 |
| 72 | 6.4 | (1) §6.4 says that whether a right subsists in an output *"is not decided here"*. A reader… | 「is not decided here」の文は 1.7 に無く、黙っているだけなので、読み手が答えを得られない点は残る。 |
| 72 | 6.5 | (3) She thought the mention not worth its cost in length, and §6.5 answers with a preferen… | 沈黙についての理由（6.5）は 1.7 に無いので、本文は彼女の指摘に何も答えていない。 |
| 129 | 前文、8.4 | ACD's preamble and its explanatory sentences therefore do not count as a difference; Secti… | 1.7 は前文を持たないので前文についての文は落ち、差として示す条は 8.4 から 2.3 に替わる。 |
| 133 | 1.3 | **§1.3 (§1.2 in 1.0) lists audiovisual material, and expressly includes software: both sou… | 1.7 の Work の定義は素材の例の列を持たず、音声映像を挙げない。ソースとオブジェクトのコードは 2.2 の許諾が名指す。 |
| 165 | §4.1・§8.1（perpetual） | **Lands in part, on a different word.**… | 的とされた perpetual が 1.7 に無く、§2.4 が終わりの在る期間を述べるので、見出しの判定が変わる。 |
| 165 | §3.2・§1.10・§2.2 | In ACD-1.4 *"term"* is used for how long the Covered Rights subsist (§3.2), once as *"cont… | 1.7 §2.4 は term を許諾の期間に使うので「どれも許諾の期間でない」は偽になり、残りの用例も §2.1・§4.2・§7.1 などへ移って字が変わる。 |
| 165 | §4.1・§8.1 | The nearer target is *"perpetual"* in §4.1 and §8.1, the stated duration of the copyright … | perpetual は 1.7 のどこにも無く、§4.1 と §8.1 は条件の不在と無保証の条になっているので、引用も番号も外れる。 |
| 165 | §4.1・§8.1 | , and Apache-2.0 carries the same word… | 「同じ語」は perpetual を指すが、1.7 はその語を持たないので、Apache-2.0 と同じだとは言えない。 |
| 211 | 4.1, 6.2, 6.4, 6.5, 8 | \| Section 6 (computational use, no Reservation, outputs) \| The licence of Section 4.1, *… | 1.7 には機械学習だけの節が無く、「他の節がどのみち許すことを述べる」という 1.4 §6.5 の文も無い。残るものは本文の自認ではなく私たちの読みになり、§6.4 の「請求は生じない」は 2.5(a) の約束に、「whatsoever」は無くなる。 |
| 219 | 6, 6.5 | (3) "What still stands" is our reading of Section 6.5. A court, or a reviewer, could take … | 根拠の 6.5 が 1.7 に無いので、本文の裏付けの無い私たちの読みだと言うほかない。1.4 の 6.5 が消えたこと自体も、同じ論で突かれうる。 |

## `ACD-1.0.objection-map.md`（9）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 25 | 無い（出す版についての文） | The plan is to submit a later version (1.7 or 1.8, agenda 136); until one is fixed, ACD-1.… | 後の版が 1.7 に決まるので、「1.7 か 1.8 を出す予定」も「決まるまでは 1.4」も事実でなくなり、いつまで 1.4 だったかの記録に替える（<DATE> は採決で出す版を替えた日）。 |
| 25 | 無い（出す版についての文） | , and the rows that speak of a later version mean that one.… | 「後の版」は出す版そのものになり、この読み替えの文は指す先を失う。行の側（O22 の「1.7 or 1.8 will be built」、O106 の「the later version we plan to submit, not on ACD-1.4」、O107 の「The 1.7 draft」など）を同じ日に直すなら、この文は落とす。直し残しが在る間だけ、右の文を置く。 |
| 96 | 8.4, 8.2, 10.1, 6, 9, 6.5 | **The reasons are §8.4, §8.2 and §10.1 together, not §6 or §9.** The lawyers in that threa… | §6.5 の自認の文は 1.7 で消えたので「§6 says of itself」は落とし、許諾の中で Computational Use を名指すだけだと述べる形に替える。打ち切りの無いことは §4.1 が述べる。 |
| 111 | 4.1, 8.1 | **Lands in part, on a different word.** The nearer target is *"perpetual"* in §4.1 and §8.… | 1.7 の条文に perpetual は無く、期間は §2.4 の full term で言うので、「別の語に当たる」という答えは落とし、同じ語 term に当たると書く。 |
| 124 | 15.1 | the narrow readings the dossier records are paired with the intended one and with Section … | 例外に挙げた項目 21（秘密の寄与の狭い通知）は 1.7 の字で閉じたので落とし、1.7 の一覧に残る例外の項目 18（物の原本）に替える。 |
| 137 | 無い（版の名） | **Lands on the later version we plan to submit, not on ACD-1.4.**… | 「後の版に当たり、出す版には当たらない」という逃げが無くなり、異議は出す版そのものに当たる。 |
| 137 | 無い | Its head says who checked it, all of them AI systems, and it has not yet been read at a ga… | 出す版が 1.7 に替わるのは門を通った後だけなので、「まだ門で読まれていない」はその日に偽になる（日付と数は門の結果から写す）。 |
| 138 | 8.1, 1.4, 2.8 | **Lands on ACD-1.4, whichever way its words are read, and the next version answers only Tz… | 1.7 は狭い側を字で決めているので「決めていない」は出す版について偽になり、Tzeng の心配には答えるが、Smith の文には正面から当たる。 |
| 150 | 14.1、14.2(と全体) | §4c found no eight-word match against MIT, MIT-0, 0BSD, Apache-2.0, CC0 or the Unlicense, … | 1.7 の §8.1「OF TITLE, NON-INFRINGEMENT, MERCHANTABILITY, OR FITNESS FOR A PARTICULAR PURPOSE」が Apache-2.0 と 4 つの 8 語列で一致するので、「6 本と一致なし」は言えない(1.4 の責任の定型句は 1.7 には無い)。数は草案での実測で、確定版で測り直し、§4c も直す。 |

## `ACD-1.0.review-responses-boilerplate.md`（14）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 130 | 6.5, 8.2, 15.1, 15.6 | A reader can check these interpretive provisions in the instrument itself: the reason sent… | 6.5 と 8.2 の理由の文は 1.7 で外れたので指せず、本文の中で指せるのは 2.2 の目的の文と 9.1 の解釈の規則だけになる。 |
| 132 | 8.1, 8.4 | For the split between Sections 8.1 and 8.4, the text itself says the Section 8.1 proviso i… | 引用 3 つはどれも 1.7 に無く、2.3 の 1 つの許諾が 2 つの試験を (a) と (b) に書き分けるので、「外した限定を戻しただけか」という問いは消え、(a) と (b) の境の問いに変わる。 |
| 139 | 8.1, 8.4 | だから読みの答えは本文の理由の文と解釈の規則にしか置けない。§8.1 と §8.4 の分け方は本文に明記した（1.4 の §8.4 は *"is deliberately abse… | 8.4 の引用は 1.7 に無く、分け方は 2.3 の (a) と (b) に在り、指す先の QUESTIONS-FOR-COUNSEL.md 2(f) も 1.4 の字なので同じ日に直しが要る。 |
| 139 | 6.5, 8.2 | どの理由の文を本文の外へ出せるか（against.md #295）は、1.4 を確定するまで開いている。… | 1.4 の 6.5 と 8.2 の理由の文は 1.7 で本文から外れたので、この 2 つについては「開いている」と言えない。 |
| 149 | 15.1, 5.2(c), 5.3 | "the reading that grants more to You prevails". Under Section 5.2(c) the Dedicator agrees … | 狭く読む主張をしない約束（§5.2(c)）は 1.7 に無いので、その文は落とし、無いことを自分から言う。引用の字も変わり、対象は Work から Covered Material に広がるが、§8 には及ばない。 |
| 175 | 5.2(c), 15.1 | Section 5.2(c) separately promises not to assert a narrower reading than Section 15.1 requ… | §5.2(c) の約束は 1.5 で外れ、1.7 にも無い（CHANGES の 1.7-33）。1.7 の §5.2 は技術的手段の条なので、番号を残すと別の条を指す。 |
| 274 | 15.6 | \| 出す版 ACD-1.4 §15.6 \|… | 1.4 は出す版でなくなる。行は比較のために残し、札だけを替える。 |
| 279 | 14, 15.1 | (2) 受け手に有利な読みもある —— §15.1 の「You に最も小さい義務」を、損失を負わされないことまで含むと読めば、§14 の疑いも受け手に寄る。答えはこれを採らず *m… | 1.7 は §9.1 を §8 に及ぼさないと明記するので、最小義務の規則で免責の疑いを受け手に寄せる読みは字の上で採れない。 |
| 483 | 7, 3, 4 | ### Q28. §7（sui generis データベース権）は §3・§4 で足りるのでは… | 1.7 の §7 は「期間と拘束される人」で、データベース権の独立の節は無いので、問いの前提が消える。 |
| 487 | 1.5, 3, 4, 5, 7.1 | **Yes, as to effect: Section 7 could be cut without narrowing what a recipient may do.** S… | 「削れるが残っている節」が 1.7 には無く、定義と放棄・許諾・約束だけで届くと言う形になる。 |
| 499 | 7（後の版との対比） | **Where the later texts put it.** ACD-1.5, ACD-1.6 and the ACD-1.7 draft name the right in… | 1.7 が出す版になると「後の本文」でも「草案」でもなくなり、対比の向きが逆になる。 |
| 500 | 7 | ACD-1.4 is frozen and keeps the Section.… | 出す版が節を残している理由の説明なので、1.7 を出すなら要らない。 |
| 508 | 7 | (1) 「削っても変わらない」と認めれば、長さへの批判（B3）に例を 1 つ渡す。1.4 は凍結しているので、答えても本文は短くならない。(2) 「後の本文が削った」は、「それなら… | (1) と (2) の弱みは節が削られて消え、(3) の「替える日」がその日になる。 |
| 543 | 14.1, 14.2 | **出す版が替わる日**: 1.7 草案の 8.1 と 8.2 は短くなり、8.2 は責任を負わないことを先に述べる（上の 2 は軽くなる）。約束の違反の責任を制限しないと述べる … | 内容は正しいが、1.7 が出す版になると「草案」「替わる日」の予告ではなくなるので、1.4 からの違いの記録に替える。 |

## `ACD-1.0.review-responses-clauses-2.md`（9）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 110 | 9.2, 8, 5.2 | - **Where no right subsists**, §9.2 states that this Dedication "adds nothing to Your exis… | 「何も足さず何も奪わない」の文は 1.7 から消えた（CHANGES の末尾の一覧に在る）ので引用は落とし、許諾の対象と条件の無さから述べる。 |
| 138 | 9.2 | §9.2 の「何も足さず何も奪わない」という一文は、そこを 避けるために置かれている。… | この一文は 1.7 に無いので、そこを避けるために置かれた文としては挙げられない。 |
| 159 | 前文, 6.4, 6.5, 9.2 | **English (ACD-1.4):** The draft is written so as not to assert either premise. The Preamb… | 引いた 4 つのうち 3 つは 1.7 に無く、残る 1 つも自動生成の部分に限られるので、「どちらの前提も述べない」は、否定の文が在るからではなく、述べた文が無いからとしか言えない。続きの 166〜171 行（範囲の外）も同じ日に直す。 |
| 193 | 4.1, 6.1, 6.5 | Section 4.1 already gives it for any purpose, and Section 6.1 says so in words. Section 6.… | §6.5 の自認の文は 1.7 で削られ引用できないので、§2.2 の構造から同じことを我々の言葉で述べる。 |
| 195 | 前文, 6.5 | The Preamble gives the reason for saying it: "silence is not refusal, but neither is it pe… | 1.7 には前文が無く、理由を述べる文も条文に無いので、本文の引用としては落とし、起草の理由として書く。 |
| 406 | 1.3 | The kinds of material that Section 1.3 lists are broad too.… | 1.7 は素材の種類を挙げないので「挙げた種類が広い」とは言えず、種類の限定が無いと正直に言うほうが強い自認になる。 |
| 416 | 1.3、2.6（版の対比） | The 1.7 draft, which is not the version to be submitted, does not change this. Its Section… | 1.7 が出す版になると「1.7 は草案で出す版でない」が誤りになるので、1.4 を前の版として語る段落へ替えるか、段落ごと落とす。 |
| 465 | 11.1 第 3 文 | ただし §10.5 も §16.6 も §11.1 を名指さない —— 結びを語で明記したのは 1.4 の §11.1 第 3 文（*"Where Section 16 speak… | 商標の条と本文の名前の条を結ぶ 1.4 §11.1 第 3 文に当たる文は 1.7 に無く、§6.2 も §10.7 も互いを名指さないので、結びが語で在るとは言えない。 |
| 509 | 4.2, 8.4 | (4) 1.7 草案 1.8 は、object code を「作品の写しであって Result ではない」と言うために使う。そこでは形の語が働いているので、「区別しない」という上の… | 「区別しない」という答えは 1.7 では使えないので落とし、「どちらの形も Work であり、許諾は形で分かれない」に替える。 |

## `ACD-1.0.review-responses-clauses.md`（17）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 25 | 8.3, 15.1 | §8.3 は §8.1・§8.4 の行為に限る: *"Nothing in this Dedication, as to those acts, reserves, preserv… | 特許の請求項を留保しないという 1.4 §8.3 は 1.7 で削られ、§6.1 が特許許諾の届く範囲をその語に限るので、この引用に頼る答えは落とす。 |
| 169 | （1.7 草案と出す版の名指し） | The 1.7 draft, which is not the version to be submitted, addresses two of these points. It… | 1.7 が出す版になるので「not the version to be submitted」は誤りになり、中身は上の箇条に移ったため、前の版との違いだけを残す。 |
| 205 | 1.9, 9.1, 9.3, 15.1 | - **Narrow reading.** A patch with no human author is not a "work of authorship", so submi… | 2 つの読みの割れは 1.7 に無いので落とし（"Machine-Generated Material" の語も本文に無い）、代わりに 1.7 で実際に効く条件を書く。 |
| 223 | 1.3, 16.2 | **How far it reaches.** Only material with no human author at all. The same court said tha… | 割れの及ぶ範囲を限る段なので割れと一緒に落とし、どの入口も "material" で揃ったことだけを残す。 |
| 232 | 1.9 | **Later versions.** ACD-1.5 changed the definition to *"any material"* (its Section 1.11),… | 1.7 が出す版になると「後の版」ではなくなるので、前の版の話に向きを替える。 |
| 235 | 1.9 | しかし出す版は 1.4 のままで、1.4 の側の文書（正誤表・一意の読みの表・想定問答）はどれもこの割れを書いていなかった。後の版の変更の一覧だけを見た審査者が先に見つける形なので… | 「出す版は 1.4 のまま」が誤りになり、この答えを置く理由も替わる。 |
| 237 | 1.9 | 承認済みの Apache-2.0 の定義も同じ語で始まる（[*"any work of authorship, including the original version of … | 1.7 の語は Apache-2.0 と同じではないので「同じ語・同じ隙」とは言えず、素材の種類では 1.7 の方が広いという比較に替える。 |
| 239 | 前文, 15.1, 1.9 | (1) Apache-2.0 は機械の著作を扱うとは言わない。ACD-1.4 は前文で *"machine authorship"* を 3 つの場面の 1 つに挙げるので、同じ語… | 1.7 には前文も "work of authorship" の語も無いので (1)(2) は落とし、1.7 の側の弱い所に替える（(3)(4) は記録として残る）。 |
| 287 | 6.4 | It leaves subsistence undecided.… | モデルや出力に権利が在るかを決めないという文は 1.7 から消えた（CHANGES の「Removed」にも在る）。明文としては引けず、沈黙としてだけ言える。 |
| 357 | 8.2, 10.1 | included, saying that the work infringes a patent. ACD-1.4 §8.2 has no such provision and … | 不在の理由を述べる 1.4 §8.2 の文は 1.7 から外れ（CHANGES の Removed words）、残るのは終了しないという §4.1 の規則だけになる。 |
| 420 | 8.4, 1.5, 6.4, 8.3 | The reasoning is in Section 8.4's own text: Section 1.5 excludes patents from "Covered Rig… | §8.3 に当たる条が無くなり、§6.1 は語を超える黙示の特許許諾を否定するので、「本文が請求項の留保を否定する」とは言えず、穴は §2.3 が届く範囲でだけ塞がると言う。 |
| 434 | 8.4, 8.1 | **English (ACD-1.4):** No, but it does reach further than Section 8.1, and the clause says… | 「deliberately absent」の文は 1.7 に無く、(b) は自分の限りを持つ並びの段になった。 |
| 446 | 8.4 | - **Added features.** "Section 8.1 alone governs a feature added to the Work, by whatever … | 「加えた特徴は §8.1 だけが決める」という文は 1.7 に無いので落とし、代わりに §2.3(b) の新しい除外の文を引く。 |
| 470 | 8.4 | 条文が自分で *"deliberately absent"* と書くので、審査者は必ずそこを読む。… | 「deliberately absent」の語は 1.7 に無い。 |
| 509 | §8.4・§8.1 | If the feature was added to the Work, Section 8.4 expressly says that **Section 8.1 alone … | 「Section 8.1 alone governs a feature added to the Work」に当たる文は 1.7 に無く、足された特徴も §2.3 の (a) と (b) の一般の語で判断する。 |
| 568 | §8.2・§10.4 | **Why there are two.** §10.4 covers every permission. §8.2 repeats the point for the paten… | 2 か所で述べる形も、報復条項が無いと特許の条で明言する文も 1.7 に無く、§4.1 の "including litigation by You against anyone" が代わりを務める。 |
| 762 | 6.5 | Section 6.5 explains that a permission an automated system cannot determine is no permissi… | 1.4 §6.5 の理由の文は 1.7 に無く（前文も無い）、1.7 の §6.5 は「§6 は条件を課さない」という別の文なので、引用を落として、在る条で言い直す。 |

## `ACD-1.0.review-responses-meta.md`（10）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 214 | 1.6、16.3 | receive the same permission as anyone else (Section 1.6), and Section 16.3 says that the t… | 1.4 §16.3 の「特定の企画等に固有でない」の句は 1.7 に無い。誰でも適用できること（§10.3）と、分野や身元で許諾を限らないこと（§4.2）を引いて言い直す。1.7 の §1.6 は Covered Rights の定義なので、番号も替える。 |
| 331 | §5.1・§5.2(b)・§4.5 | and reading has found several (REVIEWERS.md counts the wordings known to read two ways). T… | E87 は §5.4(b) が虚偽の表示を §5.1 からも除いて閉じ、E97 の "Nothing here limits" は §4.3 に無いので、1.7 に残る割れ（known-limits §2 の項 13 と 6）へ例を替える。 |
| 372 | 全体（ACD-1.4.spdx.xml が在る） | \| テキストの機械照合 \| 満たす \| SPDX XML が本文と同期していることを Check 445 が 5 部で強制 \|… | SPDX XML は 1.0・1.4・1.5・1.6 の分しか無いので、1.7 を確定して生成するまで「満たす」と書けない。下の字は、生成して Check 445 が通った後に使う。 |
| 417 | §8.2・§10.1 | （§4 の A で述べたとおり —— 「意図的」と書いたのは 1.0・1.1 の §8.2 の語で、1.2 以降の §8.2 は不在を、条件を認めない構造（§10.1）から従うもの… | 不在の理由を述べる文は 1.7 に無く、引用の字も無い（1.7 の §8.2 は責任の限り）。言えるのは、§4.1 が訴訟を理由にした終了も狭まりも無いと定めることだけ。 |
| 484 | 16.3 | **この異議は本文を開く前に起きる**ので、§16.3 の *"It is not specific to any project, person, organisation, j… | 引用の文は 1.7 で削られ、残るのは、誰でも作者の許可も通知もなく適用できること（§10.3）と、許可を分野や技術の同一性などで限らないこと（§4.2）である。 |
| 670 | 6.1 | ACD-1.4 Section 6.1 says "whether or not commercial"; in a trial on the 1.2 draft that wor… | 1.7 の本文に commercial の語は無く、§2.2 の for any purpose と §4.2 の「目的で許諾を限らない」が代わりに立つので、1.4 の引用は指す先を失う。 |
| 676 | 16.1 | Nothing in it is filled in per project except the location in the notice form of Section 1… | 1.7 §10.1 の通知の例には名前か筆名・日付・全文の場所の 3 つの欄が在り、「場所だけ」は誤りになる。ACD-1.7.spdx.xml はまだ無いので、XML の文は作って 3 欄を差し替え可にした後にだけ書ける（1.6 の XML は 3 欄とも alt で印を付けている）。 |
| 700 | 6.3 | 1.4 の §6.3（2026-11-23 に確定・この答えを書いた時は草案）は、他の権利者が自分の権利の行使として置いた留保を撤回する力が Dedicator に無いと書き、依拠… | 他の権利者の留保を撤回する力が無いという明文と引用した語は 1.7 に無く、§3.1 は撤回を「撤回する力の在る留保」に限り、依拠の否認を全部の留保に及ぼすだけである。 |
| 707 | 16.4 | If the text is not protected, Section 16.4 still states what the name and the identifier a… | 「各名前と識別子が 1 つの固定した本文を指し続ける」という目的の語は 1.7 から消え、§10.5 には規則だけが残る。 |
| 717 | 16.4 | 名前と識別子が 1 つの本文を指し続けることは §16.4 の目的として述べてあるが、… | 目的を述べた語は 1.7 に無いので「目的として述べてある」は落とし、規則の働きとして述べる。 |

## `ACD-1.0.review-responses.md`（4）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 166 | 8.3 | Section 8.3 then says that nothing in the Dedication, "as to those acts, reserves, preserv… | この文は 1.7 で削られ、§6.1 が特許の許しの広さを条文の語に限るので、引用は落とし、代わりに §2.5(b) の主張しない約束を挙げる。 |
| 368 | 1.3, 1.4, 1.6（ほかに 1.9 の Contribution、16.5 の the Steward） | The text speaks only of "the Work", "the Dedicator" and "You".… | 1.7 は Contribution・submitter・Covered Material・the Steward も使うので "only" は立たない（1.4 でも緩い言い方だった）。 |
| 536 | 6.5 | **In large part, yes, and ACD-1.4 says so itself.** Section 6.5 says that Section 6 *"stat… | 1.7 は 6.5 を外し、自分が繰り返しだと認める文を持たない。「本文が自分で言う」は落とし、こちらの読みとして述べる。 |
| 690 | 前文の第 1 段と末段, 1.1 | 前文の「献呈は特許を明示に留保するか沈黙する」には反例がある（errata E88・2026-11-23） \| 認めて errata を指す。英文の要点: *"The pream… | 1.7 に前文は無く、本文は Sections 1 to 10 なので、この答えは出す版の答えとしては落とす。1.4 について聞かれたときの短い答えだけを残す。 |

## `ACD-1.0.submission-osd.md`（13）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 94 | 16.3 | Section 16.3 adds that the text itself is not specific to any project.… | "not specific to any project" の文は 1.7 で落ち、10.3 は誰でも許しなく適用できるとだけ言う。 |
| 151 | §2.6, §15.1 | and its *"imposes nothing upon You"* clashes with itself where the Dedicator is also You (… | 1.7 §10.4 は "imposes nothing upon anyone else"、§9.1 は Dedicator としての人に有利に働かないと言うので、この欠陥は 1.7 には当たらない。衝突の句は落とし、残る不利（義務が広がったこと）を書く。範囲の外の §3 の第 2 段も同じ日に直す。 |
| 152 | §1.9 | - **The later draft is wider here.** ACD-1.7 as drafted defines a Contribution as *"any ma… | 今は正しいが、1.7 が提出版になった日に「後の草案」「合わせる必要がある」が偽になる。予告を、1.7 自身の不利な点に書き換える。 |
| 191 | §10.5, §16.6 | **The one difference in what a role may do, and it concerns the licence text as a document… | 「役割の差は 1 つだけ」は 1.7 では誤りになり、寄与者への条件・寄与者の特許の許諾・与える側の限りの 3 行を足す必要がある。 |
| 193 | 全体（版の名指し） | Where each row above goes in ACD-1.6, that difference, the lighter patent pairing for cont… | 「替える日に書き直す」の予告はその日に済むので落とし、書き直した事実と元の表の在りかに替える。 |
| 265 | 16.2 | \| The addition makes it *"a narrower notice"* that *"assigns"* the material *"to other te… | 条件を足しただけの告示をこの読みに入れることは 10.2 が閉じ、assigns to other terms の字も無いので、この行は「代わりに他の条件の下に置く告示」の行に替える。 |
| 275 | 16.2 | - A recipient who sees "ACD-1.4, non-commercial use only" cannot tell from the text which … | 「本文から分からない・答えが無い」は 1.7 では偽になるので落とし、残る弱点（錯誤の法、付け足しと置き換えの境）に替える。 |
| 286 | 16.2 | **The 1.7 draft settles the first point in words**: Section 10.2 says that *"a notice that… | 1.7 が出す版になると「草案」「後の本文の直しは 1.4 の答えにならない」は当たらず、中身は上の段へ移るので、版の違いの記録に替える。 |
| 335 | 1.3 | One of the words the 2023 rationale names appears in our definition.… | audiovisual の語は 1.7 に無いので語の重なりは消えるが、「any form and medium」がその素材に及ぶため、範囲の重なりは残る。 |
| 347 | 1.3、前文 | The Mulan definition contains no software at all; §1.3 begins with source code and object … | 定義の列挙も前文も 1.7 に無く、Mulan の定義との字の上の違いは失われる。リポジトリへの適用は、1.7 草案の冒頭では ACD-1.6 によるものなので、当日 1.7 を適用済みなら版名を替える。 |
| 356 | 1.3 | The words *"audiovisual material"* are an example in §1.3's non-exhaustive list: the defin… | 例示の一覧ごと消えたので、audiovisual material を例として説明する文は指す先が無い。「例を消しても範囲は狭まらない」という論は、実際に消した説明として残せる。 |
| 380 | 1.3、前文 | **Which of these answers would survive a change of version (added 2026-12-26, issue 21599)… | 提出する版が 1.7 になると「上はすべて提出する版 1.4 の話」も「代わりに出すなら」も誤りになるので、版の変更で何を失ったかの説明に替える。 |
| 388 | 1.3 | - **No longer needed:** the paragraph on *audiovisual material*. The word the 2023 rationa… | 段を書き替えた後は「その段は要らなくなる」が指す先を失う。語が消えても範囲は残るので、解決したように読ませない。 |

## `ACD-1.0.submission-reference.md`（14）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 57 | §6.5 | §6.5 says itself that §6 *"states expressly what Sections 3 to 5 and 8 would in any event … | §6.5 は 1.7 で削られ、本文が自ら「明示しただけ」と述べる文は無いので、学習の許可が通常の許諾の中に置かれていることを代わりに示す。 |
| 67 | §8.4 | *(For the maintainers: the example above and item 1 quote §8.4 of ACD-1.4, which reaches a… | その日に行う作業の覚え書きで、40 行と 44 行を替え終えると偽になるので、段ごと落とす。 |
| 157 | 6.5, 2.4 | Section 6.5 concedes that Section 6 *"states expressly what Sections 3 to 5 and 8 would in… | 6.5 は 1.7 で削られ、引いた 2 つの句はどちらも無い。許諾は 2.2 が Computational Use を名指すことで、独立性は 2.7 で言う。 |
| 178 | 1.3 | §1.3 (§1.2 in 1.0) places source code in a list where it is one item among six.… | Work の定義から 6 つの列挙が消えたので「6 つのうちの 1 つ」は言えない。ソフトウェアから遠いという反論は少し強くなる。 |
| 295 | 1.3 | Work includes source code, object code, documentation, data, metadata, audiovisual materia… | 1.7 の Work の定義に例の列挙は無いので、列挙を §1.2 の字として示せない。コードを名指すのは §2.2（source and object code）と §1.8 だけ。 |
| 461 | 8.2 | §8.2 says the absence *"follows from the structure of this Dedication rather than from a p… | 1.4 §8.2 の「報復条項を置かない。それは構造から出る」という文は 1.7 に無く、残るのは「訴訟を含むどんな理由でも許諾は終わらず狭まらない」という §4.1 の効果だけなので、引用を落として §4.1 の字に替える。 |
| 621 | （条文ではなく適用の事実） | No project applies ACD-1.4 now: the only one that has is the steward's own repository, unt… | 1.4 の適用についての事実は、1.7 が提出の版になると答えにならない。代案はその日もこのリポジトリが ACD-1.6 を適用している場合の字で、1.7 に切り替えた後なら「The only project we know of that applies ACD-1.7 is the steward's own repository, since <DATE>.」とする。 |
| 733 | 8.1 | **The patent grant uses a kind of limitation that two participants have each described as … | §8.1 の限定の字は 1.7 に無く、§2.3 の字は両氏の発言を読んだ後に書かれたので、「読みより前」の主張は落とす。 |
| 733 | 8.1 | Dates: **2026-08-23 vs 2026-09-06** — the clause was fixed two weeks before this project s… | 2026-08-23 の日付は 1.0 の §8.1 の字のもので、1.7 の §2.3 の字には当てはまらないため、独立に書いたという論は落とす。 |
| 739 | 全文（reasonable 0 件） | **no "best efforts" or "reasonable efforts"**, and **no use of "reasonable" as a standard … | 1.7 は §2.3(a) で「reasonably expected to be used」、§10.2 で「a reasonable recipient would understand」を基準に使うので、「一切使わない」は偽になる。 |
| 747 | 2.6、6.2、8.5、14.2 | **ACD-1.4: 4 found** — §6.2 and §8.5 point at §2.7, the general limitation clause, §2.6 ma… | 1.7 には「subject to / bounded by Section N」の形が 1 つも無い。限定は、例外を名指す文で書かれている。 |
| 748 | 10.1 | The clauses disclaiming condition-status cross-reference into one mesh centred on §10.1… | 1.7 では、条件でないと述べる条のどれも §4.1 を名指さないので、「1 つの網」という主張は落とす。 |
| 748 | 5.2(b)、8.2、10.3、10.5、11.3、11.4、16.6 | trace §5.2(b), §8.2, §10.5, §11.3 and §11.4 (each names §10.1), §16.6 (through §10.5) and … | §10.1 を名指す参照を辿る手順は、1.7 では辿る先が無い。各条を §4.1 と読み比べる手順に替える。 |
| 795 | 条文ではなく、提出する版（ACD-1.4）の適用の記録 | One repository, the steward's own, has applied ACD-1.4, from 2026-11-23 to 2026-12-04; it … | 提出する版が 1.7 になると、1.4 の適用期間は提出する版の使用の証拠ではなくなるため、下の案は当日も root の LICENSE が 1.6 の場合の字で、当日までに 1.7 を適用していれば第 1・2 文を「The steward's own repository has applied ACD-1.7, the version submitted, since [適用日].」に替え、1.6 の終わりの日も書く。 |

## `ACD-1.0.submission.md`（5）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 208 | 6, 6.5, 7, 9 | §6, §7 and §9 state what a broad permission may already give (§6.5: §6 *"states expressly … | 6.5 は 1.7 で外され、引用の 2 つの文はどちらも無い。機械学習・データベース・生成物は独立の章でなく 2.2 と第 3 条に入った。引用を外し、結論だけ残す。 |
| 224 | 6.4, 6.5 | ACD-1.4 keeps §6.4; §6.5 gives the reason: silence *"leaves it to be inferred whether this… | 6.5 の理由の文は 1.7 から外れたので、条文の引用としては使えない。理由はドシエの説明としてだけ言える。出力の語は Result の定義に残る。 |
| 224 | 6.4 | §6.4 does leave open whether a right subsists in an output, and she added… | 「権利が在るかは決めない」という文は 1.7 に無い。1.7 は出力の権利の有無を述べず、5.5(a) は献呈者が自分で作った Result の権利を残す。 |
| 243 | 無い（版名） | ACD-1.4 is the selected submission target and has not been submitted to license-review.… | 出す版が替わるので 1.4 については偽になる。替えた事実も書く。 |
| 243 | 無い（凍結の事実） | It is already frozen and will remain unchanged throughout any future review: it is pinned … | いまの 1.7 は草案で凍結していない。確定して FROZEN.md に載った日からだけ言える。門に合格しても、確定は別の段である。 |

## `ADOPTING.md`（8）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 12 | 1〜16 条の番号全体 | Section numbers below are the same in every version from ACD-1.0 to ACD-1.4 unless the pag… | 1.7 は 10 条立てで、番号は 1.6 に従い 1.0〜1.4 とは対応しないため、この案内のままでは読者が 1.7 に無い条や別の主題の条を開くことになる（この頁の下の番号を 1.7 に替えるのと同じ日に差し替える）。 |
| 54 | 8.1, 8.4, 8.5, 8.6 | Under ACD's wording, a claim you own is granted even if you have already licensed it exclu… | 1.7 では逆で、許諾は管理している（義務に反せず許諾できる）請求項だけに届き、所有するだけの請求項には、訴えない約束だけが届く。 |
| 64 | 5.1 | ACD-1.4, the version to be submitted, has no such limit.… | 提出する版が 1.7 になると偽になる。1.7 の 2.5(d) にはこの限りが在る。 |
| 117 | 5.2(b), 11.3 | We decided not to change the text, because the line it draws is that the law stays and no … | 1.7 5.4(b) は、偽の表示をしない義務を契約で課すことを許す。「文面を変えない」「新しい契約上の義務は加えない」という説明は落とす。 |
| 166 | 1.4 | Under ACD-1.4 Section 1.4, each dedicator acts separately within the rights they hold or m… | 1.7 の 1.3 は「権利を持つ、または持ちうる範囲で」の限定を外し、各 Dedicator の Work を自分が適用した素材に限る。その人の権限で適用された場合も含むので、権利を持たない人も、権利に頼らない約束は負う（変更一覧 1.7-2・1.7-3）。 |
| 341 | 1.9、2.6 | In 1.4 a patch to that file, is by default a Contribution under ACD, and its author a Dedi… | 「既定で Contribution」は 1.7 では偽になる。提出前に見せた、特許許諾まで述べる notice が要り、別の条件を課す場所への提出は除かれる。 |
| 347 | 2.6、8.1、15.1 | In 1.0 to 1.4 a contributor is a Dedicator as to the contribution unless they say otherwis… | 1.7 は組み合わせを本文で名指すので「外と読まれうる」は言えなくなる。代わりに、組み合わせる素材とその時点の限りを正直に書く。 |
| 351 | 1.9、2.6、8.1、16.2 | ACD-1.4, the version to be submitted, keeps the text described above.… | 提出版が 1.7 に替わり、「上に述べた本文」も 1.7 の説明になるので、文の両半分が偽になる。 |

## `EXAMPLES.md`（12）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 63 | 8.4, 8.1 | If a developer instead adds the feature to the Work itself, §8.4 directs the reviewer to a… | 足した機能を 8.1 だけで見るとする文は 1.7 に無い。改変した Work は 2.3(a) で見るが、「だけ」とは言えない。 |
| 147 | 9.4, 11.3 | If a distributor credits a named engineer with writing the entire module, §9.4 directs the… | 9.4 は 1.7 で削られた。6.3 は「Dedicator が作った等」の偽りだけを言うので、名指しされた技術者が Dedicator でなければ、1.7 に当たる文が無い。 |
| 321 | 1.4, 8 | The candidate also names patent claims and Moral Rights. For the company, trace its own ac… | Dedicator の定義は権利の種類を名指さず、適用した人かどうかだけで決まる。1.7 の Section 8 は免責の条なので番号も残せない。 |
| 363 | 9.3 | The wording of §9.3 is identical in both versions: each dispenses with determining which p… | 「identical」は誤りになり、1.7 には「whether the answer changes」の字も無い。判定が不要なことと、許諾が答えに依らないことは言える。 |
| 369 | 13.2 | Compare the frozen texts: §13.2 has identical wording on both points.… | 1.7 §8.1 の字は 1.0 と同じではなく、他人の権利を侵害しないことの不保証は NON-INFRINGEMENT の語と §6.1 で言う。保証が無いという結論は変わらない。 |
| 387 | 2.6 | The candidate says ACD itself needs no separate instrument to place a Contribution under i… | 「別の文書は要らない」「project governance に任せる」の文は 1.7 に無い。提出そのものが適用になり(§10.4)、告知の提示が要り(§1.11)、追加の条件は §5.4(d) の限度で求められる。 |
| 417 | 12.1 | Section 12.1 has the same wording in the two releases. Both limit the Dedicator’s waiver a… | 「same wording」は誤りになる。1.7 は放棄(§2.6)・不行使の約束(§2.5(c))・法の許す限度(§2.7)に分かれる。限度が掛かるという結論は残る。 |
| 435 | 1.3 | Both definitions of Work explicitly include metadata and turn on the material to which the… | 1.7 §1.2 は素材の例示を落とし、metadata の字が無い。「in any form and medium, including each separable part」で読むことになる。 |
| 441 | 1.8 | Both definitions apply to a part produced wholly or substantially by an automated system a… | 1.7 に Machine-Generated Material の定義は無い。§3.2 は「regardless of human direction, review or editing」と言い、selection も「in substantial part」も挙げない。 |
| 501 | 6.4 | The 1.4 clause frames the assurance in terms of enforceable claims and leaves subsistence … | 1.7 には「no enforceable claim arises」の文も「権利の有無はここで決めない」の文も無く、Result についての保証は §2.5(a) の不行使の約束と §4.1 の「条件も義務も課さない」に分かれた。 |
| 507 | 7.2, 2.7 | The candidate expressly limits that sentence to the Dedicator’s Covered Rights and refers … | 1.7 には抽出だけの条が無く、「repeatedly and systematically, without limit」の語も消え、抽出は §2.2 の許諾の列挙の中に在る（他人の権利は §6.1。1.7 の §2.7 は独立性の条で別の話）。 |
| 513 | 9.2 | Version 1.4 expressly ties its existing-freedom statement to that right; its next sentence… | 「権利が無ければ既存の自由に何も足さず何も引かない」の文は 1.7 に無く、残るのは §3.2 の「範囲内で存する権利はすべて覆う」と §8.1 の「権利の存在を保証しない」だけ。 |

## `FAQ-2.md`（10）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 99 | 13.1 | （§13.1 の無保証はこの句をどの版でも持たない —— 2026-11-24 に本文に当てて訂正。旧文は §13.1 も持つと書いていた）… | 1.7 §8.1 は "TO THE FULLEST EXTENT THE LAW PERMITS" で始まるので、「どの版でも持たない」は誤りになる(1.0〜1.5 の無保証条項には無く、1.6・1.7 に在ることを各本文で確かめた)。 |
| 171 | 11.3 | これはライセンスが課した条件ではなく、 虚偽表示がそれ自体として成立するという確認である（§11.3 *"This Dedication does not make a false… | "This Dedication does not make a false statement true." は 1.7 に無いので引用を落とし、§6.3 が約束と放棄の届かない所を示すだけだと書く。 |
| 179 | 9.4・10・11.3 | **Application (ACD-1.4).** A publisher knows who directed generation but omits a credit li… | §9.4 は 1.7 で削られた(CHANGES-ACD-1.7.txt の Removed の項)ので、指揮した事実が残るという条文の根拠は無くなり、虚偽の著作者表示も §6.3 が扱うのは Dedicator についてのものだけになる。 |
| 181 | 9.4・10・11.3 | **適用例（ACD-1.4）** 生成を指揮した人の名前が書籍に載っていなくても、その人が指揮したという事実は変わらない。§9.4 は、利用者に表示義務があるかを §10 に、著作… | §9.4 に当たる条が無いので、表示義務が無いことは §4.2、虚偽表示は §6.3 の範囲でだけ答える。 |
| 303 | §6.2 末文 | §6.2 の末文が *"does not purport to defeat a Reservation made by another rightsholder"* と述べ、… | 引いた字は 1.7 に無い（CHANGES-ACD-1.7.txt の 1.7-25 も、もう言わないと書く）ので、§3.1 自身の限りで答える。 |
| 306 | §6.3 | §6.3 自身も、他の権利者が自分の権利の行使として置いた Reservation については *"the Dedicator has no power to withdraw i… | 他の権利者の Reservation を名指して「撤回する力が無い」と言う文は 1.7 に無く、撤回を力の及ぶものに限る語から導くほかない。 |
| 361 | 11.4 | §11.4 は、ACD が及ぶのは Covered Rights・§8 の特許・§12 の人格権だと述べ、続く文で *"save that the covenants in Sec… | 「ほかの何にも及ばない」の文も、§5 の約束を外す但し書きも 1.7 には無い（CHANGES の 1.7-43）ので、引用は落とす。 |
| 425 | 16.2 | Within the scope of a broader notice, Section 16.2 recognises a narrower notice the Dedica… | 1.7 では、他のライセンスも条件も名指さない「すべての権利を留保する」表示では外れず、狭い通知は適用の時までに置かれたものだけが効き、条件を足すだけの通知も外さないので、この文の例が誤りになる。 |
| 430 | 16.2 | 適用するとき、その素材の隣に別のライセンスを名指す通知か、すべての権利を留保する表示を置く（§16.2 の「狭い通知」）。… | 「すべての権利を留保する表示を置く」という方法は 1.7 では効かず、従った人の素材が献呈に入るので、この案内は落とす必要がある。 |
| 432 | 6, 6.5 | §6 の約束が通知 1 つで外れる。自動化システムが判定できない許可は、学ばれるための作品にとっては許可でない、という §6.5 の理由にも反する。… | 機械学習の約束は §3.1 と §2.2 に移り、「判定できない許可は許可でない」という §6.5 の理由の文は 1.7 から除かれたので、本文の理由としては引けない。 |

## `FAQ.md`（11）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 22 | 1〜16 節の構成 | 条番号は特に断らない限り ACD-1.4 のもの（1.0 と 1.4 は 16 節の骨組みが同じで、多くの番号が一致する）。**1.0〜1.3 で答えが違う所は、各問の末の「前の版… | 1.7 は 10 節で 1.0〜1.4 と骨組みが違い、「多くの番号が一致する」は偽になる。直前の「ACD-1.4 の本文に当てて書き直した」は 2026-11-26 の記録なので残し、当て直した日を足す。 |
| 98 | 8.1, 8.3, 8.4 | Section 8.1 grants a licence under every patent claim you, as the Dedicator, own or contro… | 「請求項を留保しない」（§8.3）は 1.7 に無いので落とす。許諾は支配する請求項だけに及び、組み合わせと「教え・体現・抽出・学習」の基準が入る。 |
| 108 | 8.1, 8.4, 8.5 | **所有する請求項にはこの条件が掛からない**ので、すでに独占実施許諾がある場面でも、ACD の文面上は所有する請求項が射程に入る。受領者が先行する権利者にどこまで対抗できるかは、… | 1.7 の許諾は所有する請求項にも支配を求めるので逆になる。先に独占許諾した請求項は Dedicator の約束だけで、先行の実施権者は縛られない。A32 と ADOPTING.md も同じ点を直す必要がある。 |
| 191 | 15.1, 5.2(c) | **Application (ACD-1.4).** A recipient obtains an unchanged library from a mirror; a succe… | 「狭く読むと主張しない」約束は 1.7 に無い（CHANGES 1.7-33）。残るのは解釈の規則 9.1 と、その読みに基づいて権利を主張・行使すれば 2.5 の違反になることだけ。 |
| 191 | 5.2(c) | ACD-1.5, which this repository applied from 2026-12-04 to 2026-12-25, has no counterpart t… | 1.4 を基準に 1.5・1.6 の違いを断る文なので向きが逆になる。約束を持っていたのは前の版だという履歴に書き換える。 |
| 266 | 11.4 | Section 11.4 states the shape of the rights limit: the Dedication, in respect of the Work,… | "reaches nothing else" の文は 1.7 に無い（CHANGES 1.7-43）ので引用は落とし、及ぶ範囲は各条の字から述べる弱い言い方にする。 |
| 276 | 11.4 | （SELF-AUDIT §3zd が残る食い違いを記録）。… | この段は 1.4 の 11.4 で経緯が終わっており、そのままだと審査者が 1.7 に無い文を探すので、消えたことを足す。 |
| 312 | 8.3, 8.1, 8.4 | （ACD-1.4 は §8.3 で、§8.1・§8.4 の行為について、それらが及ぶ特許の請求項を留保しないと書く —— その逆）… | 「留保しない」と書く 8.3 は 1.7 で削られた。CC0 との対比は、許諾と不主張の約束がある事実で言い直す。 |
| 438 | §8.1・§8.5 | Section 8.1 grants a licence under patent claims the Dedicator **owns or controls**, and S… | 1.7 の §2.3 の許諾は、所有する請求項すべてではなく「支配する」請求項だけに及び、支配の定義は §1.7 に移って字も変わる。 |
| 442 | §8.1・§8.4・§8.5・§8.6 | A claim the Dedicator **owns** is granted without that test, so a claim already licensed e… | 結論が逆になる: 所有していても自由に許諾できない請求項は許諾されず、Dedicator 自身が行使しない約束だけが残り、先に独占的に許諾を受けた者は縛られない（E91 は 1.6 で閉じたので「そのままにした」も誤りになる）。 |
| 500 | 版の名指し | それまで出す版は ACD-1.4 のまま（2026-11-23〜12-04 は 1.4 を適用）。… | 「それまで出す版は 1.4 のまま」は切替えの日に偽になるので、期間を閉じた過去の記録に替える。 |

## `QUESTION-INDEX.md`（10）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 19 | 1.1, 1.10, 6.5, 8.3 | ACD-1.5 renumbers all but two clauses (1.1 and 1.10 keep their numbers), so a section numb… | ページの番号が 1.7 になると注意の向きが逆になる。ずれるのは 1.4 で引いたときで、1.6 では同じ番号に当たり、旧 §6.5・§8.3 の引用もこのページから消える。 |
| 52 | 2.6 | A contributor can itself be a Dedicator as to its Contribution (§2.6); those roles do not … | §2.3 の末段は、貢献だけで献呈者になった人の組み合わせの範囲を狭く定めるので、「別の種類の許諾者ではない」はそのままでは誤りになる。貢献になるには §1.11 の通知も要る。 |
| 59 | 11, 16, 10.5, 16.6 | §11 says no trademark right, but §16 makes the name carry meaning — which is it? \| **Both… | つなぎ目は §10.7 の 1 条になる。§10.1 を互いに名指す 6 条の網は 1.7 に無いので「six clauses ... one mesh」は落とし、条件でないと述べる 3 条を挙げるにとどめる。 |
| 73 | 4.2, 4.5, 5.2(b), 8.1, 8.4, 8.5（E87・E91・E94・E97） | Did fixing ACD-1.0 make anything worse in ACD-1.4? \| **In four places that we know of.** … | 「四か所」は 1.4 について数えた答えで、1.7 ではうち 3 つが閉じ、1.5〜1.7 の直しが新しく悪くした所は同じやり方で数えていない。数は落とし、狭くなった差の一覧を指す。 |
| 101 | §5.2(d) | are met by a covenant, not a grant: §5.2(d), for a use of the Work this Dedication permits… | 「データ保護法は入らない」は言えない。§2.5(d) は「any other claim」で、データ保護法の名は挙げないが届くと読め、known-limits の第 3 節 項 8 もそう扱っている。約束は Result の使用にも及ぶ。 |
| 104 | §7.1, §7.2, §2.7 | §7, in the Database Directive's own vocabulary: §7.1 makes a sui generis database right, t… | データベース権の独立の節と、引用の語「repeatedly and systematically, without limit and without condition」は 1.7 に無い。権利は §1.6 が名指し、抽出と再利用は §2.2 が許諾する。 |
| 119 | §2.8, §8.1, §1.4 | **If the Dedicator is a company that is merged into another, ACD-1.4 does not settle wheth… | 1.7 は「決めていない」ではなく、存続会社は承継だけでは Dedicator にならず、自分の特許は許諾されないと語で決めた。受け手に狭い変更なので、そう書く（変更一覧 1.7-47）。 |
| 120 | §4, §8, §14, §13, §15.2 | The licences of §4 and §8 do not depend on §14. §13 has no such words of its own and relie… | 「§13 にはその語が無い」は 1.7 では誤りで、§8.1 は「TO THE FULLEST EXTENT THE LAW PERMITS」で始まる。この弱点は消えるので、文を落として替える。 |
| 122 | §11.4, §8, §12, §5, §2.7, §2.8 | **No, and §11.4 says so in terms.** It reaches the Dedicator's Covered Rights, the §8 pate… | 「It reaches nothing else」は 1.7 から消え（変更一覧 1.7-43）、他人の権利に触れないという文には §2.3、§2.5(d)、§7.2 の例外が 3 つ付いた。無条件の「No」は言えない。 |
| 127 | §16.1 | §16.1 — its notice says to write LicenseRef-ACD-1.4 while ACD-1.4 is not on the SPDX Licen… | 1.7 の見本は「未登録の間は」と言わず、SPDX の行に LicenseRef-ACD-1.7 だけを書く。適用は、通知を付けて公に、または守秘義務の無い相手に出したときに起きる。 |

## `REASONS-1.0-TO-1.4.md`（14）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 18 | 前文 | ### Preamble… | 1.7 に前文は無く、引用した「without conditions」「three places」「Section 3 surrenders the Covered Rights」はどこにも無い（中身に当たるのは 2.1・2.2・2.5・4.1 と、及ばない権利を言う第 6 節）。 |
| 182 | 6.5 | ### Section 6.5… | 機械学習の節を置く理由を述べた条は削られた。1.7 の 6.5 は「Section 6 は条件を課さない」という別の条。 |
| 205 | 8.3 | ### Section 8.3… | 「届く請求項を何も留保しない」という文は削られ、6.1 が、字の外に黙示の特許許諾は無いと述べる。 |
| 229 | 9.1 | ### Section 9.1… | 「作品は機械生成物から成り得る」という言明と「自動システムが作ったコードを含む」の字は無く、3.2 がそういう部分の扱いだけを述べる。1.7 の 9.1 は解釈の条。 |
| 239 | 9.4 | ### Section 9.4… | 「出所の事実を否定しない」という条は削られ、6.3 が扱うのは Dedicator についての虚偽の表示だけで、著作者についての虚偽一般ではない。 |
| 412 | 6.5 | Section 6.5 says this *"for the purposes of a work meant to be learned from"*.… | 1.4 の 6.5 の理由の文は 1.7 で削られ、1.7 の 6.5 は条件を課さないという別の文なので、版を書かないと読み手が無い字を探す。材料を特定する約束そのものは 1.7 の 10.4 に在る。 |
| 775 | 14.1, 14.2 | **1.4#81** — Section 14.2 now opens "Subject to Section 14.1, where applicable law does no… | 「除外できない責任は法の許す限り制限する」という文は 1.7 に無く、8.2 は制限の外に置く責任を (a)〜(c) で名指しする。故意・重過失・過失による死傷・詐欺は、法がどうあれ制限の外になる。 |
| 784 | 15.2 | **1.4#84** — Section 15.2 now says that a provision that cannot be reformed "is to be trea… | 1.7 は「is treated as severed」「The rest remains fully effective everywhere」と言い切る形で、1.4 が避けた断言に戻っているため、785 行の理由を 1.7 の説明には使えない。 |
| 787 | 12.6, 15.2, 12.2 | **1.4#85** — Section 12.6 now says that the invalidity "is to be treated as affecting no o… | 人格権だけの無効条項は 1.7 に無く、9.2 の一般規則が受ける。その 9.2 の後半は解釈の指示ではなく言い切りなので、788 行の理由は当てはまらない。 |
| 793 | 2.6, 6.5, 14 | **1.4#87** — Section 2.6 now states in a sentence of its own that "Section 6.5 states why … | 引用された文も、それが指す 1.4 の 6.5（機械学習の節を置く理由）も 1.7 には無い。1.7 の 6.5 は別の主題なので、番号のままだと読み手を違う条へ送る。 |
| 832 | 9.2 第 3 文・11.4 | The added words write into Section 9.2 the limit Section 11.4 already sets (*"It reaches n… | 「a right that this Dedication reaches」は「every right within its scope」に替わり、根拠に引いた 11.4 の「It reaches nothing else」は 1.7 に無い。 |
| 845 | 8.1・8.4・8.5 | A claim the Dedicator owns is therefore licensed even where another agreement forbids it, … | 1.7 の許諾は支配する請求項だけに届き、所有するが自由に許諾できない請求項は 2.5(b) の約束だけになる。 |
| 849 | 4.1・5.2(b)・8.1/8.4/8.5 | In our reading, not a lawyer's, the wording the four rows point at costs a recipient nothi… | 「E91 は受け手に多く残す」は 1.7 では逆になり、引いた 4.1 の字も 1.7 に無い（2.2 は「all Covered Rights for any purpose, in any form」）。 |
| 849 | 5.2(b)・8.1/8.4/8.5・4.5・4.2 | The ACD-1.7 draft, which is not frozen, closes E87, E91 and E97 in its words (Sections 5.4… | 「草案で、凍結していない」が誤りになる（条番号は 1.7 の字で確かめ、正しい）。 |

## `REVIEWERS.md`（9）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 24 | 全体 | and the base of [REDLINE-1.0-TO-1.4.txt](REDLINE-1.0-TO-1.4.txt), which shows every change… | 1.0 から 1.7 への赤線は無いので「全部の変わった語を示す」とは言えない。その日までに赤線を作れば、元の文の版の名だけ替えて残せる。 |
| 99 | 1.7, 1.8 | *Computational Use* and *Machine-Generated Material* are new, and name what ACD adds.… | Machine-Generated Material は 1.7 の定義語でない（§3 の見出しと §3.2 の説明だけ）。代わりに Result と Covered Material と Patent Claims が定義された。Covered Material は「Covered は権利の名」という直前の文の例外なので断る。 |
| 125 | 6.4 | §6.4 of ACD-1.4, in a sentence that opens *"To the fullest extent the law permits"*: *"You… | 引用した 2 文とも 1.7 に無い。モデルと出力について言えるのは、条件が無いこと（§4.1）と権利を主張しない約束（§2.5(a)）で、権利の有無を決めないという文は消えた（CHANGES の Removed の一覧）。 |
| 193 | 8.1, 8.4, 8.5 | The no-breach, no-payment test defines control; owned claims remain a separate branch.… | 1.7 の許諾は献呈者が control する請求項だけに届き、持つだけの請求項は約束（§2.5(b)）に移った。結果物の因果の字も狭くなった。 |
| 197 | 6.4, 9.2 | Otherwise a sentence about absent copyright could appear to negate a patent grant or anoth… | 「no enforceable claim arises」の文も「adds nothing」の文も 1.7 に無いので、その 2 文を今の字として引けない。同じ問いには §2.5(a)・§2.7・§3.2 で答える。 |
| 210 | 全体 | so a section number from this page, looked up in the applied text, usually lands on a diff… | 頁が 1.7 を引けば、1.6 と 1.7 の条番号は同じ 55 個なので、適用中の本文でも同じ番号に当たる。違うのは字のほう。前の行の「it now applies ACD-1.6」は、適用する版が替わる時だけ直す。 |
| 286 | 8.2 | §8.2 says the absence of retaliation *"follows from the structure of this Dedication rathe… | 報復条項が無い理由の文は 1.7 で削られ、残るのは終わらないという定め（4.1）だけなので、引用は落とす。 |
| 296 | 無い（1.4 全体についての文） | every Dedicator uses the same terms, and none of the terms on the Work names or sorts Dedi… | 2.3 の末段が、寄稿だけで適用した Dedicator の特許許諾を狭くしており、Dedicator を分けるので、後半は落とす。 |
| 336 | 4.5 | from defects still present in frozen 1.4 and changes proposed for a later version. For exa… | 4.5 の第 2 文（Nothing here limits ...）は 1.7 に無いので例として使えない。1.7 に残る割れ（2.2 の adaptation・E94）に替える。 |

## `SUBMISSION-MATERIALS-CASE.md`（4）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 19 | 3.1・8.1・8.3 | ACD は法が許す限りで公有化の効果を持たせながら（§3.1）、§8.1 で特許を許諾し、§8.3 で、その行為について特許の請求項を留保する読みを本文に置かない（*"Nothin… | 1.4 §8.3 の文は 1.7 から消えたので引けない。支えは 2.3 の明示の許諾と 2.5(b) の約束だけになり、6.1 は黙示の特許許諾を否む。 |
| 42 | 2.3, 5.2(b) | §2.3 は受諾の行為を求めず、§5.2(b) は *"click-through"* による条件も否定する（1.4 草案は商標・名の権利に基づく義務（T104）と、写しの提供かサ… | "click-through" の語は 1.7 に無く、除外は 5.4 の (a)〜(d) の 4 つと 5.5 になったので、「だけ」も「どちらも受諾の手順を求める形ではない」も言えない。 |
| 45 | 全体（表の版） | **出す版を 1.7 か 1.8 へ替える日（2026-12-22・issue 10574）**: 上の表は 1.4 の条番号と逐語で書いてある。替える日は、SUBMISSION-… | 替える日のための予告で、表を 1.7 に当て直した時点で「1.4 の条番号と逐語で書いてある」が偽になるので、当て直しの記録に替える。 |
| 53 | 8.1（2.6・2.8） | 基準にいちばん近いのは、特許の許諾が狭く読める 3 行のうち、審査者が同じ形を論じたことのある 2 行である（残る 1 行の E112 は、合併した会社が自分で持つ特許が入るかの割… | E89 の語は 1.7 に無く、E95 の組み合わせは 2.3(a) と末の段が名指すので、2 つとも割れではなくなる。ただし寄与者の特許許諾には外に残る場合が 2 つある。 |

## `SUBMISSION-MATERIALS-DECIDERS.md`（3）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 20 | 前文 | **前文は条件を含まない**… | 1.7 は前文を持たず 1 条から始まるので、この項は当てる対象を失い、有利な理由としては落とす。 |
| 20 | 前文 | 1.4 の前文は見出しで *"PREAMBLE (informative; not part of the operative terms)"* と断り、受け手に何も求めない。… | 引用した見出しの語は 1.7 のどこにも無く、審査者は無い語へ導かれる。 |
| 20 | 前文 | 前文は法の状態について言い切る文を持ち、その正しさは条件の有無とは別に問われうる（ACD-1.0.against-2.md #295）。… | 法の状態を言い切る前文が消えたので、この逆側も 1.7 には当たらない。 |

## `SUBMISSION-MATERIALS-DEVICES.md`（4）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 25 | 16.4・16.5 | \| §16.4・§16.5 \| *"so that each name and identifier in this family continues to denote on… | 目的の文は 1.7 に無い。仕組み（族の名と識別子を改変した本文に使えない、Steward の新しい版は使われたことの無い番号に限る）だけが残るので、理由は本文の外の説明として書く。 |
| 74 | 5.2(b)・5.2 の末の段 | **「だけ」は 1.6 では言えない。** 付随の手段の約束（5.1）の除外は 2 つから 4 つになった。… | 「商標・名と支払いだけを除く」は 1.7 でも言えず、5.4 の 4 つのほかに 5.5 の 2 つも 5.1 に掛かる。 |
| 91 | §7.2 | **この文は 1.5 で消え、1.6 草案にも無い**… | 「全部または実質的な部分を、繰り返し体系的に、限りなく」と許す文は 1.7 にも無いので、左の列の引用は落とすしかない。 |
| 137 | §8.4・§10.1・§7.2（REVIEWERS.md の表） | 外向きの英語（REVIEWERS.md ほか）は 1.4 の語のままで、この節では動かしていない。… | 出す版を替える日に英語の面も 1.7 へ替えるので、この文は残せず、替えていなければ審査者を提出した本文に無い語へ送る。 |

## `SUBMISSION-MATERIALS-GAPS.md`（4）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 18 | 前文・6.5 | 機械が判定できる許諾（PREAMBLE・§6.5）… | 前文も §6.5 も 1.7 に無いので、機械が判定できることを本文が約束しているとは言えず、提出者の説明として書くしかない。 |
| 19 | 6.5 第 1 文 | §6.5 の第 1 文が自分でそう述べる（1.0〜1.2 は… | 重なりを自分で認める文は 1.7 に無く、§2.2 の includes の語から読むことになる。 |
| 19 | 6.1・6.5 | §6.1 が足す作用はさらに小さい。§6.5 の理由（許諾があるかを機械が判定しなくて済む）は、どの法域でも同じに効く… | 理由の文は本文から消えたので、本文の引用ではなく提出者の動機として述べる。 |
| 23 | 8.1・8.4 | §8.1 の *"as made available by the Dedicator"* は同じ形だが、§8.4 のモデルと出力への伸びはその外にある。… | 引いた語は 1.7 に無く、UPL の狭めた形と同じだとは言えないので、違う形として述べる。 |

## `SUBMISSION-MATERIALS-OBJECTIONS.md`（7）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 20 | §2.3（擬制する語が無いこと） | 本文は受領者に同意を擬制する語も持たない:… | §4.2 が、法が承諾を要する限りで取消不能の申込みとなり、許された行為が承諾になりうると述べるので、「擬制する語も持たない」は落とす。申込みが要るものとして挙げるのは許諾・同意・放棄・不行使の約束で、保証の否認は挙がっていない。 |
| 28 | §6.5 | §6.5 の理由は、1.4 草案で *"silence on this subject leaves it to be inferred whether this is permi… | 理由を述べる §6.5 は 1.7 で外され、2 つの引用はどちらも本文に無い（CHANGES-ACD-1.7.txt の Removed）。 |
| 28 | §6.5 | 提出の文と審査の返信で 1.0 の文を引くときは、この替えを併記する。… | 替えた後の 1.4 の文も 1.7 には無いので、併記する中身が変わる。 |
| 31 | §1.3 | §1.3 は source code / object code から始まり、… | 1.7 の定義は source code / object code から始まらず、CAL の「定義が狭く書けている」という答えの形も使えない。 |
| 32 | 全文（語数） | **題名からの数が GPL-3.0 を下回ったのは、閾値のために削った結果ではない**:… | 1.7 の草案には GPL-3.0 の題名からの 5,644 語を上限に置いた（議題 114）ので、閾値と無関係だとは 1.7 について言えない。 |
| 34 | 8.3 | 直接・間接・均等のどれかを外す語は無く、§8.3 はそれらの行為について、届く請求項を留保しないと述べる。… | §8.3 の「留保しない」は 1.7 で削られ、§6.1 が特許の許諾を字の範囲に限り、黙示の許諾を否定する。 |
| 41 | 4.1, 6.1, 6.5 | 要る所では §4.1 が既に与え、§6.1 はそれを語で言う（§6.5 が自分で認める）。… | 1.7 は 6.5 を落としたので「本文が自分で認める」は言えず、許諾と Computational Use の明示はどちらも 2.2 の中に在る。 |

## `SUBMISSION-MATERIALS.md`（18）

| 行 | 1.4 の条 | 元の字の頭 | なぜ言えないか |
| :-- | :-- | :-- | :-- |
| 21 | 無い（版の名・合議の記録） | 提出対象の印は 2026-11-23 から確定した ACD-1.4（ACD-1.0.submission.md の SUBMISSION-TARGET・5 人の合議 5 / 0 /… | 「2026-11-23 から」と「5 / 0 / 0」は 1.4 を選んだ合議の記録で、1.7 へ替える合議のものではないので、版の名だけを替えると嘘になる。 |
| 21 | 無い（1.4 の投稿の状態） | いま（2026-11-25）は投稿の記録が無いので「窓が始まっていない」で止まる。… | 「いま」は 1.4 についての 2026-11-25 の状態。替える日に 1.7 の投稿の記録がまだ無ければ同じ理由で止まるが、日付と版を書き直し、道具を回して確かめる必要がある。 |
| 21 | 無い（出す版の予定） | （2026-12-13 注: 本申請は 1.7 か 1.8〔2026-12-21 まで「1.6 か 1.7」・議題 136〕 なので 1.4 の差は出さない —— §0 の冒頭と … | 「1.7 か 1.8」という未定の予定は、出す版が 1.7 に決まった日に古くなる。残すと、同じ段の「提出対象は 1.7」と食い違って読める。 |
| 29 | 無い（1.4 は 1.0 と条ごとに対応する） | redline は投稿の日に python3 .github/scripts/make_redline.py LICENSES/ACD-1.0.txt LICENSES/ACD-<… | <出す版> に 1.7 を入れるとこの道具は止まるので、命令ごと落とし、渡せる物を先に書く。 |
| 31 | 第 6 条（機械学習）・第 8 条（特許）・第 9 条（機械生成物） | 新しい記述子に入れる項目（E10 の key と §9 —— 記述子の clause 参照が §6・§8・§9 を全部含むことを Check 451e が求める）は ACD-1.4… | 3 つの gap は 1.7 では第 2 条と第 3 条に在り、§6・§8・§9 を引いても gap を引いたことにならない。検査の実装もまだ 6・8・9 を固定で求めている。 |
| 31 | 無い（1.4 の記述子） | 記述子の下書きと 1.3 からの差は同じ file の「確定前検証（段 7）」にある。… | 指しているのは 1.4 の記述子の下書きで 1.7 には使えない。節も 2026-11-24 に ACD-1.4-CHANGELIST-VERIFICATION.md へ移っている。 |
| 95 | 全文（1.0 → 1.4 の語の redline） | \| 1.0 からの redline \| **既に LICENSES/REDLINE-1.0-TO-1.4.txt に在る**（凍結した 2 本の本文から make_redlin… | 1.7 には 1.0 からの語の redline が無く、在るのは効果の差の一覧だけなので、「求めた形と合う」とは言えない。 |
| 95 | 全文（1.0 → 1.4 の語の redline） | この redline は条ごとに並べたうえで条の中を語単位で差を出す（[-…-] と {+…+}）ので、語の差の求めにそのまま当たる。1.5 以降は条の番号を付け直したので、1.0… | 語の差の求めに当たるものが 1.7 には無く、「下の 1.6 の行」という指し先も今の §0e には無い。 |
| 98 | 全文（1.0 → 1.4 の理由） | **[REASONS-1.0-TO-1.4.md](REASONS-1.0-TO-1.4.md) に作った**（議題 62・2026-12-03 に、投稿の日を待たずに作ると決めた… | 英文の理由の冊は 1.4 までしか無く、1.4 から 1.7 への理由は日本語の CHANGELIST にしか無い。 |
| 106 | §2.8・§8.4・§8.6・§11.4・§12.4 | 作用の文は残し、理由だけを外した（Chestek 氏の… | 1.7 では同じ条の作用の文も変わっているので、「作用の文は残し、理由だけを外した」とは言えない。 |
| 107 | §8.1・§8.4・§6.4 | \| §8.1 は *"derived from"*、§8.4・§6.4 は *"resulting from"* \| 語の違いで §8.1 が狭まった \| 2 つの許諾の対象… | 1.7 では 2 つの許諾が §2.3 の 1 つの許諾の (a) と (b) になり、"a grant in its own right" の句は無い。 |
| 110 | 全文（redline） | **redline は添付せず、リポジトリの URL で示す**… | 1.7 には示す redline が無いので、URL で示すのは効果の差の一覧になる。 |
| 110 | 全文（redline） | redline は URL で示す**。AI が書いた表… | 同じ行の 2 つ目の redline の指示で、1.7 では差の一覧に替わる。 |
| 147 | 無い（適用の事実） | 1.4 は 2026-12-04 から適用していない… | 出す版が 1.7 になると、1.4 を適用していないことは出す版の利用者の数の説明にならない。いまの root の LICENSE は 1.6 を名指すので、1.7 の適用の有無で書き分ける。 |
| 213 | 全体（80 条・第 1〜16 条） | また想定問答は 1.0 の条番号で書かれていて、1.4 で番号の動いた条は当て直しが要る（確定の日の prepare_version_freeze.py --report）。… | 「番号の動いた条だけ当て直す」では足りない: 1.4 の 80 条のうち 1.7 でも対応先が同じ番号なのは 1.1 と 1.10 だけで、第 11〜16 条は 1.7 に無い。想定問答も 1.0 と 1.4 の番号が混じる（boilerplate の冊の版の注は 1.4 の番号と述べる）。 |
| 219 | §8.4（E6） | 直さないのは E6 だけである… | 1.7 草案の冒頭は、開いているものとして E6・E10・E94・E106 (ii)・E107 を挙げる。errata の冒頭も E94 と E107 を「調べて直さないと決めた」と書くので、E6 だけと答えると偽になる。 |
| 220 | 全体（特定の条なし） | このリポジトリは 2026-12-25 から ACD-1.6 を適用している（2026-12-04 から 2026-12-25 までは ACD-1.5… | 同じ行が「申請時は出す版を適用する」と書くので、1.7 を適用した後は「1.6 を適用している」が偽になる。root の LICENSE が実際に 1.7 へ替わったことを確かめてから替え、替わっていなければこの文は残して「出す版の利用者は 0 件」と書く。 |
| 220 | 全体（特定の条なし） | 本申請には後の 1.7 か 1.8〔2026-12-21 まで「1.6 か 1.7」・議題 136〕 を出し、それまで出す版は 1.4。… | 出す版が 1.7 に決まり、「それまで出す版は 1.4」は過去の状態になる。 |
