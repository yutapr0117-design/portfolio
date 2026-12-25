# ACD 1.7 SC17-131｜Unlicenseで足りる単独作者の例から共同持分の例に移す

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

一人で書いたプログラムを自由に再利用させたいだけで、新しい献呈文が必要と言えるか。

[新規基準7](https://opensource.org/licenses/review-process)に照らし、Unlicenseで足りる場合を先に特定し、短縮後にも説明できる差だけを残す。

## 既存の許諾で説明できる点

[Unlicense](https://opensource.org/license/unlicense)　ソースもコンパイル後も商用を含む幅広い再利用を認め、著作権の公有化と承継人への意図を明示する。単独作者が無条件で再配布を認める事例では、これが有力な選択肢になる。

## 試案で差が出る条件

共有者が持分を放棄すると他の共有者に移ると仮定する。甲、乙、丙のうち甲乙は適用済みで、丙は承継による拘束だけを受ける。待機がいつ解けるかと、それ以前に独立の許諾経路を読めるかを分ける。

- [SC17-021・§2.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L127-L128)　`every other co-owner of that right has applied this Dedication to its share or is bound by it under Section 7.2.`
- [SC17-040・§2.7](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L240-L241)　`You need not determine which of them is effective anywhere. None depends on the answer.`
- [SC17-075・§7.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L402-L403)　`as to what they acquire from the Dedicator after this Dedication is applied;`

## 短縮後の読み

021の dedicated が放棄完了を意味すると循環し得る。040は効果の判定不要、075は取得の時点を扱う。共有者ごとに「自ら適用」「承継」「どちらでもない」の三列を作り、許諾の有無を持分の帰属と同じ列にしない。

**差の主張を取り下げる条件**　持分移転の問題が起きる利用例を示せない、又は承継の経路を示しても利用可能範囲が変わらないなら、販売やソース配布だけを差として挙げない。

## 検証範囲

比較先はOSI掲載本文。試案の引用3件は各指定条で一意。明記の有無と法律上の効力は分け、実際の導入需要は未確認とする。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
