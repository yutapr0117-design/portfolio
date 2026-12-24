---
file: LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING-2.md
audience: ai, human (提出者), 監査人, 第三者全般, OSI license-review participants
last-updated: 2026-12-24
reachable-via: README.md
canonical-ref: LICENSES/ACD-1.6-LEGAL-HOLES.md (本冊 —— 型・状態の語・範囲の規律・読みの段はそこに) / LICENSES/ACD-1.6-LEGAL-HOLES-REMAINING.md (残る行の 1 冊目・LH-140 まで)
---

# ACD-1.6 草案の法的な隙と矛盾の台帳 —— 残る行の 2 冊目（束 L・議題 81・議題 147）

**なぜ分けたか**: 残る行の 1 冊目（`ACD-1.6-LEGAL-HOLES-REMAINING.md`）が Check 495 の byte の advisory（200,000）の手前に来た（2026-12-23・49 行・約 199,700 バイト）。49 行は全部「残る」で、閉じた冊へ移せる行は無かった。議題 147（2026-12-23・5 人の合議）で、**LH-141 から後の新しい「残る」の行をこの冊に置き、1 冊目の行は動かさない**と決めた（移した行は 0）。開いている行と、型・状態の語・範囲の規律・読みの回の表は本冊に在る。Check 504 は 5 冊を合わせて数え、同じ LH が 2 冊に在れば拾う。冊どうしの番号の範囲は重ならない（1 冊目は LH-140 まで・この冊は LH-141 から・`_lib_legal_holes.misplaced_rows` が照らす）。

**戻すとき**: 残る行が当て直しで開いたら、行を本冊へ戻す。語で閉じた行は閉じた冊（LH-60 まで `ACD-1.6-LEGAL-HOLES-CLOSED.md`・LH-61 から `ACD-1.6-LEGAL-HOLES-CLOSED-2.md`）へ移す。

## 1 冊目の行への注（議題 154・2026-12-23）

1 冊目（`ACD-1.6-LEGAL-HOLES-REMAINING.md`・LH-140 まで）の行への訂正と当て直しの注は、1 冊目の行には足さず、この節に置く。1 冊目が Check 495 の byte の advisory（200,000）の手前に在るからである（2026-12-23・199,991 バイト）。

- **形**: 段落の頭に「**LH-<n> への注（<日付>・<書いた人>）**」を置く。表の行にしない（行頭を「| LH-」で始めると、Check 504 が行として数える）。
- **外向きの冊への効き**: 注が行の記述を変えるなら、注の頭に「known-limits §N の M に効く／効かない」を書く。効くなら、同じ PR で `ACD-1.6.known-limits.md` を直す（開示の一覧は行から作るので、注だけでは外向きへ流れない）。
- **この節に置かないもの**: 1.7 の採用の印（引用の直後の「〔1.7 草案（G・組）: …〕」）は、行の語が草案で変わった記録なので、1 冊目の行の中に残す。印で 1 冊目が advisory を越えた日には、その日のうちに、印でない古い段（当て直しの注など）をこの節へ移す。1.8 の採用の日に測り直す（議題 154 の本文の条件）。
- **逆側**: 注が行から離れるので、1 冊目の行だけを読む人は訂正を見落とす。1 冊目の頭の 1 行と、下の一覧と、道具の「注あり」で手当てするが、行の中の注より弱い。

**注の在る LH**: LH-8・LH-9・LH-10・LH-61

**LH-8 への注（2026-12-24・Claude Duet・issue 16864）**: known-limits §3 の 3 に効く（同じ PR で直した）。3 つ。(1) 1 冊目の行の法域の欄は DE・FR・UK・US・JP で、登録の 4 法域（韓・伯・豪・印）は写しの在り場所だけを LH-69 の欄へ送っている。LH-69 は登録の道を語で開いて閉じた行なので（T248・草案 7.6）、**登録しない許諾が負ける**という残りはこの行だけが持つ —— 開示の一覧は 5 法域だけを名指し、採用者の頁（`ADOPTING.md`）が韓・伯・豪・印・英を条番号で名指すのと食い違っていた。一覧を 4 法域と登録の条まで広げた。`ADOPTING.md` には仏（L613-9）と独（PatG 15 条 3 項）が無かったので足した。(2) 一覧は「譲渡の後に初めて行為する利用者は新しい権利者に対して許諾を持たないかもしれない」と書いていたが、2.4 は議題 87 と 123 から許諾が *"from when the Dedicator applies this Dedication, even without prior receipt or action by that person"* に全ての者に在ると言う。残るのは承諾を要する法（LH-70 の法の層・known-limits §3 の 20）だけなので、そう分けた。(3) 登録が決める法（韓・伯・豪・印）と、登録が無くても後の者が知っていれば負けない法（英 33 条 1 項・仏 L613-9）を分けた。**逆側**: 不利な法が 4 つ増えて見える。ただし登録しない非排他の許諾一般の弱さで、承認済みの Apache-2.0 の特許の許諾も同じ登録の下に在る（我々の読み）。印の 69 条 5 項は証拠の規則で、後の権利者に負けると直に言う条ではない。韓と豪の写しは現行より古い。米 261 条が非排他の許諾に及ぶかの判決は読んでいない。行の状態は変えない。

**LH-9 への注（2026-12-24・ドシエ）**: known-limits の「Contributions deemed by a notice」の項には効かない（行の記述は変えない・材料の追加）。掲示でみなす寄与について、起草者の側の古い文が在る（`ACD-1.0.review-readings-13.md` §1.598）。Lawrence Rosen 氏（2004-09-10・役の署名なし・法的助言ではないと書く）は、サイトの掲示で投稿物を自分の財産にするという条項について [*"Do I think he'll be able to enforce an implied and unexecuted IP assignment"*](rounds/2004-09-license-discuss-rosen-ownership-not-transferred-by-disclosure-observed.txt#L33-L33)（*like that one? No.* と続く）と書いた。投稿で非独占の許諾を与えるという掲示には [*"Such a notice is probably not even needed."*](rounds/2004-09-license-discuss-rosen-ownership-not-transferred-by-disclosure-observed.txt#L53-L53) と書いた。Dedication は許諾だけでなく放棄と約束を含むので、許諾の部分は後者に、放棄の部分は前者に近い（我々の読み）。**逆側**: 「要らないくらい」は、頼まれずに送られた情報を使うことについての文で、権利の放棄を掲示でみなすことには触れていない。有利な半分だけを取れない。一般の答えで、どの法域の法かも言っていない。

**LH-10 への注（2026-12-24・Claude Duet）**: known-limits §3 の 5 に効く（同じ PR で直した。§3 の 2〔LH-7〕には案内の句だけを足した）。3 つ。(1) 1 冊目の行は、法源の欄に独・伯・コロンビア・エクアドルの写しを結んでいるのに、法域の欄が FR だけで、開示の一覧も仏だけを名指していた。一覧を行に合わせて 6 法域にした。(2) ベルギーは、行が Muse の照合とだけ書き、写しを名指していない。写しは 2026-12-03 から在る —— 改正前の [*"la cession des droits concernant des formes d'exploitation encore inconnues est nulle"*](rounds/2026-12-03-be-cde-xi167-pre-2022-dekamer-2608-001-coordination-snapshot.txt#L16-L16) に、2022 年の改正法が [*"ou l’octroi d’une licence"*](rounds/2026-12-03-be-loi-2022-06-19-art4-5-xi167-dekamer-2608-007-snapshot.txt#L19-L19) を挿入した（現行の統合本文と官報の公布文は照らしていない・`ACD-1.0.jurisdictions-3.md` のベルギーの段）。許諾を名指して無効とする点で、撤回できるとする独より強い。(3) 行の案と状態の欄が引く *now known or later devised* は採用の前の語で、いまの草案の 2.2 は *"by any present or future means"* である。働きは同じで、状態は変わらない。**逆側**: どの法も著作者の授与一般に当たる規定で、全部の利用を許す承認済みのライセンスにも同じに当たるので、ACD だけの弱さではない。独の撤回権が誰にでも無償の許諾に及ぶかは条文が答えない（`QUESTIONS-FOR-COUNSEL.md` 問い 1。OSS の著作者にも及ぶと書く注釈書を別の AI が読んだという記録と、実務上の重要性はまだ無いという同書の留保は `ACD-1.4.clause-reference.md` の 4.2 の行 —— 我々は未読）。献呈の時に知られていた利用（我々の読みではモデルの学習を含む）は、どれの外でもある。伯の 49 条 V 号の主語は譲渡（*cessão*）で、許諾に及ぶかは分けて読む。状態は「残る（語で閉じない）」のまま。

**LH-61 への注（2026-12-24・Claude Duet）**: known-limits §3 の 16 に効く（同じ PR で直した）。1 冊目の行が書いていない残りが 1 つ在る —— 5.2 の授権は *"for the purpose of any use that this Dedication permits or purports to permit"* の限りで働き、手段の向こうの別の物に届くための回避は授権しない。1 文目の約束（回避の禁止の法を持ち出さない）にはこの限りが無いが、献呈者が自分の別の素材に掛けた手段には届かない（5.5(b)）。だから 1 つの手段が Work と別の素材の両方を包むとき、別の素材のための回避には献呈者がなお異議を言える（Work を使うのに要る分は 5.6 の放棄が開けておく）。それ以外で残るのは、権利者の許しが要件を外す法（行の「写しで当てた」の 4 法域）の下での、第三者の請求と刑事である（我々の読み）。**逆側**: 限りの費用は小さい。2.2 は *"for any purpose whatsoever"* で、use は 1.12 により 2.2 と 2.3 の挙げる行為を全部含むので、Work そのものの利用で外に落ちるものは見つからない。承認済みの GPL-3.0 §3 も、放棄を [*"to the extent such circumvention is effected by exercising rights under this License"*](rounds/2026-12-10-approved-licences-licensor-non-assertion-recount-spdx-snapshot.txt#L33-L33) に限る。限りを外す案は立てない —— 目的を問わず授権すると、Work でない物に掛けた同じ手段の回避まで許す読みが立つ（5.6 が *as to what is the Work* と限った理由と同じ）。状態は「残る（語で閉じない）」のまま。

| LH | 型 | 条（1.6 草案） | 隙 | 発見元（型・読み） | 法域 | 一次の法源 | 案 | 状態 |
|---|---|---|---|---|---|---|---|---|
| LH-141 | L4 | 2.5(d) 末文 ↔ 2.5 柱書・2.5(a)・7.2(b)・7.5 | 2.5 の柱書は *"not to authorise or assist any other person to assert or exercise against You"* と約束し、(d) の末文 *"Paragraph (d) reaches only a claim that the Dedicator holds or controls, or that another person holds through the Dedicator."* は、献呈者を通じて他人が持つ請求を約束の内に入れる。献呈の前に、自分のパブリシティなど (d) の種類の請求を他人に独占的に許諾していた献呈者は、その許諾が続くかぎり、献呈した時点から約束に反すると読める。(a) には、献呈の前に管理団体に委ねた権利を外す文（*"Paragraph (a) does not require the Dedicator to withdraw a right from, or to act against, a collective management organisation to which the Dedicator assigned or entrusted it before applying this Dedication"*）と、団体を示す約束が在るが、(d) には無い。受け手は、その被許諾者から請求を受けうるのに、その存在を知る手段が無い。2.2 と 2.3 の許諾は変わらない。割れは 1.5 から在る（1.4 の 5.2(d) は *"rights of this kind held by any other person are untouched"* と外に置いていた） | Claude Duet（issue 12435・PR 12436・2026-12-23・SELF-AUDIT の 3s の追記）と本文の試作の下書き（2026-12-23）・読みの回の外（MEDIUM の案 —— LH-92 と同じ型） | 全般（パブリシティ・人格に関わる請求を独占的に許諾できる法域） | 写しは無い（独占的な許諾を受けた者が自分の名で請求できるかは法域ごとで、当てていない） | 1.7 か 1.8 の試作へ（本文の役）: (d) の末に、献呈の前の独占的な許諾の相手に対して動くことを求めない文と、その相手を Work に添えて示す約束を足す（(a) の形をなぞる +47 か、短い +37）。**逆側**: (1) 受け手は守られない —— 知る手段が加わるだけで、被許諾者の請求は残る（(a) の管理団体と同じ）。(2) 示す約束は私的な契約の相手を公にさせ、採用の費用になる。(3) 場面は狭く、決める側の前例は 0。(4) 献呈の後の取得に限る形は、受け手の保護を下げるので採らない | 残る（政策で残す: 語で閉じうるが、1.6 の本文は門の読みのために固定 —— 議題 159 で 1.6 では残すと決めた。閉じる語は 1.7 か 1.8 の試作へ） |
