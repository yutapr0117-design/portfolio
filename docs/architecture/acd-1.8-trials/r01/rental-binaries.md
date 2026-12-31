# ACD 1.8 試案　§2.2 改変版だけを貸与・販売する場合の原版同梱の要否を示す

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L146-L149) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L226-L232) · [OSD 1・3](https://opensource.org/osd)

## 争点

§2.2 の長い列挙は Work and any adaptation で終わります。原版と改変版を対にして配布する場合だけとの狭い読みが、改変版だけのレンタルにも波及します。

## 英文案（本文 +3 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -145,7 +145,8 @@
        Use of the Work. It includes the right to use, study, reverse engineer,
        reproduce, extract, re-utilise, adapt, modify, translate, arrange,
-       prepare derivative and collective works of, perform, display, broadcast,
-       communicate to the public, publish, distribute, lend, rent, sell, and
-       sublicense the Work and any adaptation of it. The purpose of this
+       prepare derivative and collective works of, perform, display,
+       broadcast, communicate to the public, publish, distribute, lend, rent,
+       sell, and sublicense the Work or any adaptation of it, separately or
+       together. The purpose of this
        Dedication is to permit every use, known or unknown, as fully as if no
        Covered Right subsisted. As to a Covered Right the Dedicator has under a
```

## 採否を分ける例

原版を付けない翻訳版だけの貸与と、両版を収めた有料媒体の販売の双方を残す。原版を顧客へ別送する義務も導かない。

## 残る負担・限界

原版との一体配布を望む作者はその条件を課せない。派生物に第三者が加えた部分の権限は §6.1 に残す。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
