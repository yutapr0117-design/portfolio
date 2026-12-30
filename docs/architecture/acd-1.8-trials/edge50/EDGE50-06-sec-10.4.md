# §10.4　守秘提出から公開までの間だけ保有した権利の空白を扱う

[1.8 試案 §10.4](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L579-L580) · [新規基準 1・6](https://opensource.org/licenses/review-process) · 採決前の候補。適用版・提出版の記述には使わない。

提出時に持たず、公開時にも既に譲っていた権利は、両端だけを見ると落ちる。既知の限界の差分表 A（37 項）で残った中間時点について、遡及の負担を具体化する。

## Proposed reading

Cover the interval only on actual release. Ask whether a submitter could have complied with the transfer promise before knowing that release would occur.

- 現行句　`every right the person held when it was submitted`
- 候補句　`every right the person held between the original confidential submission and that first release, including both dates`

## 境界をどこに置くか

- 秘密提出後に権利を取得し、初公開前に譲った場合も、公開が成立した時点でその間の保有を数える。
- 提出後に一度も公開されなかった場合には、この句から公開や献呈を擬制しない。

**採否に伴う負担と反対理由**　受け手の連続性を強める代わりに、献呈者は過去の移転について §7.5 の履行が困難になりうる。第三取得者への効力を保証できず、移転時の履行が説明できなければ開示に留める。

## 単独で試せる差分

基準 9b8e203b5d の草案に単独で git apply --check と適用を実施。区切り線より下は 5,249 語から 5,257 語（+8）。全 55 項の番号と順序は同じ。 ほかの案と同じ段落を触る場合は候補句単位で統合して再計測する。法的な効果と採決は未確認。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -577,6 +577,7 @@
        submitted when the material it was submitted for inclusion in is first
        made available by anyone, with it included, as that Section states; the
-       Dedication so applied reaches every right the person held when it was
-       submitted, and Sections 7.2 and 7.5 then apply as from its submission. A
+       Dedication so applied reaches every right the person held between the
+       original confidential submission and that first release, including both
+       dates, and Sections 7.2 and 7.5 then apply as from its submission. A
        Dedicator who includes with the Work, or causes to be included with it,
        material as to which a person stated otherwise, or that Section 1.11
```

作成　OpenAI Codex (ChatGPT) · AI-generated · [ACD-EDGE50-06]
