# 1.8 §8.1・2.5(b)　第三者の訴訟を防御する義務の免除と、攻撃への助力の禁止を分ける

採決前の比較案。[草案 L462–465](https://github.com/yutapr0117-design/portfolio/blob/9b8e203b5d9b5fe064b8e9eeea22159e5be6c432/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt#L462-L465)　／　[新規基準 2・3](https://opensource.org/licenses/review-process)

## 現行の読み

§8.1 の defend を広く読むと、献呈者は防御を引き受けないだけでなく、相手方への任意の権利行使支援にも制限がないかのように見える。

防御義務を置かない文が §2.5 の第三者援助に関する約束を縮めないと明示する。

## 置換する英文

```diff
--- a/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
+++ b/docs/architecture/acd-1.8-trials/ACD-1.8-DRAFT.txt
@@ -460,8 +460,9 @@
        DOES NOT WARRANT ANY RIGHT'S EXISTENCE IN THE WORK, THE DEDICATOR'S
        HOLDING OF SUCH A RIGHT, OR ANY SECTION'S EFFECTIVENESS IN ANY
-       JURISDICTION. Section 8.1 does not limit Section 5.3 or the reliance that
-       Section 7.1 invites, and neither of those Sections warrants that any
-       Section is effective. The Dedicator need not maintain, support, defend or
-       keep available the Work.
+       JURISDICTION. Section 8.1 does not limit Section 5.3 or the reliance
+       that Section 7.1 invites, and neither of those Sections warrants that
+       any Section is effective. The Dedicator need not maintain, support,
+       defend or keep available the Work. The absence of a duty to defend does
+       not limit Section 2.5.

   8.2  TO THE FULLEST EXTENT THE LAW PERMITS, THE DEDICATOR IS NOT LIABLE, ON
```

## 読みを分ける二例

1. 利用者が訴えられた場合、献呈者は §8.1 により訴訟代理人を手配せずに済む。
2. 自ら相手方の権利行使を助ける場合は §2.5 の対象と例外を確かめる。防御しない自由だけでは説明できない。

## 採用の費用

§2.5(b) の先行契約の例外は残る。他人からの照会への応答まで全て禁止する読みを避けるため、同条の範囲を超えない。

単独適用で本文 5,249 → 5,261 語（+12）。区切り線の下を空白で分割。 条番号は全55項を維持。採用時は [変更一覧](../CHANGES-FROM-1.7.md) に採否と差を記録する。

作成　OpenAI Codex (ChatGPT) · AI-generated（法務審査・採決前）
