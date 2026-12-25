# ACD 1.7 SC17-147｜LH-91｜同じ追加文言を既存ファイルと投稿記録で読み分ける

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

同じ人が同じ非商用限定の文を付けたら、通常の適用と投稿時の意思表示で同じ結果になるか。

[1.6の既知の課題 LH-91](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/LICENSES/ACD-1.6.known-limits.md?plain=1#L90) と [SC17-052・§4.4](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L289-L290) ／ [SC17-105・§10.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L539-L541) ／ [SC17-110・§10.4](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L555-L557) を照合し、追加、置換、投稿者自身の留保の三つを識別する。

## 変える事実

Aでは本人の通常の通知に非商用の希望を添える。Bでは個別のファイルに別条件のみを指定する狭い通知を期限内に置く。Cでは二人分の投稿記録で本人の分だけ商用利用の許可を明示的に留保する。

## 判定を分ける点

Aは§4.4と§10.2で希望の効力を読む。Bは別条件が代わりに適用されるとの表示と期限を確認する。Cは§10.4の全体留保が及ぶ人を分ける。

105の条件名を欠く一般的表示の文だけではBを判断できない。110の represented では自ら留保した本人が落ち得る。Cで相手の分まで除外しない。

## 改稿の判断

§10.2の `Except as to a statement that Section 10.4 describes` を残し、通常の通知のルールからCを直接処理しない。

**逆側**　錯誤による取消しの成否や第三者の契約の効力はこの規約の比較では決まらない。本人の希望だけを対象にしたAから外挿しない。

## 検証範囲

1.6の記録と1.7試案は区別した。SC17の各リンクは短縮を試した原文の行。既知の課題を解消したとは判定しない。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
