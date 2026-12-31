# 1.8 草案 6.3 —— 他人が「自分が作った」と名乗ることへの異議を、作者に残すかの比べ

**票の材料であって、採った字ではない。** 草案の字は本文の役だけが変え、採否は 5 人が票で決める。作成: Claude Duet（2026-12-29・issue #21901）。候補の字も反例も AI のもので、法律家は見ていない。

## 先に結論

- **勧めるのは、字を変えず、1.8 の開示に項を立てること。** 英文の案を下に置いた。
- 残す字を 3 つの形で試した（+9・+22・+46 語）。別々の読み手 3 体が、**3 つとも「いまの字のほうが受け手によい」**と答えた。
- 理由は 3 つとも同じ所に在る。*Work* は「分けられる部分の 1 つ 1 つ」を含む（1.2）。だから、fork・パッケージ・作品集を自分の名で出した人の「作者: Bob」は、中に残る Alice の 1 関数については偽りになりうる。
- 前の持ち越し（#21899・#21900）は「+9 語で戻せる」と見ていた。**その見込みは外れた。** 9 語では、悪意の無い普通の公開まで外に出る。

## 何を比べるか

1.8 草案の 6.3 が作者の手元に残すのは、「**献呈者が**作った・認めた・推した」などの偽りへの異議だけである。他人が作品を自分の作だと名乗ることへの人格権の異議は、2.5(c) と 2.6 で手放す。5.2 は、献呈者が付けた作者名の表示を書き換えることも許す。1.7 の変更の一覧の 1.7-44 は、これを受け手に広い変更として自分で書いている。出す版 1.4 は、残すとも読める（9.4・11.3・12.5）。

**OSD 4 で改変ビルドに残る原作者名と追加した認証表示をどう扱うか**　[OSD 4](https://opensource.org/osd) ／ 1.8 試作 [#22414](https://github.com/yutapr0117-design/portfolio/pull/22414) の [L140–149](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L140-L149) · [L274–276](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L274-L276) · [L383–387](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L383-L387) · [L396–397](https://github.com/yutapr0117-design/portfolio/blob/5684b8d57c6bdedc66a567781e1f32031ebafdf3/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L396-L397) を使った追加検討（未採用）。

ソースを直してビルドし、元の著作権表示を残したまま実行形式を売る。別の版では、起動画面に原作者がこの改変を審査し認証したと虚偽の一行を足す。\n\n前者の表示の保持だけは 6.3 の虚偽表示にならない。後者では 6.3 が列挙した約束と同意等の限界を検討する。どちらでも 2.2 は改変物をオブジェクト形式で配布する根拠になり、4.2 は変更点の表示を求めない。

案を採るときは、認証を偽った一行への異議からビルドの改名義務やパッチ限定を導かないことを確認する。別個の商標の使用は 6.2 で扱う。

審査者がこの点を問う見込みは在る。

- Rob Landley 氏は 2026-12-17、帰属を求めない別のライセンス（PMP-SBsSL 1.1）の審査で剽窃の話を出し、[*"A license can't make you the original"*](../../../LICENSES/rounds/2026-12-license-review-pmp-sbssl-1-1-review-dec-17-observed.txt#L205) *author* と書いた。
- Lawrence Rosen 氏は 2007-07-26、評判を守る条項について [*"dedications leave all that out."*](../../../LICENSES/rounds/2007-07-license-discuss-near-public-domain-rosen-waiver-observed.txt#L42) と書き、公有への献呈より BSD を勧めた。2003 年にも、[自分の名を付けて出される](../../../LICENSES/rounds/2003-09-license-discuss-sabo-bill-rosen-contract-over-public-domain-dedication-observed.txt#L24)心配への答えとして、献呈でなく契約を勧めている。
- 同じ Rosen 氏が 2002 年に、作者の名の権利をライセンスの条で守ることについて [*"opening up a whole pandora's box of litigation about what constitutes"*](../../../LICENSES/rounds/2002-10-license-discuss-moral-rights-rosen-question-observed.txt#L80) と書いた。直接の対象は「名誉と声望」だが、下の反例と同じ向きの心配である。

## 4 つの形

語数は 1.8 草案（#21859 を当てた後の 5,249 語）に当てた差（`measure_trial.py`）。

| | 6.3 の字 | 語 | 作者が得る物 | 受け手が失う物 |
| :-- | :-- | --: | :-- | :-- |
| **A** | 変えない（開示だけ） | 0 | — | — |
| **B** | *"do not reach **a false claim of authorship of the Work, or** a false representation that the Dedicator …"* | +9 | 他人の作者の主張への異議 | 悪意の無い誤りまで外に出る。作者名の欄・fork・作品集 |
| **C** | 1 文目の末に *"or a representation, known to be false by whoever makes it, as to who authored the Work"*、2 文目に *"placing one's own copyright notice"* | +22 | 知っていてする主張への異議 | 作者名の欄は残る危険。著作権表示なら安全で、名前だけなら危ないという恣意的な線 |
| **D** | 下の字 | +46 | そのままの写しに自分の名だけを付ける人への異議 | そのままの写しの「作者: Alice」。他人（会社・保守者）の名を書く場合 |

D の字（C への読み手の直しを当てた形）:

> Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that the Dedicator authored, endorsed, approved, sponsored or is associated with a work, or an express statement, known to be false by the person making it, that someone else and not the Dedicator authored the Work. Omitting attribution, placing one's own copyright notice, naming oneself as author of other material that includes or is derived from the Work, or retaining a notice that accompanied or was contained in the Work, is not, even in combination, a false statement or representation here.

## 反例（3 回・形ごとに別の読み手 1 体・前後の全文だけを渡し、出どころと狙いは渡していない）

| 形 | 読み手が挙げた重い点 | 読み手の結論 |
| :-- | :-- | :-- |
| **B** | (HIGH) *false* に、知っていることも意図も要らない。(HIGH) 5.2 の許しは *"a false representation described in Section 6.3"* を除くので、作者名の欄を書き換える許しと、続く放棄も失いうる。(MEDIUM) 新しい語は *claim*、安全な行為の文と 5.2・5.4(b) は *representation* で、語が合わない | いまの字がよい |
| **C** | (HIGH) *Work* は部分ごと・献呈者ごとに見る（1.2・1.3）ので、Bob は「自分は Alice の部分を書いていない」と知っている。fork・パッケージの単独の作者欄が当たる。(HIGH) 5.2 は B と同じ。(MEDIUM) 作者名を消して自分の著作権表示を足すと *"Omitting attribution alone"* の *alone* から外れる | いまの字がよい |
| **D** | (HIGH) *"someone else"* が「献呈者以外」か「言った人以外」かで割れる。後の読みでは「私が書いた」が当たらず、足した意味が消える。(HIGH) そのままの写しの「作者: Alice」は、部分にも当たる。(MEDIUM) 他人の名を書く場合が安全な行為に無い。(MEDIUM) *statement* と *representation* が 5.2・5.4(b) と合わない | 受け手の自由では少し悪く、字の明晰さでは悪い |

**3 体が共通に「問題でない」としたこと**: どの形でも条件にはならない（4.1・4.2・6.5）。著作権と特許の許しは 1 つも減らない。
**3 体が共通に挙げた費用**: 5.4(b) を通って、献呈者が規約で「作者を偽るな」と義務づけられるようになる（5.1 がいまは止める）。相続人（7.2(c)）も同じ請求を持つ。

**D の後をもう 1 版作らなかった理由**: 読み手が D に求めた直しは 4 つ（*someone else* の先を書く・そのままの写しを決める・他人の名を足す・5.2 と 5.4(b) の語を揃える）で、5.2 と 5.4(b) にも手が入る。1 つの異議のために 3 条を直し、50 語を越える。この見込みは測っていない。

## 勧める開示の英文（1.8 を `LICENSES/` へ移す日に当て直す）

> _A false claim by somebody else to have made the Work_ (Sections 2.5(c), 2.5(d), 2.6, 5.2 and 6.3). Section 6.3 keeps back only a false representation that the Dedicator authored, endorsed, approved, sponsored or is associated with a work. A person who puts their own name on the Work is not within it by that alone. The Dedicator gives up any Moral Right to object to that claim, so far as the law lets an author give it up, and any other claim that treats a use of the Work as wrongful by reason of its being such a use (Section 2.5(d)). For a use this Dedication permits, Section 5.2 also lets that person replace the author's name in the information the Dedicator attached to a copy made available. This cannot be undone (Section 7.1), and it binds the author's heirs (Section 7.2). ACD-1.4 can be read to keep the objection. We tried three wordings that would keep it and left the text as it is: under each of them, a person who publishes a fork, a package or a collection under their own name could not be sure that the claim was true of every separable part of the Work. The claim gives that person no right in the Work (Section 2.1) and takes no permission from anyone else (Sections 2.4 and 4.3), and the author may still say truthfully who made the Work. This Dedication does not waive what a university, an employer or a journal may require, or the rights of another author who is neither a Dedicator nor bound by Section 7.2. An author who wants to forbid the claim should choose, before applying this Dedication, a licence that does so, such as zlib. No lawyer has read this.

## 逆側

- **作者に重い。** 献呈は取り消せない。「剽窃まで許すのか」と問われて「はい、異議は手放します」と答えることになり、採用をためらう人が出うる（B2・B8）。
- **人格権の同意は、広いほど効かない国が増えうる**（B8 の 12-29 の段・#21900）。残す形は、この点では有利に働く。A はその利を捨てる。
- **承認済みの本文は、この線を引いてきた。** zlib は、作者を偽らないことを条件にする。GPL-3.0 は 7 条 (c) で、素材の [*"Prohibiting misrepresentation of the origin of that material, or"*](../../../LICENSES/rounds/2026-12-license-review-mitncr-1-0-submission-observed.txt#L531) を足せる条件に数える。だから「書けない」のではなく、ACD が選ばなかった。
- 読み手は受け手の側を探すように頼まれた。作者の側に立つ読み手なら、D を「足りる」と言ったかもしれない。
- 米国の §1202(a) は、[侵害を隠すなどの意図](../../../LICENSES/rounds/2026-11-30-us-cmi-scope-snapshot.txt#L14)を要件にする。許された使用には侵害が無いので、残しても米国で働く場面は狭いと読む（我々の読み）。人格権の強い国では広い。

## 票の問い

1. A（字を変えず、開示に項を立てる）でよいか（勧め: よい）。
2. 残すと決めるなら、D から始めて上の 4 つを直すか。B は勧めない。
3. 固定した 1.7 の外の開示（`ACD-1.7.known-limits.md`）にも、同じ項を立てるか（1.7 の字も同じなので、勧め: 立てる。時期は門の読みの後）。

## 限り

反例は形ごとに 1 体で、同じ形を 2 体に読ませていない。開示の英文は、別の読み手 1 体が条の字に当て、誤りは無し・言いすぎ 2 つと落とし 3 つ（取り消せないこと・相続人・2.5(d) の中身など）を直した。直した後の字は、もう一度は当てていない。zlib の本文とは照らしていない。5.2 の書き換えの許しは #21898 が見つけた点で、そちらの票の問い 2 と一緒に決めるのがよい。
