# ACD 1.8 試案　§4.1 自分の寄与について約束違反をしても他の作者の許諾が失効しないと示す

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L273-L275) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L487-L490) · [OSD 3・7](https://opensource.org/osd)

## 争点

利用者が別の寄与の献呈者でもあると、役割に伴う義務と、受け取った上流コードを使う条件が混同され得ます。

## 英文案（本文 +10 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -271,7 +271,7 @@
        in respect of Covered Material, other than in Your capacity as a
        Dedicator or, even if You are not one, so far as Section 7.2 binds You,
-       or as Section 8 states. No permission given here terminates or narrows,
-       under this Dedication, for any reason, including litigation by You
-       against anyone.
+       or as Section 8 states. No permission given here terminates or
+       narrows, under this Dedication, for any reason, including litigation
+       by You against anyone or breach of a covenant by You as a Dedicator.

   4.2  In particular, You need not know of or accept this Dedication, give
```

## 採否を分ける例

自作部分の除外表示を怠った開発者が他人のライブラリを再配布する。該当する表示義務の履行を求め得ることと、上流許諾の存続を両立させる。

## 残る負担・限界

違反への自動失効という抑止は使えない。§8.2 の責任制限例外や履行を命じる救済の有無は別に読む。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
