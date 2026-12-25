# ACD 1.7 SC17-141｜LH-140｜共有者の待機が循環しない表現を残す

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

共同保有の権利に、適用前からの単なる非独占の被許諾者がいる。持分の放棄に誰の行為を待つか。

[1.6の既知の課題 LH-140](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/LICENSES/ACD-1.6.known-limits.md?plain=1#L106) と [SC17-021・§2.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L127-L128) ／ [SC17-008・§1.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L37-L38) ／ [SC17-075・§7.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L402-L403) を照合し、人の範囲を絞る二つの変更を、待機の終了を示す動詞と分ける。

## 変える事実

甲乙が共有者、丙が持分のない被許諾者。甲乙は両方とも適用したが、放棄の効力は相手の行為に左右されると仮定する。次に乙が自ら適用せず§7.2で拘束された場合に替える。

## 判定を分ける点

1.6の *holder* と試案の *co-owner* を区別し、持分が移る先と待機相手の二か所で照合する。丙に存在しない持分の献呈を要求する読みを避ける。

021の `has dedicated its share here` を放棄完了と取るなら、甲が乙の完了を待ち、乙が甲を待つ。待つべきなのは規約の適用か、§7.2による拘束かである。

## 改稿の判断

両方の co-owner と `has applied this Dedication to its share` を残す。放棄が完了しない場面でも§2.2の許諾と§2.5の約束を別々に調べる。

**逆側**　co-owner の解釈自体は残る。持分のない丙を使った検査だけでは、独占的な権利を取得した者の扱いは決まらない。

## 検証範囲

1.6の記録と1.7試案は区別した。SC17の各リンクは短縮を試した原文の行。既知の課題を解消したとは判定しない。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
