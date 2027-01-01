# §1.4　待機中の自動処理を管理する人の許諾開始時点

[§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49) · [§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L183-L190)　|　[OSD 5・7](https://opensource.org/osd)

第1文は未行使の人を含みますが、第2文だけを読むと、処理を開始して初めて管理者が機械の利用範囲を引き継ぐように見えます。

## 採否を分ける例

処理を一度も起動せず、管理者が手作業で修正して配る。起動履歴を求めず、本人の直接の許諾で説明できること。

**代償と留保**　同じ許しは同じ権利の範囲での比較です。代理権、機械の法人格、管理者が別の資格で負う約束は決めません。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,253 語（+4、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/03-dormant-operator.md
```

ACD-INK18-03 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -44,9 +44,9 @@
        another's. Neither succession to a Dedicator nor inclusion in Section 7.2
        makes a person a Dedicator.
 
-  1.4  "You" means every person or automated system, whether or not exercising a
-       permission given here. Each permission an automated system exercises
-       extends equally to its operator and anyone it acts for.
+  1.4  "You" means every person or automated system, whether or not exercising
+       a permission given here. An automated system's operator and each person
+       it acts for have the same permissions whether or not it exercises them.
 
   1.5  "Moral Rights" means the rights of authors or performers to be
        identified, to object to derogatory treatment and to control first
```
