# ATLAS17 の手書きの冊（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-27）／元の zip の sha256: `31ffe41b2f881055…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-A.md](READINGS-A.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACD 1.7　先に判断する25組

各項は未採用の検討案。英語部分は根拠を照合するための材料。最初の1組の任意差分は別ファイル。

### ATLAS17-0001　モデルの特許を説明する二つの抜けを補う

1.7用の注記は教示と学習だけを例示している。原作に実装されているが、学習せずに抽出された特徴が説明から落ちる。

#### 1.7を説明するための英文案

An implementation of a method in the Work can matter even if the Work never describes the method in prose. Extraction from the content can matter without training. Test the particular feature against all four routes in §2.3(b), then check the claim and the Dedicator's control separately.

#### 確認例

推論コードに実装した処理、表から抽出した規則、混合学習、単なる選抜を別々に試す。行為そのものによる侵害の仮定も明記する。

「教えた」が実装を含むという読みでも、抽出という経路の説明が残る。

[ACD-1.0.submission-reference.md L67](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L67)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)　→　[1.7 §1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.7 §2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L216-L255)

---

### ATLAS17-0002　新設の根拠を一件の取引で検証する

特許があることと、モデルの売り手にも明示の許諾が必要なことの間に証拠が要る。

#### 1.7を説明するための英文案

Take a sale of weights without any copy of the source. Identify the specific feature, the act alleged to infringe, the claim the publisher can license, and the link between that feature and the released code. Record whether the seller actually needs both a grant without a notice condition and protection from termination on suit.

#### 確認例

要望した当事者、公開できる技術的資料、既存条文で困った事実を一件分そろえる。現状は仮説として表示する。

名称の明示だけが差なら、既存許諾の説明を改善すれば足りる可能性がある。

[ACD-1.0.submission-reference.md L38–44](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L38-L44)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425) ・ [1.4 §10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L471-L473) ・ [1.4 §8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L397-L405)　→　[1.7 §1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)

---

### ATLAS17-0003　UPLの通知が実際に発生する配布を分ける

ライセンスに条件があることだけでは、原作を含まない重みの配布で表示が必要といえない。

#### 1.7を説明するための英文案

For UPL, identify the contributed software and any listed larger work. Ask separately whether the patent covers that subject and whether the seller passes on a copy or substantial portion of the software. A notice obligation elsewhere in the chain does not by itself distinguish this sale.

#### 確認例

重み単体と、元の実装全体を同梱した販売を対照にする。lrgrwrks.txt の対象と請求項の対応も記録する。

前者で通知が発動せず必要な特許も許諾済みなら、この取引での新設根拠は弱まる。

[ACD-1.0.submission-reference.md L50–55](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L50-L55)　／　[UPL-1.0](https://opensource.org/license/upl-1.0)

[1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)　→　[1.7 §1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)

---

### ATLAS17-0004　CERNのProductがモデルを含む読みを先に試す

他のライセンスにモデルという名詞がないことだけでは、適用範囲が狭いとはいえない。

#### 1.7を説明するための英文案

Assume that a trained model is a Product under CERN-OHL-P. Match the claim to the necessary-infringement test in §6.1. Identify the notices, if any, that §4 makes accessible to the recipient. Test a suit within §6.2 separately from an unrelated suit.

#### 確認例

同一モデルに対し、対象物に関する侵害訴訟と無関係な訴訟を区別する。§6.2の無効等の申立ても別に調べる。

当事者が訴訟終了条項を受け入れ、通知も不要なら、実務上の差が消えるかもしれない。

[ACD-1.0.submission-reference.md L61](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L61)　／　[CERN-OHL-P-2.0](https://opensource.org/license/CERN-OHL-P-2.0)

[1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425) ・ [1.4 §8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L397-L405)　→　[1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)

---

### ATLAS17-0005　Blue Oakでの訓練と後日の販売を分ける

訓練ソフトを実行する段階の広い許しを、そのまま出力の譲渡へ延ばせるかが争点になる。

#### 1.7を説明するための英文案

Check Blue Oak twice. First ask whether running the training software practises a claim that a contributor can license. Then ask whether selling a model without the software is still an act with that software. Treat acceptance, notices on copies and the cure period as separate questions.

#### 確認例

ソフトウェアを渡す相手とモデルだけを渡す相手を区別する。通知後の治癒がある場合も比較に含める。

訓練までしか行わない利用者にはBlue Oakの特許条項で十分な可能性がある。

[ACD-1.0.submission-reference.md L44](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L44)　／　[BlueOak-1.0.0](https://opensource.org/license/BlueOak-1.0.0)

[1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)　→　[1.7 §1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L108-L112) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298)

---

### ATLAS17-0006　MIT-0の沈黙と許諾の不存在を分ける

特許に言及しないことを、特許許諾が絶対に生じない根拠にすると比較が強すぎる。

#### 1.7を説明するための英文案

MIT-0 does not identify patent claims in an express grant. Record whether the distributor needs an express commitment or can rely on another legal basis. For the draft, keep the words of the patent grant separate from any licence implied from the Dedicator's own supply.

#### 確認例

明示の約束を求める調達要件の有無を確認する。黙示の許諾の成否は法的検討欄に残す。

明示が不要なら、短い既存ライセンスで用が足りるという反論を残す。

[ACD-1.0.submission-reference.md L40–44](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L40-L44)　／　[MIT-0](https://opensource.org/license/mit-0)

[1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)　→　[1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.7 §6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)

---

### ATLAS17-0007　別紙の特許約束で代替できる条件を記録する

一文書にまとまる利点と、既存手段で実現できない効果を混同しやすい。

#### 1.7を説明するための英文案

Compare a short permissive licence plus a separate patent undertaking. Name the parties bound after transfer, the beneficiaries, the patent acts, the duration and the evidentiary burden of matching each copy to the promise. If these are equivalent, describe the difference as administrative.

#### 確認例

特許譲受人と間接の買主が同じ保護を得るか確認する。別紙だけを独立の承認対象と扱わない。

一つの文書を好むだけでは新設の必要性を示せない。

[ACD-1.0.submission-reference.md L62](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L62)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L388-L395) ・ [1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)　→　[1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.7 §2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [1.7 §7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)

---

### ATLAS17-0008　ベンチマーク選抜での因果関係を切り分ける

既存の重みを選んだことと、争う特徴を原作から学んだことを同一視すると評価だけの例を誤る。

#### 1.7を説明するための英文案

Keep the pool of checkpoints fixed. Change only the benchmark and record whether the selected model changes. Compare the disputed feature in each checkpoint before selection. Even if selection changes, examine teaching and embodiment independently of learning and extraction.

#### 確認例

選抜前から特徴があった例と、後から原作から取り込んだ例を並べる。処理したという事実だけで決めない。

選抜された特徴がベンチマーク自体に具体化されていたなら別の経路を調べる必要がある。

[QUESTIONS-FOR-PRACTITIONERS.md L29](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/QUESTIONS-FOR-PRACTITIONERS.md#L29)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §8.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L411-L425)　→　[1.7 §1.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L102-L106) ・ [1.7 §1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L108-L112) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205)

---

### ATLAS17-0009　上流から受領者への直接許可を証拠で分ける

上流の権利が維持されることは、受領者が上流から直接許可を得ることを証明しない。

#### 1.7を説明するための英文案

First establish whether the upstream owner made a direct offer to this recipient. If only the intermediary can sublicense and only on conditions, identify the two readings of §2.2 and the rights available under each. Section 6.1 preserves outside rights without supplying a missing offer.

#### 確認例

受領者全員への直接の申込みと中間者限りの条件付き再許諾の二例で、頒布に使える根拠を別々に示す。

上流が全員に同じ条件で直接申し込んでいれば、二つの読みで実際の差がない場合もある。

[ACD-1.7.known-limits.md L115](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L115)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L222-L224) ・ [1.4 §2.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L184-L188)　→　[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [1.7 §2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [1.7 §6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L397-L403)

---

### ATLAS17-0010　買収後に混ざる二つの特許群を区別する

一社になった後の特許一覧だけでは、合併による取得と元々の保有を区別できない。

#### 1.7を説明するための英文案

Trace one claim acquired from the Dedicator and one already held by the surviving company. Apply §7.2(a) to what changed hands. Check separately whether the survivor applied the instrument in its own right and whether it could license either claim.

#### 確認例

合併しただけの例と、存続会社が新たに同じ素材へ適用した例を対照する。旧版E112を未確定のまま扱う。

既有特許が別の授権経路で対象となる場合がある。承継の一語では決まらない。

[ACD-1.7.known-limits.md L124](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L124)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §1.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L84-L89) ・ [1.4 §2.8](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L190-L194) ・ [1.4 §8.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L388-L395)　→　[1.7 §1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [1.7 §1.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L90-L100) ・ [1.7 §7.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L433-L452)

---

### ATLAS17-0011　OSD 1　コピー代と使用許可料を分ける

売り手が課す代金と許諾の対価が混ざると、有償再配布の可否が読めない。

#### 1.7を説明するための英文案

A vendor may sell a collection containing the program. Sections 2.2 and 2.4 supply the sale permission and its royalty terms. Section 5.4(c) addresses a payment agreed for a copy supplied by the Dedicator or its service. It does not make payment a condition of permission to use the Work.

#### 確認例

同じ入手者がコピーを再販売する時、献呈者に新たな利用料を払うかを検査する。

無料で写しが手に入る保証まで読み込めない。

[ACD-1.0.submission-osd.md L48–49](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L48-L49)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L222-L224) ・ [1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L226-L232) ・ [1.4 §4.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L248-L255)　→　[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [1.7 §2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [1.7 §5.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L351-L370)

---

### ATLAS17-0012　OSD 2　編集原本を誰が供給するか示す

頒布の許可と、ある配布物で編集に適したソースを実際に得られることは異なる。

#### 1.7を説明するための英文案

If developers edit a grammar and generate a parser, identify the grammar as the editable input in that release. Section 2.2 covers source and object code. Section 4.2 does not compel disclosure. Check the actual source location and the cost of access separately.

#### 確認例

配布例には編集原本、生成物、取得手順を付ける。取得先を確認できなければ未確認とする。

ライセンスの許諾だけで個別のバイナリ配布について断定できない。

[ACD-1.0.submission-osd.md L50–57](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L50-L57)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L226-L232) ・ [1.4 §10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L475-L478)　→　[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)

---

### ATLAS17-0013　OSD 3　同じ条件での派生物配布を試す

派生物の作成と頒布で目的語が完全に同じとは限らない。

#### 1.7を説明するための英文案

Trace the right to prepare a derivative work in §2.2 and to distribute an adaptation on chosen terms in §4.3. Include the original terms as a choice. For a derivative said to fall outside adaptation, explain the general grant and test the competing narrow reading before relying on §9.1.

#### 確認例

原作を改変したものと、翻案に当たるか争いのある派生物を比較する。受領者が同じ条件を選べる理由を書く。

一般許諾で十分という読みがあっても、用語の境界は審査で質問され得る。

[ACD-1.0.submission-osd.md L58–72](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L58-L72)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L226-L232) ・ [1.4 §4.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L248-L255)　→　[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [1.7 §4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [1.7 §9.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L511-L517)

---

### ATLAS17-0014　OSD 4　改変した原作と文書の改名を分ける

文書名に関する禁止を改変プログラムに移すと、改変配布への制約に見える。

#### 1.7を説明するための英文案

Build a binary from altered source and distribute both. Sections 2.2 and 4.3 support that route. Apply the naming limits in §10.5 to a rewritten licence document. Section 10.7 separates that text from terms governing the Work.

#### 確認例

フォーク本体と書き換えたライセンス文書の二つだけを別々に検査する。

商標権の許諾は別の問題として§6.2に残す。

[ACD-1.0.submission-osd.md L73–77](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L73-L77)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L226-L232) ・ [1.4 §16.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L669-L689)　→　[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [1.7 §4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L314-L318) ・ [1.7 §10.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L614-L630) ・ [1.7 §10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)

---

### ATLAS17-0015　OSD 5　法人と個人に同じ権利を確認する

受領者全員に開かれた許しと、献呈を行った人の約束が混同される。

#### 1.7を説明するための英文案

Give the same copy to a volunteer and a corporation. Compare their permissions under §§1.4 and 4.2 before either contributes. If one later dedicates a patch, identify the new act that matters under §4.1. Keep the recipient's identity fixed when testing that change.

#### 確認例

営利企業のまま受領だけの場合と寄稿した場合を比較する。

組織内の代理権がないときに寄稿が誰を拘束するかは別に確認する。

[ACD-1.0.submission-osd.md L78–81](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L78-L81)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §1.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L102-L107) ・ [1.4 §4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L234-L240)　→　[1.7 §1.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L70-L72) ・ [1.7 §4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L294-L298) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)

---

### ATLAS17-0016　OSD 6　機械学習以外の利用も示す

機械学習の詳しい列挙から、用途を限定するとの誤読が生じる。

#### 1.7を説明するための英文案

Run the same library in a commercial accounts package and a research tool. Section 2.2 covers any purpose. Section 4.2 protects the choice of field and scale. Neither user needs to fit the project into an example of Computational Use to exercise the general grant.

#### 確認例

通常の業務利用とモデル評価の双方で同じ許諾根拠を示す。

用途自由でも、個々の第三者権利の許諾までは保証されない。

[ACD-1.0.submission-osd.md L82–85](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L82-L85)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §4.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L222-L224) ・ [1.4 §6.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L333-L336)　→　[1.7 §1.9](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L108-L112) ・ [1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312)

---

### ATLAS17-0017　OSD 7　告知が消えた二次配布を追う

受領時の署名や追加契約がなければ許諾が届かない、という疑問が残る。

#### 1.7を説明するための英文案

Assume the publisher applied the instrument effectively. A mirror removes the notice. Section 2.4 gives each person a direct licence regardless of the supplier. Where acceptance is required by law, §4.2 supplies an offer that permitted conduct may accept. The lost notice creates an evidence question.

#### 確認例

初回の適用成立と下流による版の特定を別々に検査する。追加契約に依存する説明を除く。

上流の第三者ライセンスの条件は個別に残り得る。

[ACD-1.0.submission-osd.md L86–89](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L86-L89)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L149-L152) ・ [1.4 §4.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L257-L263) ・ [1.4 §16.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L648-L661)　→　[1.7 §2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [1.7 §10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578)

---

### ATLAS17-0018　OSD 8　製品から抜き出した部品の範囲を示す

製品名による制限と組合せ発明の請求項の範囲を混同しやすい。

#### 1.7を説明するための英文案

Extract a separable parser and redistribute it alone. It remains within the Work under §1.2 and recipients obtain the direct licence under §2.4. If the parser is paired with new material, test any combination claim under §2.3(a) on its own facts.

#### 確認例

単体での再利用と別製品での新たな組合せを対照にする。

新たな組合せに特許許諾が及ぶかという別の問いが残る。

[ACD-1.0.submission-osd.md L90–95](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L90-L95)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L79-L82) ・ [1.4 §2.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L140-L141) ・ [1.4 §4.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L257-L263)　→　[1.7 §1.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L58-L60) ・ [1.7 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L180-L205) ・ [1.7 §2.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L207-L214)

---

### ATLAS17-0019　OSD 9　同梱と寄稿を区別する

既存の告知を残すだけで隣のプログラムまで献呈したと読まれないようにする。

#### 1.7を説明するための英文案

Put an independently licensed tool beside the original executable. Leaving the inherited notice in place does not alone apply the instrument to the new tool under §10.2. Test intentional submission for inclusion under §10.4 separately. Section 4.2 imposes no general relicensing duty.

#### 確認例

同一媒体で別ファイルとして置く例と、明示的に寄稿する例で比較する。

別途広い範囲を指定した本人の告知があれば、同梱という事実以外を読む必要がある。

[ACD-1.0.submission-osd.md L96–97](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L96-L97)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §4.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L234-L240) ・ [1.4 §10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L471-L473)　→　[1.7 §1.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L62-L68) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [1.7 §10.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L549-L578) ・ [1.7 §10.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L584-L612)

---

### ATLAS17-0020　OSD 10　オフラインの許諾を試す

寄稿時の表示要件が受領者のクリック義務と誤読されるおそれがある。

#### 1.7を説明するための英文案

Compare a physical handoff with a download. Sections 2.2 and 4.2 do not prescribe a particular interface to exercise the permissions. Check the initial application notice under §10.1 and the pre-submission notice for a Contribution under §1.11 as distinct events.

#### 確認例

紙の同封物だけで受け取る例に、ウェブ上の寄稿者向け表示を課していないか確認する。

寄稿の場に必要な情報を表示しない場合は、寄稿経由の適用が問題になる。

[ACD-1.0.submission-osd.md L98–100](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-osd.md#L98-L100)　／　[Open Source Definition](https://opensource.org/osd)

[1.4 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L149-L152) ・ [1.4 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L226-L232)　→　[1.7 §2.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L165-L178) ・ [1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [1.7 §10.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L531-L547) ・ [1.7 §1.11](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L121-L135)

---

### ATLAS17-0021　受領者が読む規範の開始位置を定める

1.4にあった前文の議論を1.7の規範として引用すると、草案に存在しない根拠を示すことになる。

#### 1.7を説明するための英文案

Start at the instrument's own definition. The draft specifies Sections 1 through 10. Keep the working notes above the separator outside that boundary. Within it, distinguish rules about the document itself from permissions concerning the Work.

#### 確認例

冒頭の管理用説明を取り外した場合でも権利と義務を説明できるか確認する。

非規範の説明を外すと起草目的の手掛かりが減る。背景は別の資料で明示できる。

[CHANGES-ACD-1.7.txt L561–565](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L561-L565)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §1.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L70)　→　[1.7 §1.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L56) ・ [1.7 §10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)

---

### ATLAS17-0022　翻訳だけを受け取った場合を明記する

英語が優先する規則と、翻訳だけを見た人が例外を理解できるかは別の問題になる。

#### 1.7を説明するための英文案

A translated copy should identify itself as a translation and state that English prevails if it is to use the route in §10.5(a). Check what a recipient actually received, and record separately any local rule relevant to the effect of §9.3.

#### 確認例

第8節の例外が訳で一つ抜けた例を校正に使う。英語版への到達方法も確認する。

言語優先の文だけでは各地域における効力を立証できない。

[ACD-1.7.known-limits.md L147](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L147)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §15.4](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L618-L620)　→　[1.7 §9.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L526-L527) ・ [1.7 §10.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L614-L630)

---

### ATLAS17-0023　狭い解釈を主張しただけの場面を区別する

方式を争わない約束と、許諾を狭く主張しない約束の混同により、旧版の救済を過大に引き継ぎ得る。

#### 1.7を説明するための英文案

Compare a claim that the grant fails for lack of consideration with an argument about its scope. Section 5.3 addresses the former. For the latter, identify the construction rule in §9.1 and any separate conduct that would actually breach a covenant before invoking §8.2(c).

#### 確認例

狭い解釈について意見を述べただけの場合と、対象の権利を実際に行使した場合で区別する。

別の約束に違反する行為が同時にあれば結論は変わり得る。

[ACD-1.7.known-limits.md L97](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L97)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §2.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L160-L166) ・ [1.4 §5.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L280-L322) ・ [1.4 §15.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L604-L607)　→　[1.7 §5.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L347-L349) ・ [1.7 §9.1](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L511-L517) ・ [1.7 §8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)

---

### ATLAS17-0024　独立した第三者が採用するときの管理者の役割を限定する

採用に作者の許可が要るとの誤読と、管理者にしかできない文書改版の扱いを混同しやすい。

#### 1.7を説明するための英文案

Have an unrelated maintainer apply the existing English text to material in which they may hold their own rights. Check §10.3 without asking the Steward for a new release. Reserve the separate publication question for §§10.5 and 10.6.

#### 確認例

無関係な二組織で本文を書き換えず適用できるか試す。名称を保った改版も別に検査する。

無権利者が他人の素材を自由に献呈できるという結論にはつながらない。

[ACD-1.7.known-limits.md L111](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7.known-limits.md#L111)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §16.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L663-L667) ・ [1.4 §16.5](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L691-L694)　→　[1.7 §10.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L580-L582) ・ [1.7 §10.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L632-L634) ・ [1.7 §10.7](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L636-L639)

---

### ATLAS17-0025　登録への協力と利用開始の条件を切り分ける

署名を求める主体と費用を負担する主体を落とすと、誰でも使用前に登録が必要に見える。

#### 1.7を説明するための英文案

Separate exercising an existing permission from a later request to record it. Under §7.6 identify the requester, the registry's required document, the requester's expense and the limit on public identification. Check the final sentence of §8.2 before drawing a conclusion about performance orders.

#### 確認例

登録簿が未公表の氏名の公開を求める例を付け、登録完了を約束したとは書かない。

署名の約束があっても登録の実現や強制執行を保証できない。

[CHANGES-ACD-1.7.txt L441–445](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/CHANGES-ACD-1.7.txt#L441-L445)　／　[OSI License Review](https://opensource.org/licenses/review-process)

[1.4 §2.3](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L149-L152) ・ [1.4 §14.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.4.txt#L594-L599)　→　[1.7 §4.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L300-L312) ・ [1.7 §7.6](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L472-L476) ・ [1.7 §8.2](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-DRAFT.txt#L491-L507)

## 新しいライセンスが必要かを一つの販売例で判断する

[議題184](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.7-CHANGELIST.md#L83)と[参考資料の冒頭](https://github.com/yutapr0117-design/portfolio/blob/4d813b04817737801f7c49f1a682f70b966763be/LICENSES/ACD-1.0.submission-reference.md#L38-L69)を出発点にする。既承認ライセンスですでに満たせる条件を先に探す。

### 仮説

ある提供者が、表の列幅を自動決定する処理を実装したプログラムを公開する。権限を持つ特許請求項があり、特定の推論時の処理がその請求項を実施すると仮定する。利用者はプログラムからこの処理を学習したモデルの重みだけを販売する。原作のコピーを含まないと仮定する。これは技術と取引を説明する仮想例で、実在する特許や侵害の認定、独立の採用実績を表さない。

1. **どの行為を問題にするか。** 学習、重みの販売、購入者による推論を分け、それぞれについて請求項を満たすという前提を置けるか確かめる。推論時にだけ行われる方法について、重みを売る行為も当然に同じ扱いとはいえない。
2. **どの特徴がどこから来たか。** 原作による教示、原作での具体化、原作の内容からの抽出、内容からの学習を一つずつ検討する。評価でモデルを選んだ記録だけでは抽出や学習を確定できない。§1.8でコピーに当たる箇所を分離し、§2.3(a)の別経路にも注意する。
3. **誰に許諾権限があるか。** §1.7で権利と時点を特定し、§2.3の支配を確かめる。§2.5(b)の不行使だけが残る読みでは、同じ第三者を拘束できるかを切り分ける。
4. **条件が問題になるのはいつか。** 同じ売り手で、重みのみと原作同梱の両方を比べる。受領者が同時に寄稿者・承継人でもある場合や第8節の扱いは別欄に置く。

### 既存条項が十分だという反論

| 比較先 | 本件で確かめる事実 | 判断が変わる条件 |
|---|---|---|
| [UPL 1.0](https://opensource.org/license/upl-1.0) | 対象のソフトウェアと指定された大きな作品、特許の対象、コピーまたは実質的部分の有無 | 請求項が含まれ、売り手に通知の引継ぎが生じないなら、条件の存在だけを理由に優位と言えない |
| [CERN-OHL-P 2.0](https://opensource.org/license/CERN-OHL-P-2.0) §§1.4, 4, 6 | Product にモデルが入ると仮定し、必要侵害、通知へのアクセス、終了事由を順に検討 | 通知と特定の訴訟時の終了を当事者が受け入れるなら新設の必要性が弱まる |
| [Blue Oak 1.0.0](https://opensource.org/license/BlueOak-1.0.0) | 訓練ソフトウェアを使った行為と、そのソフトウェアを含まない物の譲渡を分ける | 訓練だけが問題なら既存の特許条項で足りる可能性がある |
| [BSD-2-Clause-Patent](https://opensource.org/license/bsd-2-clause-patent) | 寄稿単独と追加時点の特定の組合せ、ソース・バイナリの頒布を区別する | 同じ請求項が既に対象で通知も許容できる場合を明記する |
| [MIT-0](https://opensource.org/license/mit-0) | 取引で明文の特許許諾が必要か、別約束で足りるか | 明示が不可欠でなければ、特許という単語の有無だけで新設を正当化できない |

### 採否の判断

- **調査を続ける**　実在の配布者が公開できる事実を提示し、明示の特許許諾・受領条件・訴訟時の存続のどこで既存手段が足りないか、同じ取引で示せる場合。
- **主張を弱める**　語の明示や書類の一体化だけが差として残った場合。適用範囲が広いとは書かない。
- **主張を取り下げる**　同じ範囲と制限を持つ既承認ライセンスを確認できた場合。上記の5件だけから全承認ライセンスに関する否定命題を導かない。

### 根拠と不足資料

[OSIの審査手順](https://opensource.org/licenses/review-process)で新規ライセンスに求められる、既存の選択肢では満たせない必要性、類似ライセンスとの比較、法的検討の経緯を別々に整理する。[OSD](https://opensource.org/osd)の各項目への説明は 0011〜0020 を参照。ソフトウェアの許諾条件を評価しており、モデルやデータセットに対する別の認定を主張しない。

実例を記録するなら、対象物と配布形態、特徴の技術資料、権利と権限、受け入れられなかった条件、比較先の条番号、反証、確認者、公開可否を埋める。未確認の欄に仮説を事実として記入しない。提出者本人の情報や審査用のメール文は作成していない。
