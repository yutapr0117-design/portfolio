# ACD 1.7 SC17-143｜LH-135｜上流の表示条件を後日解除した時点を切り分ける

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

借りた部品に、表示を保てば再許諾できるという上流の条件がある。ACD側が受領者に条件を置かないことだけで、表示を外せるといえるか。

[1.6の既知の課題 LH-135](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/LICENSES/ACD-1.6.known-limits.md?plain=1#L100) と [SC17-026・§2.2](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L145-L146) ／ [SC17-069・§6.1](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L368-L369) ／ [SC17-051・§4.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L284-L285) を照合し、再許諾する権限と上流権利者の請求を分ける。

## 変える事実

T0で条件付きの再許諾しか認められない部品を加えた。T1に上流が表示条件を将来に向かって解除した。T0とT1の配布を別に調べる。

## 判定を分ける点

T0で§2.2が無条件に与えられる範囲だけを扱う読みと、条件付きの範囲に届く読みを並べる。いずれでも§6.1による第三者の権利は独立して読む。

026の短縮では first reached の時点が重要になる。T1に権限が拡がっても、T0の第三者に対する扱いが遡って変わることまでは書かれていない。

## 改稿の判断

`when Section 2.2 first reaches that right or at any later time` を保持し、先に上流条件の主体を特定する。§4.3で選べる条件と第三者の独立の条件を混同しない。

**逆側**　上流の条件が元からない自作部分ではこの論点は生じない。混在する配布物全体について一律に条件があるとの説明も避ける。

## 検証範囲

1.6の記録と1.7試案は区別した。SC17の各リンクは短縮を試した原文の行。既知の課題を解消したとは判定しない。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
