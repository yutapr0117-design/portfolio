# ACD 1.8 試案　§2.6 一人だけに渡した未公表コードを最初に公表する場合の同意を示す

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L233-L241) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L535-L546) · [OSD 1](https://opensource.org/osd)

## 争点

§10.2 で守秘義務のない一人に渡しただけでも献呈が成立し得ます。§1.5 に初回公表の権利があるのに §2.6 の例が公表後に偏ると、初回の再配布で迷います。

## 英文案（本文 +2 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -232,12 +232,12 @@

   2.6  Moral Rights. The Dedicator waives all the Dedicator's Moral Rights in
-       the Work. The Dedicator consents, at any time, even after the Dedicator's
-       death, to every act or omission, by You or by anyone who receives Covered
-       Material from anyone, that would otherwise infringe them, whether
-       foreseen or not. Examples include omitting authors' names, modifying,
-       translating, training models and combining with other material. This
-       waiver, this consent and Section 2.5(c)'s covenant exclude the
-       Dedicator's other material, except as to any part of it as contained in
-       the Work.
+       the Work. The Dedicator consents, at any time, even after the
+       Dedicator's death, to every act or omission, by You or by anyone who
+       receives Covered Material from anyone, that would otherwise infringe
+       them, whether foreseen or not. Examples include first publication,
+       omitting authors' names, modifying, translating, training models and
+       combining with other material. This waiver, this consent and Section
+       2.5(c)'s covenant exclude the Dedicator's other material, except as to
+       any part of it as contained in the Work.

   2.7  Independence. Each surrender, grant, permission, waiver, consent,
```

## 採否を分ける例

本人から守秘義務なく受けた未公表コードを最初に公開する場合に §2.6 の同意を読む。守秘下で預かっただけで §10.2 が成立しない場合には使わない。

## 残る負担・限界

最初の公開時期を自ら選びたい著作者への影響が明瞭になる。効力は §2.7 の法的限界に従い、秘密保持契約の解除には使えない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
