# ACD 1.8 試案　§5.2 別ファイルで添えた権利情報と埋め込み情報の扱いを揃える

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L313-L322) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L306-L312) · [OSD 10](https://opensource.org/osd)

## 争点

同じ来歴情報でもバイナリに入れる場合と製品ごとの付随ファイルで渡す場合があります。attached の読みだけで取扱いが変わると媒体形式によって再梱包できる範囲が違って見えます。

## 英文案（本文 +15 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -312,13 +312,15 @@
        available, or invoke against You any law concerning circumvention of such
        a measure. The Dedicator authorises the circumvention of any such
-       measure, and the removal or alteration of any information that identifies
-       the Work, its author, a holder of a right in it, or terms of its use,
-       including any number or code representing that information (except an
-       alteration making a false representation described in Section 6.3), in
-       each case applied or attached, at any time, by or on behalf of the
-       Dedicator to a copy of the Work that has been made available, for the
-       purpose of any use this Dedication permits or purports to permit. The
-       Dedicator waives any power under such a law or a law concerning such
-       information to forbid either.
+       measure, and the removal or alteration of any information that
+       identifies the Work, its author, a holder of a right in it, or terms
+       of its use, including any number or code representing that information
+       (except an alteration making a false representation described in
+       Section 6.3), in each case applied or attached, at any time, by or on
+       behalf of the Dedicator to a copy of the Work that has been made
+       available (information supplied separately by or for the Dedicator to
+       identify that copy counts as attached), for the purpose of any use
+       this Dedication permits or purports to permit. The Dedicator waives
+       any power under such a law or a law concerning such information to
+       forbid either.

   5.3  The Dedicator covenants not to assert that, for want of consideration or
```

## 採否を分ける例

献呈者による特定のビルド用の識別情報を埋め込んだ場合と隣接ファイルで渡す場合を同じに扱う。他社が独自に作った全製品の台帳は含めない。

## 残る負担・限界

付随ファイル自体の複製や書換えに必要な別権利までは与えない。どの写しに結びつく情報かの特定が要り、§6.3 の例外は維持する。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
