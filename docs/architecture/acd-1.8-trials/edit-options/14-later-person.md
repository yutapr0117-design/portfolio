# §2.4　設立前の法人に許諾を遡らせず直接付与を保つ

[§2.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L187-L190) · [§1.4](https://github.com/yutapr0117-design/portfolio/blob/cf5664b5e42dc62ab96d901abc5bd9a5ea8eb14e/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L47-L49)　|　[OSD 5・7](https://opensource.org/osd)

適用後に初めて成立した人について、存在前からの許諾を擬制する必要があるかが曖昧です。既存の開示を条文で処理する選択肢です。

## 採否を分ける例

会社成立前に発起人がコピーし、成立後に会社が再配布する。両者の直接の許諾を分け、設立時の再通知や許諾の譲渡を条件にしないこと。

**代償と留保**　設立準備団体と会社の同一性は外部法に委ねます。成立前の行為への遡及的な保護を期待する人には不利です。

## 英文の差分

内部検討用、未採用。法律家によるレビューは未実施。基点 `cf5664b5e4` の本文で 5,249 → 5,250 語（+1、区切り線より下の空白区切り）。他案と併用する場合は再計測する。

```sh
git apply --check docs/architecture/acd-1.8-trials/edit-options/14-later-person.md
```

ACD-INK18-14 · OpenAI Codex（ChatGPT） · AI-generated

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -186,8 +186,8 @@
        Claim they reach, including any extension, restoration or revival of that
        right or claim. None of these licences lapses because it is not
        exercised. Each person holds these licences directly from the Dedicator,
-       whoever supplied Covered Material, from when the Dedicator applies this
-       Dedication, even without that person's prior receipt or action.
+       whoever supplied Covered Material, from application or, if later, from
+       that person's coming into existence, without prior receipt or action.
 
   2.5  Covenant. The Dedicator covenants not to assert or exercise against You,
        and not to authorise or assist any other person to assert or exercise
```
