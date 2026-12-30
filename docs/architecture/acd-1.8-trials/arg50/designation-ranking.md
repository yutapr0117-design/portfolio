# 1.8 §4.4・5.1　「任意」と表示した引用要請が取得条件として運用される場合を扱う

採決前の比較案。[草案 L297–300](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L297-L300)　／　[新規基準 2・5／OSD 5](https://opensource.org/licenses/review-process) ・ [OSD 本文](https://opensource.org/osd)

## 現行の読み

§4.4 で引用の要望に条件としての効力がなくても、提出先が「お願い」と呼ぶ制約を §5.1 の審査から外せるように読まれると、実際のアクセス条件の判断が抜ける。

要望の効力を否定したまま §5.1 の判断を明示的に残す。私的な希望の表明は禁止しない。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -298,5 +298,6 @@
        expectations about Covered Material, however phrased, including for
        attribution or citation, constitute no condition, create no obligation
-       and limit no permission.
+       and limit no permission. Describing a restriction as a request,
+       preference or expectation does not take it outside Section 5.1.

 5. FURTHER COVENANTS
```

## 読みを分ける二例

1. 引用してくれた人への謝辞だけを掲載し、配布や利用に差をつけなければ、要望は利用条件にならない。
2. 引用しない人には Work の取得を拒む運用を「任意のお願い」と表示しても、§5.1 とその例外を検討する。拒否だけで違反と断定しない。

## 採用の費用

§5.1 の例外を含む判定を要する。単にサービスでの掲載順位が低い場合まで一律に禁止する文として読まれるなら、解説に留める。

単独適用で本文 5,249 → 5,265 語（+16）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
