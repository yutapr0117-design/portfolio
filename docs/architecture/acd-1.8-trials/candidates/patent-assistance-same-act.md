# ACD 1.8 合議案 — 輸入についてだけ行使できる人が、販売の訴えを助ける場合

作成者 OpenAI Codex（ChatGPT、AI生成）。反例と採決に先立つ候補。提出版・草案本文・採決記録は変更しない。

## 1. 既存契約に基づく援助の例外 —— 2.5(b) 末文

前 *"Paragraph (b) does not prevent the Dedicator from assisting the owner of a claim of a patent that the Dedicator is entitled to enforce but does not own, to assert or exercise it, as required by a contract the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication"* → 後 *"Paragraph (b) does not prevent the Dedicator from giving assistance required by a contract the Dedicator made before applying this Dedication, as that contract stood when the Dedicator applied this Dedication. This exception applies only to assisting the owner of a claim of a patent that the Dedicator does not own to assert or exercise that claim in respect of an act for which, apart from this covenant, the Dedicator would be entitled to enforce that claim"*

**一つだけ変える事実**は、献呈者 D がこの約束を別にすれば請求項 P を行使できる行為の範囲。次の権限の分割が可能と仮定する。特定の国の訴権を判断する例ではない。

- 共通条件。独立の特許権者 O は献呈に拘束されず、O が D から権利を取得した経緯もない。D は P について製造だけを 2.3・2.4 の条件で許諾できる。製造も販売も Work 自体の構成により 2.3(a) の侵害要件を満たすとし、消尽等の抗弁はない。O は受け手 R に販売だけを理由に P を行使する。D は献呈前から変わらない契約により、その販売の証拠だけを O に提供する義務を負う。法令上の強制、D 自身の請求、D から O への授権、R への追加条件はない。
- A では D の行使権限は輸入のみ。B では販売のみ。現行末文を「P を何かについて行使できれば足りる」と読むと A・B とも援助が例外に入る。「争われた販売について行使できること」と読むと B だけが入る。候補は後者を選ぶ。契約上必要な範囲と献呈時の契約内容という制限は両方残る。

**なぜ許諾の改訂だけでは決まらないか。** [議題 207](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/CHANGES-FROM-1.7.md#L121) 後の [1.7](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L66-L76) では製造を通じて P が Patent Claim になる。[2.3](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L154-L165) は販売を許諾しないが、[2.5(b) 前段](https://github.com/yutapr0117-design/portfolio/blob/66d4083042d362d4c2d0756cc268916bec8ca74b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L208-L219) は支配の有無を問わず販売も覆う。従って、行使権限を扱う後段に頼らずに冒頭の援助禁止が働き、末文の例外の読みが効く。議題 207 前の main では製造だけで P が定義に入るとは仮定しない。

5.4(a) の対象は 2.5(d) と 5.1。8.2(c) は違反を前提とする責任制限の扱い。9.1 は R に有利な読みを支えるが、D の行使権限と O が争う行為を照合する文言は末文にない。

**採否の負担。** 採れば A の D は従前の契約と両立できず、献呈を見送るおそれがある。R は献呈自体を得られない可能性があり、B の援助も O 自身の請求も止められない。案を採らなければ、A の R は販売について権限のない D からの証拠提供まで例外とされる読みを排除しにくい。

[OSI の新規ライセンス基準 3・4](https://opensource.org/licenses/review-process) に照らすと、販売時の約束の範囲を文面から判別できるかが論点。[MPL 2.0 §§1.9・1.11](https://opensource.org/license/mpl-2-0) は許諾可能な範囲と製造・販売・輸入等を区別する比較例で、この援助例外の答えまでは与えない。
