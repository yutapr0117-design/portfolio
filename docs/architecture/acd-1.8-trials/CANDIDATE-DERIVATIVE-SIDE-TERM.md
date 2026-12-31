# §5.4(d)　投稿者向けの合意で派生物だけの利用を制限できる読みを閉じる

**検討用の置換案**　[ACD 1.8 試案 §5.4(d)](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L347) ／ [OSD 3・寄与の別契約](https://opensource.org/osd)

この案は未採決で、提出候補 ACD-1.4 と適用版 ACD-1.6 には影響しない。

## 論点

§5.1 は派生物を明記するのに、§5.4(d) が投稿者向けの例外から外すのは Work と Result の利用に関する条件だけである。別契約で派生物の販売だけを制限する余地が残る。

## 1. 置換案 —— 5.4(d)

- 前 *"other than one restricting, or imposing an obligation in respect of, use of the Work or of any Result."* → 後 *"other than one restricting, or imposing an obligation in respect of, use of the Work, anything derived from it, or any Result."*
- 語数差　+3 語（空白区切り）。原文は改行と字下げを省略した。

§1.13 の三つの対象を §5.1 と同じ順に並べる。この句は §2.5(d) と §5.1 の例外を限定するものであり、投稿者に第三者のコードの権利を与える条項ではない。

## 適用例と反例

- 自作の修正を投稿する人に、その修正を元に手作業で作った別実装の販売禁止を求める。Work の複製を含まず Result でもない派生物であっても、禁止を §5.4(d) の例外で正当化できない。
- 投稿票に連絡用の識別子を記載するだけで利用に条件を付けない合意は、この追加だけでは例外から外れない。独立に作った別実装を直ちに派生物とは扱わない。

## 受け手への影響と採否

投稿者が改変版を使う余地を保つ一方、どこまでが由来する別実装かという解釈の負担が増す。原作品を利用する行為に派生物の利用も当然含むとの読みなら、効果は明確化にとどまる。

作成者　ChatGPT（OpenAI Codex）　ACD-RX9B50/46。法律家の意見や独立した審査結果を示すものではない。
