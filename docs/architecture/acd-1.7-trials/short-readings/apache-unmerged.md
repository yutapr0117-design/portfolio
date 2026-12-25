# ACD 1.7 SC17-135｜Apache 2.0での未採用投稿と特許の付与主体を照合する

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

投稿を受け取った日に、採用されなかった提案の特許まで自動的に許諾されたと説明できるか。

[新規基準7](https://opensource.org/licenses/review-process)に照らし、Apache 2.0で足りる場合を先に特定し、短縮後にも説明できる差だけを残す。

## 既存の許諾で説明できる点

[Apache 2.0](https://opensource.org/license/apache-2.0)　§1は投稿物の条件と、投稿が取り込まれたことを含むContributorの定義を分ける。§5には投稿の扱いがあり、§3には許諾主体と必然的侵害に関する限定がある。§5だけで未採用の提案に関する特許付与を決めない。

## 試案で差が出る条件

過去に採用歴のない社外の投稿者を置く。特許の事前表示に続き、意図して平文の提案を送ったが、最終的に却下された。投稿者が許諾可能な請求項で、承認された一般公開の場に送った投稿と仮定する。

- [SC17-017・§1.11](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L95-L96)　`shown, where the material is submitted, to the person submitting it before it is submitted,`
- [SC17-031・§2.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L172-L174)　`taken as it stood at that Contribution's first inclusion in it or, if never included in it, at its submission.`
- [SC17-108・§10.4](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L549-L550)　`Each person on whose authority, the submitter's own included, a Contribution is submitted`

## 短縮後の読み

§1.11の通知、§10.4の権限、§2.3の対象行為と侵害の各要件を確認する。031は未採用時の参照時点を決めるだけで、全特許の付与ではない。採用した場合は初採用時の受入先に変えてもう一度調べる。

**差の主張を取り下げる条件**　採用済みの投稿しか対象としない共同体で、Apacheの範囲と条件で足りるときは、特許条項の存在だけを差に使わない。未採用まで届く設計には投稿者側の負担も記録する。

## 検証範囲

比較先はOSI掲載本文。試案の引用3件は各指定条で一意。明記の有無と法律上の効力は分け、実際の導入需要は未確認とする。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
