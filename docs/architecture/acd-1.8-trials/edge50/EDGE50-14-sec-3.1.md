# §3.1　第三者の独立した留保と献呈者が自分の権利に援用する信号を分離する

[1.8 試案 §3.1](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L255-L256) · [新規基準 1・8](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

一つのサイトに二人のデータがあるとき、whoever placed it が第三者の意思まで無効にするか。§6.1 と合わせ、信号を置いた者と依拠する権利者を分ける。

## Proposed reading

Separate the party sending the signal from the party invoking it. Keep withdrawal by an authorised rightsholder as a distinct question in the next sentence.

- 現行句　`is to be read as a Reservation of the Covered Rights or Patent Claims.`
- 候補句　`can reserve for the Dedicator any Covered Right or Patent Claim. This sentence does not withdraw a separate rightsholder's own Reservation.`

## 境界をどこに置くか

- 運営者が一括の機械学習禁止信号を出しても、献呈者本人はその信号で自分の許諾を狭められない。
- 別の権利者が独立して保有する素材への留保は、この一文だけでは撤回されない。次文の撤回権限は別に調べる。

**採否に伴う負担と反対理由**　譲受人が保有する同一権利には §7.2 も必要になる。信号の無視をサイト全体で保証する読みを失うが、第三者の権利について誤った安心を与えにくい。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,256 語（+7）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -253,7 +253,8 @@
        to make none that identifies the Work. No notice, metadata, protocol
        element, header, robots directive, or other signal associated with the
-       Work, whoever placed it, is to be read as a Reservation of the Covered
-       Rights or Patent Claims. The Dedicator withdraws any Reservation in
-       respect of the Work that the Dedicator has the power to withdraw
+       Work, whoever placed it, can reserve for the Dedicator any Covered Right
+       or Patent Claim. This sentence does not withdraw a separate
+       rightsholder's own Reservation. The Dedicator withdraws any Reservation
+       in respect of the Work that the Dedicator has the power to withdraw
        otherwise than solely as another person's representative, whenever made,
        and disclaims reliance on every Reservation in respect of the Work.
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-14]
