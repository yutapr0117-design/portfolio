# ACD 1.7 SC17-136｜Blue Oakの後発特許と通知条件を別々に比較する

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

後から許諾できるようになった特許を拾う点だけで新しいライセンスの必要性を説明できるか。

[新規基準7](https://opensource.org/licenses/review-process)に照らし、Blue Oak 1.0.0で足りる場合を先に特定し、短縮後にも説明できる差だけを残す。

## 既存の許諾で説明できる点

[Blue Oak 1.0.0](https://opensource.org/license/BlueOak-1.0.0)　Patent は、現在だけでなく後に許諾可能となる請求項も扱う。Notices はソフトの一部の提供も対象とし、Excuse は書面での指摘後に実行可能な対応を取る機会を定める。

## 試案で差が出る条件

発行時に許諾権限がなく後日に取得した者が、ソフトの一部を組み込んだ機器を配る。通知のテキスト又はリンクを添えた場合と、添付を忘れ後から指摘を受けた場合を比べる。

- [SC17-012・§1.7](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L63-L64)　`without breaching an obligation to, or incurring a payment to, another person,`
- [SC17-027・§2.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L153-L155)　`a Patent Claim that the Dedicator controls when this Dedication is applied or at any later time, and that such an act would infringe, on any theory:`
- [SC17-047・§4.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L264-L266)　`No permission given here terminates or narrows, under this Dedication, for any reason, including litigation by You against anyone.`

## 短縮後の読み

後発の許諾可能性を両方に認めた上で、ACDは§2.3の侵害経路を確認し、§4.1と§4.2で通知義務や許可の縮小を読む。Blue Oakは書面の指摘から30日以内の対応を見ずに直ちに失効としない。

**差の主張を取り下げる条件**　通知やリンクを確実に届けられ、後発の特許が目的のすべてなら、将来の権限を拾う点だけを独自の空白としない。

## 検証範囲

比較先はOSI掲載本文。試案の引用3件は各指定条で一意。明記の有無と法律上の効力は分け、実際の導入需要は未確認とする。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
