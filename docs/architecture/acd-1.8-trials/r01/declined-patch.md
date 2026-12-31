# ACD 1.8 試案　§5.4(d) 取り込まなかった修正の来歴確認と利用制約を切り分ける

OpenAI Codex（ChatGPT）作成・AI 生成。未採択、独立した法務審査なし。

[現行の試案](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L345-L347) · [提出予定の 1.4 で比較する箇所](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/LICENSES/ACD-1.4.txt#L168-L182) · [新規基準6](https://opensource.org/licenses/review-process)

## 争点

§1.11 は送信で成立し得るのに、§5.4(d) を採択後だけと読むと、却下された寄与の出所確認を後から依頼できる範囲が変わります。

## 英文案（本文 +4 語）

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -344,6 +344,7 @@

        (d)  a term, asked of the person submitting a Contribution, about that
-            Contribution, other than one restricting, or imposing an obligation
-            in respect of, use of the Work or of any Result.
+            Contribution, whether accepted or declined, other than one
+            restricting, or imposing an obligation in respect of, use of the
+            Work or of any Result.

   5.5  Sections 2.5(d), 5.1, and 5.2 do not reach:
```

## 採否を分ける例

意図した投稿で事前表示もある場合、却下後の著作権の来歴確認は例外の候補に残す。上流ソフトの利用を停止する要求は例外から外す。討議専用は別扱い。

## 残る負担・限界

採択されない投稿についても運営側が条件を求められる余地が明瞭になる。依頼だけで投稿者の同意や新たな義務は生じない。

基点 `cf5664b5e42d`。差分だけを抽出し、同じ版の作業ツリーで `git apply --check` に通ることを確認した。語数差は区切り線より下を空白で分けた値。本文を変更する場合は別の読み手の反例と採決を経て変更一覧にも記録する。
