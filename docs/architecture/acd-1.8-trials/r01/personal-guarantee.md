# ACD 1.8 試案　§8.1 献呈者が別途付けた有償保証と作品の無保証を両立させる

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L462-L465) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L569-L581) · [新規基準2](https://opensource.org/licenses/review-process)

## 争点

サポート契約を別に引き受けた献呈者が §8.1 の最終文だけを根拠に提供を拒めると読むと、契約当事者の期待と食い違います。

## 英文案（本文 +14 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -460,8 +460,10 @@
        DOES NOT WARRANT ANY RIGHT'S EXISTENCE IN THE WORK, THE DEDICATOR'S
        HOLDING OF SUCH A RIGHT, OR ANY SECTION'S EFFECTIVENESS IN ANY
-       JURISDICTION. Section 8.1 does not limit Section 5.3 or the reliance that
-       Section 7.1 invites, and neither of those Sections warrants that any
-       Section is effective. The Dedicator need not maintain, support, defend or
-       keep available the Work.
+       JURISDICTION. Section 8.1 does not limit Section 5.3 or the reliance
+       that Section 7.1 invites, and neither of those Sections warrants that
+       any Section is effective. This Dedication requires no maintenance,
+       support, defence or continued availability of the Work. It does not
+       cancel a separate warranty or support obligation the Dedicator
+       undertakes.

   8.2  TO THE FULLEST EXTENT THE LAW PERMITS, THE DEDICATOR IS NOT LIABLE, ON
```

## 採否を分ける例

同じ配布物を受けた無契約の利用者と、有償で保守保証を受けた顧客を比較。後者の別約束を維持し、第三者全員には拡張しない。

## 残る負担・限界

別契約に基づく請求へ §8.2 が及ぶ範囲は別問題で、履行や損害額まで確定しない。別契約で作品の利用制限を課すことも §5.1 に従う。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
