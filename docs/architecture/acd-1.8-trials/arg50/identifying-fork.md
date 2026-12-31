# 1.8 §6.2・6.3　改変版の由来を正確に示すために原作名を使えるか

採決前の比較案。[草案 L382–385](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L382-L385)　／　[新規基準 3・4／OSD 4](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

§6.2 は原作について何であるか、どこから来たか、誰が作ったかを例示する。改変版から元のプログラムへ向かう説明が、名称の独占や改変版の推奨と混同されやすい。

改変版の由来の説明を例示に加える。改変版自体を公式版と称する権利や商標の使用許諾は加えない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -382,6 +382,6 @@
   6.2  This Dedication grants no right in a trademark, trade name, logo, or
        personal name. Section 6.2 does not restrict nominative reference,
-       including stating truthfully what the Work is, where it came from, and
-       who made it.
+       including stating truthfully what the Work is, where it came from, who
+       made it, and that another work derives from it.

   6.3  Sections 2.5(c), 2.5(d), and 2.6 do not reach a false representation that
```

## 読みを分ける二例

1. 派生ツールの変更履歴に元のツールから分岐したと正しく記載する。改名や出所表示を義務にはしない。
2. 原作者が派生ツールを認証したとの虚偽の記載には §6.3 が残る。名称を含むだけで認証とはみなさない。

## 採用の費用

派生関係の説明と広告表示の境界は残る。§5.4(a) がこの例示を参照するため、献呈者が課せる契約上の制限にも影響し得る。

単独適用で本文 5,249 → 5,255 語（+6）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
