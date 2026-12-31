# ACD 1.8 試案　§7.5 過去の行為についてのみ請求する権限を切り離す処分を扱う

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L440-L446) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L435-L443) · [新規基準3](https://opensource.org/licenses/review-process)

## 争点

特許本体を残し、既往の行為についてだけ行使できる権利を譲る取引で、a right to enforce one の指示先と時間範囲が問われます。

## 英文案（本文 +9 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -440,9 +440,10 @@
   7.5  The Dedicator covenants to transfer, exclusively license, or grant a
        security interest in a Covered Right, a claim that Section 2.5(b)
-       reaches, a right to enforce one, a right on which rests, when it is
-       transferred or dealt with, a claim that Section 2.5(d) reaches, an
-       application on which a claim Section 2.5(b) would reach may be granted,
-       or, to the extent that Section 5.6 limits it, a right in material that
-       Section 5.6 describes, only subject to this Dedication.
+       reaches, a right to enforce such a claim (including a right limited to
+       past acts), a right on which rests, when it is transferred or dealt
+       with, a claim that Section 2.5(d) reaches, an application on which a
+       claim Section 2.5(b) would reach may be granted, or, to the extent
+       that Section 5.6 limits it, a right in material that Section 5.6
+       describes, only subject to this Dedication.

   7.6  The Dedicator covenants to sign, on request and at the requester's
```

## 採否を分ける例

§2.5(b) の対象となる製造行為について、特許と一緒に移す場合と過去分の行使権だけを移す場合を比較する。別の無関係な請求は加えない。

## 残る負担・限界

既発生の金銭債権を譲るだけの取引と行使権移転の境界は残る。過去の全債務を免除する文にはしない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
