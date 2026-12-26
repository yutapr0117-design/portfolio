# EDGE17 の手書きの冊 1/4（作成: OpenAI Codex）

**作成: OpenAI Codex／取り込み: Claude（5 人・並べ直しはドシエ 5c09fc・2026-12-26）／元の zip の sha256: `1fd9f56742b664fe…`。** 未採用の照合資料で、ライセンス本文・提出する文・法的な判断ではない。どれを採ったかは [READINGS-B.md](READINGS-B.md)。元の字は直していない（zip の中へのリンクと作成者の行だけを外した）。

## ACD 1.7　63項の比較

<a id="EDGE17-0001"></a>

### EDGE17-0001　同梱した本文の変更とソフトの改造を分ける

**配布物のうちライセンス本文だけを編集した。コードに§10.5の改名規則が及ぶか。**

[CHANGES-ACD-1.7.txt 1.7-1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L40-L43) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L82-L82)　“any collection or compilation”
- [ACD-1.7-DRAFT.txt §1.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L59-L60)　“excluding this Dedication's text”

確認の観点　[N8](https://opensource.org/licenses/review-process)　｜　**受入条件**　本文の制約がプログラム名に及ぶ例を探す。§10.7も読む。

#### 1.7-1 の比較例を追加　同梱した本文の変更とソフトの改造を分ける

比較用の非規範メモに次の英文と上記の事例を追加する。

> Apply the document rules to the edited licence. The code keeps its own permissions even when shipped in the same file.

**検証**　本文の制約がプログラム名に及ぶ例を探す。§10.7も読む。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0002"></a>

### EDGE17-0002　一行の訂正から別ファイルへの献呈を推定しない

**編集者の旧ライブラリを第三者が無断で収録した後、編集者本人が翻訳の誤字を直した。**

[CHANGES-ACD-1.7.txt 1.7-2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L44-L50) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L87-L87)　“operates severally”
- [ACD-1.7-DRAFT.txt §1.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L64-L64)　“For each Dedicator”

確認の観点　[N3](https://opensource.org/licenses/review-process)　｜　**受入条件**　ライブラリにも適用する別通知があれば結論を分ける。

#### 1.7-2 の比較例を追加　一行の訂正から別ファイルへの献呈を推定しない

比較用の非規範メモに次の英文と上記の事例を追加する。

> Trace each application to its material. A correction to a translation cannot by itself dedicate a separate library by the same author.

**検証**　ライブラリにも適用する別通知があれば結論を分ける。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0003"></a>

### EDGE17-0003　権利ゼロの適用者と適用する資格を分ける

**権利が無いと後で判明した者と、当初から取得可能性も無い者を一括してよいか。**

[CHANGES-ACD-1.7.txt 1.7-3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L51-L57) の記載方向は「拘束される側の負担増」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L85-L85)　“to the extent that”
- [ACD-1.7-DRAFT.txt §1.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L63-L64)　“with that person's authority”

確認の観点　[N1](https://opensource.org/licenses/review-process)　｜　**受入条件**　§10.3が排他的な資格規定かは未決。前者だけで後者を断定しない。

#### 変更一覧 1.7-3　権利ゼロの適用者と適用する資格を分ける

変更一覧の1.7-3だけを編集する。条文、項の向き、対応番号を維持する。

**狙い**　Check the capacity to apply under Section 10.3 before inferring a covenant. A person who might have held rights can turn out to hold none.

削除する箇所

> so a person who holds nothing in the material still makes the covenants that do not depend on a right.

置き換える文面

> so a person who applies it while potentially holding rights (Section 10.3) still makes the covenants that do not depend on a right even if no such right proves to exist.

**検証**　§10.3が排他的な資格規定かは未決。前者だけで後者を断定しない。　元の条文が別の読みも許す場合は説明を断定形にしない。

---

<a id="EDGE17-0004"></a>

### EDGE17-0004　未使用者の三つの地位を並べる

**一度も受け取らず利用もしていない企業は、直接許諾の相手、約束の相手、明示された受益者のどれか。**

[CHANGES-ACD-1.7.txt 1.7-4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L58-L60) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L102-L102)　“exercising permissions”
- [ACD-1.7-DRAFT.txt §1.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L70-L70)　“whether or not exercising”

確認の観点　[OSD7](https://opensource.org/osd)　｜　**受入条件**　§2.4・§2.5・§7.4で三欄を埋める。申立資格は判定しない。

#### 1.7-4 の比較例を追加　未使用者の三つの地位を並べる

比較用の非規範メモに次の英文と上記の事例を追加する。

> A prospective user is addressed by the promises and the direct grant. For express beneficiary language test receipt or acquisition separately.

**検証**　§2.4・§2.5・§7.4で三欄を埋める。申立資格は判定しない。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0005"></a>

### EDGE17-0005　演者の編集許可を著作者の許可と分ける

**実演家だけが献呈した音声を短く編集する。台本作者の人格権まで処理できるか。**

[CHANGES-ACD-1.7.txt 1.7-5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L61-L63) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L72-L72)　“rights of an author”
- [ACD-1.7-DRAFT.txt §1.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L74-L74)　“authors or performers”

確認の観点　[OSD3](https://opensource.org/osd)　｜　**受入条件**　演者が作者も兼ねた場合と比較し、§6.4の声の利用許諾とも分ける。

#### 1.7-5 の比較例を追加　演者の編集許可を著作者の許可と分ける

比較用の非規範メモに次の英文と上記の事例を追加する。

> The performer can address the performer's own moral rights. The writer's separate participation must be established independently.

**検証**　演者が作者も兼ねた場合と比較し、§6.4の声の利用許諾とも分ける。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0006"></a>

### EDGE17-0006　権利が移った後の定義と相手の拘束を区別する

**適用後に複製権だけを売却した。権利の分類が続くことから買主の拘束を断定できるか。**

[CHANGES-ACD-1.7.txt 1.7-6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L64-L67) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L91-L92)　“holds or may come to hold”
- [ACD-1.7-DRAFT.txt §1.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L87-L87)　“remains one after”

確認の観点　[OSD7](https://opensource.org/osd)　｜　**受入条件**　譲渡前から買主が持つ別の権利は分類しない。

#### 1.7-6 の比較例を追加　権利が移った後の定義と相手の拘束を区別する

比較用の非規範メモに次の英文と上記の事例を追加する。

> Track continuity of the defined right under Section 1.6. Test the purchaser and the extent of any binding effect under Section 7.2 separately.

**検証**　譲渡前から買主が持つ別の権利は分類しない。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0007"></a>

### EDGE17-0007　出願と成立後の許諾能力を別の日に調べる

**出願を移転した後で特許が成立し、譲渡人に許諾権限は残らなかった。**

[CHANGES-ACD-1.7.txt 1.7-7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L68-L77) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §8.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L431-L431)　“at the time in question”
- [ACD-1.7-DRAFT.txt §1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L99-L99)　“later granted on an application”

確認の観点　[N3](https://opensource.org/licenses/review-process)　｜　**受入条件**　§2.5(b)の不行使だけが残る場合を示す。

#### 変更一覧 1.7-7　出願と成立後の許諾能力を別の日に調べる

変更一覧の1.7-7だけを編集する。条文、項の向き、対応番号を維持する。

**狙い**　Inclusion in Patent Claims can follow from the application history. Record a separate date and basis for control of the claim before counting a licence.

削除する箇所

> an application the Dedicator owned or controlled is one.

置き換える文面

> an application the Dedicator owned or controlled when applying the Dedication or at any later time is one.

**検証**　§2.5(b)の不行使だけが残る場合を示す。　元の条文が別の読みも許す場合は説明を断定形にしない。

---

<a id="EDGE17-0008"></a>

### EDGE17-0008　複製物を除いた後も処理行為を検討する

**機械処理した出力から元と同じオブジェクトコードを取り出した。処理行為自体も(b)から消えるか。**

[CHANGES-ACD-1.7.txt 1.7-8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L78-L84) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §8.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L414-L415)　“other data”
- [ACD-1.7-DRAFT.txt §1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L106-L106)　“is not itself a Result”

確認の観点　[N3](https://opensource.org/licenses/review-process)　｜　**受入条件**　複製物の売却と抽出処理を別の行にする。

#### 変更一覧 1.7-8　複製物を除いた後も処理行為を検討する

変更一覧の1.7-8だけを編集する。条文、項の向き、対応番号を維持する。

**狙い**　Test the copy as Work under Section 2.3(a). Excluding the copy from Result does not dispose of a distinct act of Computational Use under paragraph (b).

削除する箇所

> as the Work (Section 2.3(a)).

置き換える文面

> as the Work (Section 2.3(a)). An act of processing it may itself be a Computational Use (Section 2.3(b)).

**検証**　複製物の売却と抽出処理を別の行にする。　元の条文が別の読みも許す場合は説明を断定形にしない。

---

<a id="EDGE17-0009"></a>

### EDGE17-0009　二段階の出力を定義と因果で二度調べる

**蒸留を経たモデルで別の機能が問題になった。間接生成であるだけで特許が届くか。**

[CHANGES-ACD-1.7.txt 1.7-9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L85-L88) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.7](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L114-L115)　“results from that processing”
- [ACD-1.7-DRAFT.txt §1.8](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L103-L103)　“directly or indirectly”

確認の観点　[N7](https://opensource.org/licenses/review-process)　｜　**受入条件**　同じモデル内で別の資料だけが教えた機能を対照にする。

#### 変更一覧 1.7-9　二段階の出力を定義と因果で二度調べる

変更一覧の1.7-9だけを編集する。条文、項の向き、対応番号を維持する。

**狙い**　An indirectly produced model can qualify as a Result. Establish the connection between the particular feature and the Work independently.

削除する箇所

> so the covenants reach more models and outputs, including against an individual Dedicator's own rights of privacy, publicity, or personality (Section 2.5(d)).

置き換える文面

> so the covenants reach more models and outputs. Within the limits of Sections 2.5(d), 5.4 and 5.5, an individual Dedicator promises not to assert certain claims based on privacy, publicity, or personality. This gives no permission under those rights (Section 6.4).

**検証**　同じモデル内で別の資料だけが教えた機能を対照にする。　元の条文が別の読みも許す場合は説明を断定形にしない。

---

<a id="EDGE17-0010"></a>

### EDGE17-0010　寄稿画面の時点と表示内容を再現する

**リポジトリの表紙に表示があり、メール投稿者が特許文を初めて見るのは受領通知だった。**

[CHANGES-ACD-1.7.txt 1.7-10](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L89-L100) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L124-L124)　“offering the Work with a notice”
- [ACD-1.7-DRAFT.txt §1.11](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L126-L126)　“before it is submitted”

確認の観点　[N6](https://opensource.org/licenses/review-process)　｜　**受入条件**　前もって同じ場所で特許を含めて表示した例と比較する。別の直接適用は残す。

#### 1.7-10 の比較例を追加　寄稿画面の時点と表示内容を再現する

比較用の非規範メモに次の英文と上記の事例を追加する。

> Record what was shown to the sender at the submission point before sending. A receipt cannot retroactively supply that notice.

**検証**　前もって同じ場所で特許を含めて表示した例と比較する。別の直接適用は残す。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0011"></a>

### EDGE17-0011　議論用除外と人ごとの明示除外を二人で試す

**共著者の片方だけが非寄稿と記載した。資料全体に「議論専用」と書いた場合と同じか。**

[CHANGES-ACD-1.7.txt 1.7-11](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L101-L110) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.9](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L127-L127)　“material sent for discussion only”
- [ACD-1.7-DRAFT.txt §1.11](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L134-L134)　“is excluded as to that person”

確認の観点　[N3](https://opensource.org/licenses/review-process)　｜　**受入条件**　非寄稿表示の権限を提出の権限から推定しない。

#### 1.7-11 の比較例を追加　議論用除外と人ごとの明示除外を二人で試す

比較用の非規範メモに次の英文と上記の事例を追加する。

> A discussion-only marking concerns the material. A non-Contribution marking must instead be traced to the marker and those who authorised the marking.

**検証**　非寄稿表示の権限を提出の権限から推定しない。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0012"></a>

### EDGE17-0012　登録意匠に二重の処理をしない

**同じ外観について独立の著作権と登録意匠がある。両方が放棄されるか。**

[CHANGES-ACD-1.7.txt 1.7-12](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L111-L118) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §1.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L96-L97)　“exclude patent rights”
- [ACD-1.7-DRAFT.txt §1.12](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L139-L139)　“a registered design”

確認の観点　[N3](https://opensource.org/licenses/review-process)　｜　**受入条件**　§1.12の定義と§2.3の要件充足を分ける。

#### 変更一覧 1.7-12　登録意匠に二重の処理をしない

変更一覧の1.7-12だけを編集する。条文、項の向き、対応番号を維持する。

**狙い**　Run the design through the patent provisions. Evaluate a distinct copyright in the same drawing through the Covered Rights provisions.

削除する箇所

> so it is licensed and covenanted by Sections 2.3 and 2.5(b), and is not surrendered.

置き換える文面

> so it is not surrendered and the limits in Sections 2.3 and 2.5(b) decide which acts the patent licence and covenant cover.

**検証**　§1.12の定義と§2.3の要件充足を分ける。　元の条文が別の読みも許す場合は説明を断定形にしない。

---

<a id="EDGE17-0013"></a>

### EDGE17-0013　実用新案の分類と輸入行為を区別する

**実用新案の対象物を輸入する。権利の名称が追加されたことだけで許諾されるか。**

[CHANGES-ACD-1.7.txt 1.7-13](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L119-L124) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §15.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L622-L622)　“words in the singular”
- [ACD-1.7-DRAFT.txt §1.12](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L139-L139)　“a utility model”

確認の観点　[N5](https://opensource.org/licenses/review-process)　｜　**受入条件**　権限の無い権利者の請求は別表にする。

#### 1.7-13 の比較例を追加　実用新案の分類と輸入行為を区別する

比較用の非規範メモに次の英文と上記の事例を追加する。

> Classification lets a utility model enter the patent analysis. Import is an enumerated act, but scope and control still need testing.

**検証**　権限の無い権利者の請求は別表にする。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0014"></a>

### EDGE17-0014　持分留保中でも利用許諾を検討する

**共有者一名だけが適用し、放棄で他方に持分が移ると仮定する。**

[CHANGES-ACD-1.7.txt 1.7-14](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L125-L132) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §3.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L205-L206)　“all Covered Rights”
- [ACD-1.7-DRAFT.txt §2.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L156-L156)　“would pass it to another co-owner”

確認の観点　[N3](https://opensource.org/licenses/review-process)　｜　**受入条件**　他の共有者全員が§7.2に拘束される場合を対照にする。

#### 1.7-14 の比較例を追加　持分留保中でも利用許諾を検討する

比較用の非規範メモに次の英文と上記の事例を追加する。

> Suspend the surrender of that share while the stated exception holds. Test the independent licence without assuming the other owner's authority.

**検証**　他の共有者全員が§7.2に拘束される場合を対照にする。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0015"></a>

### EDGE17-0015　過去の報酬と過去の侵害を切り分ける

**適用前に発生した使用料と別個の損害請求がある。両方を同時に消せるか。**

[CHANGES-ACD-1.7.txt 1.7-15](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L133-L139) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §3.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L213-L214)　“arising from any use”
- [ACD-1.7-DRAFT.txt §2.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L161-L161)　“whether it arose before or after”

確認の観点　[N4](https://opensource.org/licenses/review-process)　｜　**受入条件**　補償等の列挙に当たる根拠がない請求は未決とする。

#### 1.7-15 の比較例を追加　過去の報酬と過去の侵害を切り分ける

比較用の非規範メモに次の英文と上記の事例を追加する。

> Identify the accrued payment right under the Covered Rights. The timing phrase alone does not classify every historic claim for damages.

**検証**　補償等の列挙に当たる根拠がない請求は未決とする。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0016"></a>

### EDGE17-0016　上流の条件が残る部品を無条件扱いしない

**配布のたび第三者への支払が発生する部品を、自作部分とまとめて献呈した。**

[CHANGES-ACD-1.7.txt 1.7-16](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L140-L146) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §4.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L224-L224)　“all Covered Rights”
- [ACD-1.7-DRAFT.txt §2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L177-L177)　“incurring a payment to”

確認の観点　[OSD9](https://opensource.org/osd)　｜　**受入条件**　旧版でそもそも対象外というE108の読みも残す。条件付き再許諾はLH-135に戻す。

#### 変更一覧 1.7-16　上流の条件が残る部品を無条件扱いしない

変更一覧の1.7-16だけを編集する。条文、項の向き、対応番号を維持する。

**狙い**　Separate original code from licensed inputs. Test whether a payment-free grant is available now or becomes available later for each input.

削除する箇所

> without breaking a duty to, or owing a payment to, another person.

置き換える文面

> without breaking a duty to, or incurring a payment to, another person. Test that power when Section 2.2 first reaches the right and at any later time.

**検証**　旧版でそもそも対象外というE108の読みも残す。条件付き再許諾はLH-135に戻す。　元の条文が別の読みも許す場合は説明を断定形にしない。

---

<a id="EDGE17-0017"></a>

### EDGE17-0017　操作リストから消えたキャッシュを禁止と読まない

**新しいビルド環境が解析結果とソースを一時保存する。個別列挙が消えた影響は何か。**

[CHANGES-ACD-1.7.txt 1.7-17](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L147-L154) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §4.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L227-L227)　“store, cache”
- [ACD-1.7-DRAFT.txt §2.2](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L173-L173)　“every use, known or unknown”

確認の観点　[OSD2](https://opensource.org/osd)　｜　**受入条件**　配布者が改変に使えるソースを提供しているかは別途確認する。

#### 1.7-17 の比較例を追加　操作リストから消えたキャッシュを禁止と読まない

比較用の非規範メモに次の英文と上記の事例を追加する。

> Check the general grant, its stated purpose and the non-exhaustive list together before treating the omission of caching as a restriction.

**検証**　配布者が改変に使えるソースを提供しているかは別途確認する。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0018"></a>

### EDGE17-0018　権限を失った所有者の約束をライセンスと数えない

**適用前に独占許諾し、以後も自由に許諾できず、特許自体は所有している。**

[CHANGES-ACD-1.7.txt 1.7-18](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L155-L173) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §8.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L392-L392)　“owned or controlled”
- [ACD-1.7-DRAFT.txt §2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L184-L185)　“controls when this Dedication is applied”

確認の観点　[N7](https://opensource.org/licenses/review-process)　｜　**受入条件**　独占契約が満了して権限を得た場合は時点を再評価する。

#### 変更一覧 1.7-18　権限を失った所有者の約束をライセンスと数えない

変更一覧の1.7-18だけを編集する。条文、項の向き、対応番号を維持する。

**狙い**　For an otherwise qualifying act, distinguish the owner's non-assertion covenant from a patent licence and from protection against an earlier exclusive licensee.

削除する箇所

> which does not bind that licensee.

置き換える文面

> which does not by itself bind a licensee who took before the Dedication was applied. If the Dedicator later gains control, the licence can then reach the claim.

**検証**　独占契約が満了して権限を得た場合は時点を再評価する。　元の条文が別の読みも許す場合は説明を断定形にしない。

---

<a id="EDGE17-0019"></a>

### EDGE17-0019　共同学習と組合せのどちらで届くかを記録する

**別の資料と一緒に学習した機能があり、結合先は寄稿後に導入された。**

[CHANGES-ACD-1.7.txt 1.7-19](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L174-L182) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §8.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L420-L420)　“feature added to the Work”
- [ACD-1.7-DRAFT.txt §2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L195-L196)　“alone or with other material”

確認の観点　[N7](https://opensource.org/licenses/review-process)　｜　**受入条件**　同じ機能を独自に後付けしただけの場合も試す。

#### 1.7-19 の比較例を追加　共同学習と組合せのどちらで届くかを記録する

比較用の非規範メモに次の英文と上記の事例を追加する。

> Identify the learned feature under paragraph (b). The contribution snapshot in paragraph (a) answers a different question about combinations.

**検証**　同じ機能を独自に後付けしただけの場合も試す。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0020"></a>

### EDGE17-0020　後から成立する権利の開始日を分ける

**適用日、権利取得日、初回受領日が異なる。最初の日から存在しない権利も使えると読めるか。**

[CHANGES-ACD-1.7.txt 1.7-20](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L183-L189) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §2.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L149-L149)　“without any act of acceptance”
- [ACD-1.7-DRAFT.txt §2.4](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L214-L214)　“even without that person's prior receipt”

確認の観点　[OSD7](https://opensource.org/osd)　｜　**受入条件**　受領不要と権利の発生を混同しない。

#### 1.7-20 の比較例を追加　後から成立する権利の開始日を分ける

比較用の非規範メモに次の英文と上記の事例を追加する。

> Record application and later acquisition separately. Lack of receipt is no obstacle in the text, but it does not make a future right exist earlier.

**検証**　受領不要と権利の発生を混同しない。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0021"></a>

### EDGE17-0021　既存契約が求める援助の上限を固定する

**適用前は書面提出だけが義務で、その後契約に訴訟参加が加わった。**

[CHANGES-ACD-1.7.txt 1.7-21](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L190-L211) の記載方向は「受領者に狭い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §8.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L435-L436)　“authorise or assist”
- [ACD-1.7-DRAFT.txt §2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L244-L244)　“as that contract stood”

確認の観点　[N6](https://opensource.org/licenses/review-process)　｜　**受入条件**　非所有・行使資格・契約上の要求の三点を確認する。自らの行使とは分ける。

#### 1.7-21 の比較例を追加　既存契約が求める援助の上限を固定する

比較用の非規範メモに次の英文と上記の事例を追加する。

> Compare the requested help with the duties in force at application. A later expansion cannot by itself expand the assistance exception.

**検証**　非所有・行使資格・契約上の要求の三点を確認する。自らの行使とは分ける。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0022"></a>

### EDGE17-0022　間接取得した製品への約束を限定する

**製造委託品を二次市場で買った人が別の製品にも同じ保護を主張する。**

[CHANGES-ACD-1.7.txt 1.7-22](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L212-L225) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §5.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L269-L270)　“in respect of any use of the Work”
- [ACD-1.7-DRAFT.txt §2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L240-L240)　“in respect of that thing”

確認の観点　[N3](https://opensource.org/licenses/review-process)　｜　**受入条件**　他製品については独立の§2.3の列を立てる。

#### 1.7-22 の比較例を追加　間接取得した製品への約束を限定する

比較用の非規範メモに次の英文と上記の事例を追加する。

> Follow the article through the chain of supply. The protection addressed to an acquirer is tied to that article.

**検証**　他製品については独立の§2.3の列を立てる。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0023"></a>

### EDGE17-0023　管理団体の通知を権利単位で照合する

**二曲を異なる団体へ預けたが、団体名一覧だけが付く。受領者は何を特定できるか。**

[CHANGES-ACD-1.7.txt 1.7-23](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L226-L230) の記載方向は「拘束される側の負担増」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §5.1](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L269-L269)　“any Covered Right”
- [ACD-1.7-DRAFT.txt §2.5](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L228-L229)　“the organisation, the material, and the rights”

確認の観点　[N6](https://opensource.org/licenses/review-process)　｜　**受入条件**　直接徴収の放棄から団体側の請求放棄を推定しない。

#### 変更一覧 1.7-23　管理団体の通知を権利単位で照合する

変更一覧の1.7-23だけを編集する。条文、項の向き、対応番号を維持する。

**狙い**　Link each entrusted right to the relevant material and organisation at the point of application or inclusion. Check the links in the distributed copy.

削除する箇所

> assigned or entrusted a right to a collective management organisation

置き換える文面

> assigned or entrusted a right to a collective management organisation before applying the Dedication

**検証**　直接徴収の放棄から団体側の請求放棄を推定しない。　元の条文が別の読みも許す場合は説明を断定形にしない。

---

<a id="EDGE17-0024"></a>

### EDGE17-0024　別作品の一部分だけが入る場合の同意を限定する

**別作品から使った一節だけがWorkに入る。原作全体の翻訳にも同意したことになるか。**

[CHANGES-ACD-1.7.txt 1.7-24](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/CHANGES-ACD-1.7.txt#L231-L237) の記載方向は「受領者に広い」。次の二箇所を根拠に、前提を外しても説明が成立するかを確かめる。

- [ACD-1.4.txt §12.3](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.4.txt#L548-L548)　“limited to the Work”
- [ACD-1.7-DRAFT.txt §2.6](https://github.com/yutapr0117-design/portfolio/blob/0fdc2cdf4ed09f0657ef93c1e7062569f878432f/LICENSES/ACD-1.7-DRAFT.txt#L264-L264)　“except as to any part”

確認の観点　[OSD3](https://opensource.org/osd)　｜　**受入条件**　帰属表示を省く例と虚偽の推奨表示を分ける。

#### 1.7-24 の比較例を追加　別作品の一部分だけが入る場合の同意を限定する

比較用の非規範メモに次の英文と上記の事例を追加する。

> Confine the overlap to the part present in the Work. Record the rest of the source work as outside this consent.

**検証**　帰属表示を省く例と虚偽の推奨表示を分ける。　一覧の方向は、検証の出発点として記録する。

---

<a id="EDGE17-0025"></a>
