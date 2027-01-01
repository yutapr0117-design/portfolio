# §1.8　コンパイラを使っただけで第三者のプログラムが Result になる読みを絞る

ACD-FOLD18-06 · 採決前の候補 · 作成　OpenAI Codex（ChatGPT） · AI-generated

[草案 §1.8](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L79-L83) · [関連条文](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L169-L174) · [OSD 6](https://opensource.org/osd) · [新規基準 3](https://opensource.org/licenses/review-process)

コンパイラ自体を処理したのか、別のソースを処理する道具として動かしたのかで、生成物に関する約束が変わる。

## 置換案

> from automated processing of the Work as input. Merely using the Work as a tool does not suffice.

**判定例**　別のコードをビルドしただけなら、その成果物を自動的に Result としない。コンパイラの実装を解析して得たモデルは入力由来として残す。

**受け手への影響と反対理由**　利用者は純粋な道具利用でも Result として §2.5 の保護を主張できる読みを失う。ランタイムの複製は Work として別に追う必要がある。

## 単独で試す差分

基準 `cf5664b5e4`。区切り線以下を空白で数えて 5,249 語 → 5,261 語（+12）。差分を取り出し、基準版で `git apply --check` を実行できる。採用時は別の読み手による反例と採決を経て、変更一覧と本文を同時に更新する。

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -80,5 +80,6 @@
        other data, in each case resulting, directly or indirectly, from
-       automated processing of the Work. A copy of the Work in any form,
-       including object code compiled from it and a copy contained in a Result,
-       is not itself a Result.
+       automated processing of the Work as input. Merely using the Work as a
+       tool does not suffice. A copy of the Work in any form, including object
+       code compiled from it and a copy contained in a Result, is not itself a
+       Result.

```
