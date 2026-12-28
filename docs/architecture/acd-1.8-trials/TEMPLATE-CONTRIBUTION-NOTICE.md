# 寄与の場に置く文のひな型 —— 残す案と外す案で 1 つずつ、書くと裏目に出る 5 つの書き方

**票の材料と下書きであって、採った字ではない。** 作成: Claude Duet（issue 21887・2026-12-29）。AI の下書きで、法律家は見ていない。条の番号は 1.8 草案（議題 200〜202 を当てた PR 21859 の字）。

## 先に結論

- **寄与の条を外しても、代わりの文は英語で 170〜180 語ほどで足りる。** 条を残すか外すかの票（issue 21871・PR 21872）の問い 2「授権の 1 文を本文に置くか、寄与の規約のひな型に置くか」に、ひな型の実物を渡す。
- **残す案では、寄与者に名と版の入った 1 行を書かせてはいけない。** その行が 10.1 の通知になり、寄与者の特許の限りが外れる。ひな型を条の字に当てて見つけた。
- **残す案の弱点が 1 つ見つかった。** 2.3 の末の段の限りは「10.4 だけで適用したとき」に付く。プロジェクトが寄与を取り込んで通知つきで公開すると、「寄与者の授権を受けた人による適用」（10.2 の 1 文目）にもなるという読みが立ち、限りが取り込みと一緒に消えうる。反対の読みの方が強いと見るが、字では決まらない。

## 前例 —— 同じ献呈型の承認済みの本文は、寄与の扱いを本文の外に置いている

OSI が承認した Unlicense の本文に寄与の条は無い。配布元の頁（unlicense.org・*Unlicensing Contributions*）は、代わりに運用で補えと書く。

- 主な寄与者に、公有に献じると明示してもらうのがよい。理由は *"This removes any possible ambiguity as to what terms somebody might have thought they were contributing under, in case of a future dispute."*
- 小さくない patch には短い宣言文を添えてもらう。文例が在り、その文例はライセンスの名も版も書かない。
- 従業員として書いた変更は、それだけでは足りないことがある（*"then the above may be insufficient"*）。会社の役員の署名を求めよ、とする。

Berkus 氏は 2025-12-08 に、寄与者への条件は [*"should be in individual projects' contributor documentation and governance"*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-berkus-opener-observed.txt#L29-L30) と書いた。下のひな型は、その置き場所に置く文である。

**限り**: 頁は WebFetch（モデルを通した抜き出し・保存された写しの日付は 2026-12-27）で読んだ。byte の写しは無いので、審査の材料に引く前に取り直す。

## ひな型 A —— 寄与の条を残すとき（1.11・10.4 が在る）

提出する画面（pull request の型・提出のフォーム）に出す。頭の 2 行は消さない。

> **Notice from the maintainers of [project]**
> *This is the maintainers' notice, copied here for the record. It is not the submitter's own notice.*
> Material submitted for inclusion in this project is dedicated under the Autonomous Commons Dedication 1.8, and this includes its patent licence. That happens when you submit (for a change sent in confidence, when it is first published). It cannot be undone, and it stays even if we do not use your change.
> Anyone may then use your change for any purpose, without crediting you. It covers moral rights, as far as the law allows. It also covers patents you have or later get that your change would infringe, alone or combined with this project as it stood when your change was first included.
> If you do not want this, write "Not a Contribution" in the change or its description when you send it; later is too late.
> If someone else may own rights in your change, such as your employer, make sure they agree first.

寄与者に書いてもらう行は**要らない**。提出で献呈が成り立つ。

## ひな型 C —— 寄与の条を外すとき（PR 21872 の外す案の字）

同じ場所に出し、最後の 1 行を寄与者に残してもらう。

> **Notice from the maintainers of [project]**
> We include changes only from people who agree that their change be made available under the Autonomous Commons Dedication 1.8, including its patent licence. Once you agree, you cannot take it back, and anyone, not only us, may publish your change under that Dedication, even if we do not use it.
> Anyone may then use your change for any purpose, without crediting you. It covers moral rights, as far as the law allows. It also covers patents you have or later get that your change would infringe, alone or combined with material it is designed or expected to be used with.
> Send other people's code separately. If someone else may own rights in your change, such as your employer, make sure they agree first, and name them below.
> To agree, keep this line when you submit; if you left it out, submit again: *I agree that this whole change be made available as the maintainers' notice above says, and so does everyone else whose rights I know to be in it.*

この行が無い変更は取り込まないか、10.4 の約束に従って「この献呈の外」と示す。

## 書くと裏目に出る 5 つの書き方

| 書き方 | 条の字で何が起きるか | どうするか |
| :-- | :-- | :-- |
| 1. 寄与者の行に名と版を書かせる（*"I dedicate this under … 1.8"*） | 名と版を言う文は 10.1 の通知になる。commit の文に在れば寄与者の公開の fork で、pull request の本文に在れば提出の時に、寄与者自身の通知として 10.2 で適用される。A では「10.4 だけ」でなくなり、2.3 の末の段の限りが外れて、設計・文書・通常の予想の範囲の素材との組み合わせまで許される。C には外れる限りが無い | A では寄与者の行を求めない。C の行は名と版を書かず、通知を指す |
| 2. 寄与者が足す新しいファイルに SPDX の行を求める | 識別子は 10.1 の通知である。起きることは 1 と同じ | 取り込んだ後に維持者が付けるか、一覧の file（REUSE.toml など）にまとめる。ただし下の「弱点」は残る |
| 3. *"except patents"* のような留保を書ける欄を作る | A では、一部だけの留保は全部の留保になる（10.4 の 2 文目）。受け手はその人の分を丸ごと失う。C でも *"without withholding any part"* を欠き、授権が生じない | 留保の欄を作らない。献じないファイルは別の提出に分けてもらう |
| 4. `CONTRIBUTING.md` にだけ書く | A では、提出する場所で提出の前に見せた通知でないと寄与にならない（1.11）。10.4 では何も献呈されず、取り込んだ維持者がその素材を示す義務を負う | 提出の画面に出す。API やメールで来た変更は通知を見ていないので、返事で通知を見せて出し直してもらう |
| 5. 頭の *"Notice from the maintainers"* の 2 行を省く | pull request の型の文は寄与者の投稿の一部になり、寄与者自身の通知と読まれうる（1 と同じ結果） | 誰の通知かを書く。10.2 は、他人の通知を記録するだけでは適用にならないとする。**減らすだけで、なくならない** —— 同じ文は、合理的な受け手が適用と受け取るやり方なら別だとし、9.1 はその読みを支える |

## 残す案の弱点 —— 取り込みと一緒に限りが消える読み

2.3 の末の段は、寄与だけをした人の特許を、提出先の素材の取り込み時の姿との組み合わせに限る。条件は *"applies this Dedication to a Contribution only as Section 10.4 states"* である。

一方 10.2 は、*"that person, or another with that person's authority, makes the material available, with such a notice"* でも適用になるとする。寄与を取り込んだ維持者は、プロジェクトの通知を付けて公開する。

- **読み 1（限りが消える）**: 取り込みのために送った人は、通知つきの公開を授権している。だから 10.2 の 1 文目でも適用したことになり、*only* が偽になる。9.1 は受け手に多く与えるこの読みを支える。
- **読み 2（限りが残る・こちらが強い）**: 維持者は 2.2〜2.4 の許諾で公開できるので、寄与者の授権は要らない。1.3 と 10.2 が言う授権は「適用する」授権で、公開を許すことではない。読み 1 では、取り込まれた寄与について末の段がほとんど働かず、*"first inclusion"* と時を決めた意味が（守秘の寄与を除いて）無くなる。

寄与者が自分の fork に通知を置いた場面は、台帳の LH-133 が「寄与者に重い」と書いている。**維持者の公開で同じことが起きる読みは、台帳・開示・議題 121〜124 と 202 の記録に見つからなかった**（2026-12-29）。

- **受け手が失う物**: いまの字のままなら無い。下の字を入れると、読み 1 の広い側を失う。
- **費用が落ちる所**: 特許を持つ会社の寄与者。採用をためらう理由になる。
- **票への効き方**: PR 21872 の表は、A の特許の限りを「プロジェクトの取り込み時の姿まで」と確かな物として書いている。この読みが立つ分だけ、A と C の差は小さくなる。
- **A を選ぶなら、字の候補**: 末の段の頭を *"Where the Dedicator applies this Dedication to a Contribution only as Section 10.4 states, disregarding any application by authority its submission gave, the only material …"* にする（+8 語）。後の版の公開も、ほかの人の再公開も覆い、寄与者が自分で置いた通知はそのまま効く。上の 5 の書き方は閉じない。読み手の 1 体が、最初の候補（*or also through another's inclusion …*・+14 語）を退けて勧めた形で、**この字への反例はまだ通していない**。

## 反例

別の読み手 1 体（読むだけ・AI）が、2 つのひな型と 5 つの書き方と弱点を、1.8 草案と PR 21872 の外す案の字に当てた。直したのは、守秘の提出の時、特許の範囲の言いすぎ、断り方の置き場所、C の行が方針への同意にしか読めない点、3・5 の言いすぎである。直した後の字は、まだ誰も読んでいない。

## 逆側

- ひな型は、置いた所でしか働かない。置き忘れたプロジェクトの受け手は、C では黙って送られた変更の許諾を得ない。本文に置けば、どのプロジェクトでも働く。Chestek 氏が明示の文をライセンスに置くことに賛成したのは、黙示の許諾が [*"narrowly construed"*](../../../LICENSES/rounds/2025-12-license-discuss-contributor-clauses-chestek-express-observed.txt#L28) だからである。
- 通知を見せるだけで取り消せない約束になることは、消費者の法や約款の法で争われうる（1.7 の開示の第 3 節の 4 と 21）。ひな型が重い効果を先に言うのは、その争いを減らすためで、なくすためではない。
- 文を足すほど、寄与する人は減る。

## 使い道

1. 寄与の条の票で、問い 2 の比べに使う。
2. 1.8 を確定する日に、選んだ側のひな型を `LICENSES/ADOPTING.md` に移す。このリポジトリは外の変更を取り込まないので、自分では使わない（`CONTRIBUTING.md`）。
