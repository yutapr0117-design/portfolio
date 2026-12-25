# ACD 1.7 SC17-134｜UPLの対象一覧とACDの採用時点を同じ周辺機器で比べる

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

別製品と組み合わせた利用への特許許諾を、ACDにしかない仕組みと言えるか。

[新規基準7](https://opensource.org/licenses/review-process)に照らし、UPL 1.0で足りる場合を先に特定し、短縮後にも説明できる差だけを残す。

## 既存の許諾で説明できる点

[UPL 1.0](https://opensource.org/license/upl-1.0)　ソフト自体に加え、所定の一覧で指定するハードウェアやソフトウェアとの関係で権利を扱う。対象をあらかじめ列挙でき、通知条件にも対応できる場合は強い比較対象になる。

## 試案で差が出る条件

同一のドライバーと機器について、AではUPLの一覧に機器を掲げる。BではACDの投稿経路だけでドライバーを提供し、採用後に初めて機器対応を加える。Cでは投稿経路限定でない実装の設計文書にその機器を挙げる。ライセンサーの特許の保有と許諾可能性を各例で明記する。

- [SC17-012・§1.7](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L63-L64)　`without breaching an obligation to, or incurring a payment to, another person,`
- [SC17-028・§2.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L159-L160)　`material with which it is designed, documented, or reasonably expected to be used;`
- [SC17-031・§2.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L172-L174)　`taken as it stood at that Contribution's first inclusion in it or, if never included in it, at its submission.`

## 短縮後の読み

Aでは対象一覧と対象特許の関係を確かめる。Bでは§2.3(a)の組合せに使う受入先の版を採用時点で固定する。Cでは文書経路を設計や合理的予測と同時に要求しない。三例に同じ結論を当てはめない。

**差の主張を取り下げる条件**　実際の機器を列挙でき、必要な組合せと権利がUPLで足りる場合は、組合せへの対応だけを新規性に使わない。

## 検証範囲

比較先はOSI掲載本文。試案の引用3件は各指定条で一意。明記の有無と法律上の効力は分け、実際の導入需要は未確認とする。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
