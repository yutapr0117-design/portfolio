# 1.8 草案 10.2 —— 狭い通知の除外の 2 文を、効果を変えずに割れなくする候補

**候補であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（issue 21867・2026-12-28）。読みと反例はどれも AI のもので、法律家は見ていない。

対象は、議題 197（束 1a）で入った 2 文。どのファイルが献呈の外に出るかを決めるので、読み違えると受け手は許しを丸ごと失う。

## いまの字と候補

**いま**（72 語）:

> Neither it nor Section 10.4 applies this Dedication to material a narrower notice puts wholly under other terms instead of this Dedication or, other than by a request, preference or expectation, states, identifying this Dedication, is wholly outside this Dedication. This holds only for a narrower notice that the Dedicator concerned placed with the material no later than the time Section 10.2 states, or, for a Contribution, the time it is submitted.

**候補**（79 語・+7）:

> Neither it nor Section 10.4 applies this Dedication to material that a narrower notice:
>
> (a) puts wholly under other terms instead of this Dedication; or
>
> (b) states, identifying this Dedication and other than by a request, preference or expectation, to be wholly outside this Dedication.
>
> Paragraphs (a) and (b) reach only a narrower notice that the Dedicator concerned placed with the material no later than the time Section 10.2 states or, for a Contribution, the time it is submitted.

この後の *"Except as to a statement that Section 10.4 describes, …"* からは変えない。

## 閉じる割れ

| 割れ | 起きること | 候補での閉じ方 |
| :-- | :-- | :-- |
| *"This holds only for"* の *This* が、文全体か、後ろの肢（外だと述べる通知）だけか | 後ろの肢だけだと読むと、誰が・いつまでに置いたかの限りが「他の条件の下に置く通知」に掛からない。再配布者が後から付けた「MIT instead of this Dedication」で、献呈者のファイルが外に出る。**受け手が失う向き** | 両方の肢を *Paragraphs (a) and (b)* と名指す |
| *"states, identifying this Dedication, is wholly outside"* | 動詞と中身の間に挿入句が入り、外に在るのが素材か通知かを取り違える | *states … to be wholly outside* にし、肢ごとに行を分ける |
| 要望の除き方が、前の肢（*puts*）にも掛かるか | 挿入句が *or* の直後に在るので、掛かる先が決まらない | (b) の中に入れる。(a) の側は、要望が何も他の条件の下に置かないと述べる後の文（4.4 を指す文）が受ける |

1 つ目は 1.7 の字には無い。1.7 は *"a narrower notice that the Dedicator placed no later than …, puts under other terms"* と、限りを通知に直に掛けていた。1a で 2 文に分けたときに入った割れである。

## 反例（4 回・どれも別の読み手 1 体）

| 版 | 形 | 結果 |
| --: | :-- | :-- |
| 1 | *"to any material **if** the Dedicator concerned placed with that material … a narrower notice that: (a) … (b) …"* | **退けた。** 置いた事実が条件の全部になり、撤去した古い通知がファイルをずっと外に置く読みが、いまより強くなる。要望の文を独立させたので、10.4 の寄与者の言明にも及ぶと論じられる |
| 2 | *"if, **at the time** Section 10.2 states …, that material **is accompanied by** a narrower notice …"* | **退けた。** *only* が消え、道がほかにも在ると論じられる。根元の LICENSE が「vendor/x は MIT だけ」と名指す通知は、vendor/x に伴わないと読まれて効かなくなる。先に通知なしで出し後から付けた素材で、前の適用が崩れると論じられる |
| 3 | 上の候補から、要望の除き方だけを独立の 1 文にした形（82 語） | HIGH・MEDIUM は 0。LOW の 1 つは、要望の文が (a) や 10.4 では要望でも足りると読ませること。読み手が勧めたとおり、要望の除き方を (b) の中へ戻したのが上の候補 |
| 4 | **上の候補そのもの** | HIGH・MEDIUM は 0。受け手が失う読みは LOW の 1 つ: (b) の後の文が (b) と同じ深さに字下げされると、(b) だけに掛かると論じられる。当てるときは、10.2 の本文の深さへ戻して組む |

読み手に渡したのは前後の字と 1.8 草案の関係する条だけで、狙いは 3 回目の読み手にだけ「同じ効果で読みやすくする」と伝えた。どれも AI の読みで、議題 197 の 11 回とは別の回である。

## 測り（`measure_trial.py --edits`・1.8 草案 5,267 語の版に当てた）

- 語 +7。45 語を超える文の割合は 10.9% から 10.8%、平均は 24.8 語から 24.7 語。
- 468u の目印の消え 0、閉じた台帳の行の根拠の引用の消え 0、候補の欄は増えない。
- 道具は列の肢を別の文として数える。(a) と (b) を 1 文に数えれば 1 文目は 45 語（印の (a)・(b) を含む）で、いまの 40 語とより少し長い。短くする直しではなく、掛かる先を決める直しである。

## 途中で見つけた、記録に無い割れ（候補では閉じない）

**撤去した古い狭い通知。** 2027 年に「このファイルは本献呈の外」と付けて出し、2028 年にその行を消して、全体の通知の下で出し直したとする。限りは *"placed … no later than the time Section 10.2 states"* なので、2027 年の通知も 2028 年の適用より「前に置いた」ものに当たる。字のとおりなら、ファイルは外のままだと論じられる。2028 年の写しを受けた人には、その通知は見えない。

- 救う向き: 動詞 *puts*・*states* は現在形なので、いま在る通知だけを言うと読める。
- 9.1 は *Covered Material* の読みを決める規則で、この問いは素材が入るかどうかなので、掛かるかが決まらない（1.7 の開示の 14 項と 18 項と同じ形）。
- 1.6 と、固定済みの 1.7 の字にも在る。台帳と開示を *no later than*・撤去・古い通知の語で探したが、この場面の行は無かった。
- 閉じる語の案は 2 版目で試し、上の 2 つの新しい割れを出した。閉じるなら別の議題にし、間に合わなければ 1.8 の開示の項にする。

## 逆側

- **語が増える（+7）。** 議題 197 の +32 に重なり、審査者の「長い」の向きに働く。
- **10.2 はすでに 11 回の反例を経た条である。** 触れば新しい割れが出うる。1 つ目の割れは無理のある読みで、*"This holds only"* をそのまま文全体に掛ける読み手の方が多い、と考えるなら据え置く道も在る。据え置くなら、1 つ目の割れを 1.8 の開示の項に立てる。
- 列に割っても、*narrower* が何より狭いのか、*identifying this Dedication* に版の名が要るか、要望と言明の境は決まらないまま残る。
- 1.8 の門で 10.2 に HIGH が出たら 1a を 1.7 の字へ戻す、という議題 197 の条件はそのまま。戻せば 1 つ目の割れも消える。

## 票にかける時の問い

1. 候補を採る（+7）か、据え置いて 1 つ目の割れを開示に立てるか。
2. 撤去した古い狭い通知を、1.8 の字で閉じるか、開示の項にするか。1.7 の開示にも足すか。
