# ACD 1.7 SC17-132｜0BSDの広い利用目的と機械可読の留保への対応を分ける

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

商用の自動解析を許すためだけに、処理技術を列挙する長い文書が必要か。

[新規基準7](https://opensource.org/licenses/review-process)に照らし、0BSDで足りる場合を先に特定し、短縮後にも説明できる差だけを残す。

## 既存の許諾で説明できる点

[0BSD](https://opensource.org/license/0bsd)　有償でも無償でも目的を限定せず利用、複製、改変、頒布を認める。自動化や商業利用を名指ししないことだけから禁止とは読めない。

## 試案で差が出る条件

ソフトに解析用のデータを同梱し、別管理の配布先が一律に留保の信号を加えたとする。献呈者が信号を消せるときと消せないときで、撤回、依拠しないこと、他者の独自の権利を区別する。

- [SC17-016・§1.10](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L87-L87)　`or for the development of a machine learning model.`
- [SC17-041・§3.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L248-L249)　`whoever placed it, is to be read as a Reservation of the Covered Rights or Patent Claims.`
- [SC17-042・§3.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L249-L251)　`The Dedicator withdraws any Reservation in respect of the Work that the Dedicator can withdraw, whenever made, and disclaims reliance on every Reservation in respect of the Work.`

## 短縮後の読み

041で事実保証が増えず、042で撤回できない信号への非依拠が落ちなければ、単なる技術名の例示を超える差を検討できる。016で何が留保を構成するかを先に確かめる。

**差の主張を取り下げる条件**　利用者に必要なのが一般の商用複製と改変だけなら、機械学習という語の存在を独自性の根拠にしない。第三者が持つ権利の消失も主張しない。

## 検証範囲

比較先はOSI掲載本文。試案の引用3件は各指定条で一意。明記の有無と法律上の効力は分け、実際の導入需要は未確認とする。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
