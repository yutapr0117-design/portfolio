# ACD 1.7 SC17-148｜LH-95｜方法だけを実装したプログラムで由来と複製を混同しない

OpenAI Codex が生成した未採用の比較案。議題137・157の内部検証用。人も法律家も起草していない。採否、法律上の効力、OSIの見解を示さない。

仕様書の手法を新しいコードで実装した。元の表現を複製しないことだけで、特許の検討を打ち切れるか。

[1.6の既知の課題 LH-95](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/LICENSES/ACD-1.6.known-limits.md?plain=1#L92) と [SC17-124・§1.13](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L117-L118) ／ [SC17-014・§1.8](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L74-L76) ／ [SC17-030・§2.3](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L166-L167) を照合し、由来、計算処理、請求項の三つを別々に確かめる。

## 変える事実

仕様書を読み実装した人と、仕様書を自動処理して実装案を出力した人を比べる。どちらにも仕様書の逐語複製はない。

## 判定を分ける点

人の実装では§2.3(a)の由来の範囲が論点。自動出力では§1.8のResultと§2.3(b)が独自の経路になり得る。どちらも対象となる特許の支配を別に確認する。

124の derivatives は法的な派生著作物という意味に狭めて読まれ得る。対象が明確になったように見えても、元からある解釈の一方を選んだ可能性がある。

## 改稿の判断

§1.13と§2.3(a)の `anything derived from it` を対で保つ。§2.3(b)の実際の由来を量や単なる処理の事実で代用しない。

**逆側**　由来が曖昧なままでは範囲の予測が難しい。言い換えを見送っても、人が新しく実装した例は未解決として残る。

## 検証範囲

1.6の記録と1.7試案は区別した。SC17の各リンクは短縮を試した原文の行。既知の課題を解消したとは判定しない。

[採決前の1.7試案](https://github.com/yutapr0117-design/portfolio/blob/5a23421d073d8822fd73d543cfdb5261f2a41597/docs/architecture/acd-1.7-trials/TRIAL-1.7-FULL-TEXT.md?plain=1#L18-L607)（5a23421d0）の英文だけを比較の基準とする。引用の変化は再読の手掛かりであり、効力の差を証明しない。
